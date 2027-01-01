import base64
import struct
import unittest
import zlib

from check_docs import (CANONICAL_DELIVERABLES, layout_errors, anchors, check_link, links, markdown_parts, preview_matches, release_errors)


class MarkdownTests(unittest.TestCase):
    def test_examples_are_not_navigation(self):
        visible, blocks = markdown_parts('''# Guide
[Actual](../README.md)
`[Inline example](missing.md)`
```markdown
[Decorative example](does-not-exist.md)
```
[Diagram](diagram.puml)
```plantuml
@startuml
Alice -> Bob
@enduml
```
[reference]: <a%20file.md#section>
''')
        self.assertEqual([destination for _, destination in links(visible)],
                         ["../README.md", "diagram.puml", "a%20file.md#section"])
        self.assertEqual(blocks, [(8, "@startuml\nAlice -> Bob\n@enduml")])

    def test_path_case_percent_encoding_and_anchors(self):
        tracked = {"docs/Guide.md", "docs/a file.md", "README.md"}
        directories = {".", "docs"}
        contents = {"docs/a file.md": "# Section\n## Section\n## DEC-003 — Manager Membership Policy", "README.md": "# Project"}
        self.assertIn("section-1", anchors(contents["docs/a file.md"]))
        self.assertIsNone(check_link("docs/Guide.md", "a%20file.md#section-1", tracked, directories, contents))
        self.assertIsNone(check_link("docs/Guide.md", "a%20file.md#dec-003--manager-membership-policy", tracked, directories, contents))
        self.assertIsNone(check_link("docs/Guide.md", "../README.md#project", tracked, directories, contents))
        self.assertIsNone(check_link("docs/Guide.md", ".", tracked, directories, contents))
        self.assertIsNone(check_link("docs/Guide.md", "https://github.com/Farhad-V/Web-KanbanFlow/blob/main/README.md#project", tracked, directories, contents))
        self.assertIsNone(check_link("docs/Guide.md", "https://example.com/unknown", tracked, directories, contents))
        self.assertIn("wrong-case", check_link("docs/Guide.md", "guide.md", tracked, directories, contents))
        self.assertIn("missing Markdown anchor", check_link("docs/Guide.md", "a%20file.md#other", tracked, directories, contents))
        self.assertIn("missing", check_link("docs/Guide.md", "../../outside.md", tracked, directories, contents))
        self.assertIn("missing", check_link("docs/Guide.md", "https://github.com/Farhad-V/Web-KanbanFlow/blob/main/old/MILESTONE_5.md", tracked, directories, contents))


class LayoutTests(unittest.TestCase):
    def canonical(self):
        tracked = {"docs/README.md", "docs/diagram-guide.md", "docs/prototype/index.html",
                   "docs/SDLC/README.md", "docs/SDLC/DELIVERABLES.md"}
        for phase, files in CANONICAL_DELIVERABLES.items():
            tracked.add(f"docs/SDLC/{phase}/README.md")
            tracked.update(f"docs/SDLC/{phase}/{name}" for name in files)
        return tracked

    def test_exact_canonical_phase_layout(self):
        tracked = self.canonical()
        tracked.add("docs/SDLC/06-Testing/Reference/test-evidence.md")
        self.assertEqual(layout_errors(tracked), [])

    def test_missing_or_duplicate_canonical_structure(self):
        tracked = self.canonical()
        path = "docs/SDLC/01-Project-Planning/01-(PC)-Project-Charter.md"
        tracked.remove(path)
        tracked.add("docs/SDLC/01-planning/01-(PC)-Project-Charter.md")
        tracked.add("docs/visual-preview/index.html")
        errors = layout_errors(tracked)
        self.assertTrue(any("entry-point layout" in error for error in errors))
        self.assertTrue(any("SDLC phase layout" in error for error in errors))
        self.assertTrue(any("numbered deliverable paths" in error for error in errors))


class DiagramTests(unittest.TestCase):
    source = "@startuml\nAlice -> Bob\n@enduml"

    def png(self, source):
        text = b"plantuml\0\1\0\0\0" + zlib.compress(source.encode())
        header = b"\x89PNG\r\n\x1a\n"
        # Minimal metadata fixture; image pixels are intentionally not under test.
        kind = b"iTXt"
        return header + struct.pack(">I", len(text)) + kind + text + struct.pack(">I", zlib.crc32(kind + text))

    def test_png_metadata_detects_changed_source(self):
        preview = self.png("@startuml\n!pragma layout smetana\nAlice -> Bob\n@enduml\n\n1.2026.8")
        self.assertTrue(preview_matches(self.source, preview, ".png"))
        self.assertFalse(preview_matches(self.source.replace("Bob", "Carol"), preview, ".png"))
        with self.assertRaisesRegex(ValueError, "lacks PlantUML"):
            preview_matches(self.source, b"\x89PNG\r\n\x1a\n", ".png")

    def test_svg_metadata_detects_changed_source(self):
        compressor = zlib.compressobj(wbits=-15)
        compressed = compressor.compress(b"Alice -> Bob") + compressor.flush()
        encoded = base64.b64encode(compressed).decode().rstrip("=").translate(str.maketrans(
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
        ))
        preview = f"<svg><!--SRC=[{encoded}]--></svg>".encode()
        self.assertTrue(preview_matches(self.source, preview, ".svg"))
        self.assertFalse(preview_matches(self.source.replace("Bob", "Carol"), preview, ".svg"))
        with self.assertRaisesRegex(ValueError, "lacks PlantUML"):
            preview_matches(self.source, b"<svg/>", ".svg")

    def test_svg_processing_instruction_metadata_detects_changed_source(self):
        compressor = zlib.compressobj(wbits=-15)
        compressed = compressor.compress(b"!pragma layout smetana\nAlice -> Bob") + compressor.flush()
        encoded = base64.b64encode(compressed).decode().rstrip("=").translate(str.maketrans(
            "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/", "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
        ))
        preview = f"<svg><?plantuml 1.2026.10?><?plantuml-src {encoded}?></svg>".encode()
        self.assertTrue(preview_matches(self.source, preview, ".svg"))
        self.assertFalse(preview_matches(self.source.replace("Bob", "Carol"), preview, ".svg"))



class ReleaseTests(unittest.TestCase):
    def test_new_publication_detected_without_rewriting_history(self):
        index = '''## Latest source tag

[v1.1.0](v1.1.0.md)

| v1.1.0 | 2026-10-07 | Existing | [Local record](v1.1.0.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.1.0) |
'''
        navigation = "| 1.1.0 | [Record](SDLC/07-Deployment-Release/Release-History/v1.1.0.md) |"
        tags = ["v0.1.0", "v1.1.0", "v1.2.0"]
        tracked = {"docs/SDLC/07-Deployment-Release/Release-History/v1.1.0.md", "docs/SDLC/07-Deployment-Release/Release-History/v1.2.0.md"}
        published = {"v1.1.0": "2026-10-07", "v1.2.0": "2026-10-11"}
        stale = release_errors(index, navigation, tags, tracked, published)
        self.assertTrue(any("latest source tag" in error for error in stale))
        self.assertTrue(any("differs from GitHub" in error for error in stale))
        fixed = index.replace("[v1.1.0](v1.1.0.md)", "[v1.2.0](v1.2.0.md)") + "| v1.2.0 | 2026-10-11 | New | [Local record](v1.2.0.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.2.0) |\n"
        navigation += "\n| 1.2.0 | [Record](SDLC/07-Deployment-Release/Release-History/v1.2.0.md) |"
        self.assertEqual(release_errors(fixed, navigation, tags, tracked, published), [])
        self.assertTrue(release_errors(fixed, navigation, tags, tracked, {**published, "v1.2.0": "2026-10-12"}))


if __name__ == "__main__":
    unittest.main()

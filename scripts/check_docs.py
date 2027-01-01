#!/usr/bin/env python3
"""Check Git-tracked Markdown paths, release references and PlantUML preview sources."""

import argparse
import base64
import json
import os
import posixpath
import re
import struct
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from pathlib import Path


REPO = "Farhad-V/Web-KanbanFlow"
RELEASE_INDEX = "docs/SDLC/07-Deployment-Release/Release-History/README.md"
DOCS_INDEX = "docs/README.md"

# Canonical portfolio layout: phase names and numbered deliverables match the approved eight-phase structure.
CANONICAL_DELIVERABLES = {'01-Project-Planning': ['01-(PC)-Project-Charter.md', '02-(SS-WBS)-Scope-Statement-and-Work-Breakdown-Structure.md', '03-(SBP)-Schedule-and-Budget-Plan.md', '04-(RQCP)-Risk-Quality-and-Communication-Plan.md'], '02-Requirements-Engineering': ['01-(BRS)-Business-Requirements-Specification.md', '02-(StRS)-Stakeholder-Requirements-Specification.md', '03-(SyRS)-System-Requirements-Specification.md', '04-(SRS)-Software-Requirements-Specification.md', '05-(RTM)-Requirements-Traceability-Matrix.md', '06-(PB)-Product-Backlog.md'], '03-System-Analysis': ['01-(FS)-Feasibility-Study.md', '02-(CSA)-Current-System-Analysis.md', '03-(PDM)-Process-and-Data-Models.md', '04-(SP)-System-Proposal.md'], '04-System-Design': ['01-(HLD)-High-Level-Design.md', '02-(LLD)-Low-Level-Design.md', '03-(UX)-User-Experience-Design.md', '04-(UI)-User-Interface-Design.md'], '05-Implementation': ['01-(BFD)-Backend-Foundation-and-Data.md', '02-(BE)-Backend-Features.md', '03-(UIF)-UI-Foundation.md', '04-(FE)-Frontend-Features.md'], '06-Testing': ['01-(PI)-Planning-and-Integration.md', '02-(SA)-System-and-Acceptance.md', '03-(PS)-Performance-and-Security.md', '04-(UX)-User-Experience.md'], '07-Deployment-Release': ['01-(PP)-Production-Preparation.md', '02-(RP)-Release-Planning.md', '03-(PR)-Production-Release.md', '04-(GLH)-Go-Live-and-Handover.md'], '08-Maintenance-Evolution': ['01-(MR)-Monitoring-and-Reliability.md', '02-(CP)-Corrective-and-Preventive.md', '03-(SI)-Support-and-Incidents.md', '04-(AI)-Adaptive-and-Improvements.md']}
VERSION = re.compile(r"v(\d+)\.(\d+)\.(\d+)\Z")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
# Repository links use inline destinations or reference definitions. Allow angle
# destinations (including spaces) and one level of unescaped nested parentheses.
DEST = r"(<[^>\n]+>|(?:[^\s()]+|\([^()\n]*\))+)"
INLINE = re.compile(r"(?<!\\)\]\(\s*" + DEST + r"(?:\s+[\"'][^\n]*?[\"'])?\s*\)")
REFERENCE = re.compile(r"^ {0,3}\[[^]\n]+\]:\s*" + DEST, re.M)
PLANTUML_ALPHABET = str.maketrans(
    "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_",
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/",
)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True)


def tracked_paths(root):
    return set(git(root, "ls-files", "-z").rstrip("\0").split("\0"))


def read_markdown(root, path):
    data = (root / path).read_bytes()
    # Three historical documents use legacy Windows punctuation. Decode them
    # without changing their evidence or treating punctuation as a link failure.
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252")


def markdown_parts(text):
    """Return visible text and ordered (line, source) PlantUML blocks."""
    lines, blocks, fence, content = [], [], None, []
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if fence:
            token, info, start = fence
            if match and match[1][0] == token[0] and len(match[1]) >= len(token) and not match[2].strip():
                if info == "plantuml":
                    blocks.append((start, "\n".join(content)))
                fence, content = None, []
            elif info == "plantuml":
                content.append(line)
            lines.append("")
        elif match:
            fence = (match[1], match[2].strip().lower(), number)
            lines.append("")
        else:
            lines.append(line)
    # Preserve line numbers (including multiline comments).
    visible = re.sub(r"<!--.*?-->", lambda m: "\n" * m[0].count("\n"), "\n".join(lines), flags=re.S)
    return visible, blocks


def links(visible):
    # Inline code is not documentation navigation; reference definitions are
    # checked even if no link currently uses them.
    visible = re.sub(r"(`+)[^\n]*?\1", "", visible)
    result = []
    for pattern in (INLINE, REFERENCE):
        for match in pattern.finditer(visible):
            result.append((visible.count("\n", 0, match.start()) + 1, match[1].strip("<>")))
    return sorted(result)


def anchors(visible):
    found = set(re.findall(r"<(?:a|span)\b[^>]*\b(?:id|name)=[\"']([^\"']+)[\"']", visible))
    # ATX headings are used by the repository; support Setext headings too.
    headings = []
    lines = visible.splitlines()
    for i, line in enumerate(lines):
        match = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            headings.append(match[1])
        elif i and re.fullmatch(r" {0,3}(?:=+|-+)\s*", line) and lines[i - 1].strip():
            headings.append(lines[i - 1].strip())
    counts = {}
    for heading in headings:
        heading = re.sub(r"!?\[([^]]+)\]\([^)]*\)", r"\1", heading)
        heading = re.sub(r"<[^>]+>", "", heading)
        slug = re.sub(r"[^\w\-\s]", "", heading.lower()).replace(" ", "-")
        count = counts.get(slug, 0)
        candidate = slug if not count else f"{slug}-{count}"
        while candidate in found:
            count += 1
            candidate = f"{slug}-{count}"
        counts[slug] = count + 1
        found.add(candidate)
    return found


def local_destination(source, destination):
    """Normalize a repository-relative destination, or return None for external URLs."""
    url = urllib.parse.urlsplit(destination)
    if url.scheme or url.netloc:
        # Also validate links to current main in this repository; historical
        # commit/tag URLs and unrelated external links are intentionally offline.
        prefix = re.match(r"^/(?:Farhad-V|Farhad-Valizadegan)/Web-KanbanFlow/(?:blob|tree)/main/(.*)$", url.path, re.I)
        if url.scheme not in {"http", "https"} or url.netloc.lower() != "github.com" or not prefix:
            return None
        path = prefix[1]
        target = posixpath.normpath(urllib.parse.unquote(path))
    elif not url.path:
        target = source
    else:
        path = urllib.parse.unquote(url.path)
        target = posixpath.normpath(path.lstrip("/") if path.startswith("/") else posixpath.join(posixpath.dirname(source), path))
    return target, urllib.parse.unquote(url.fragment)


def check_link(source, destination, tracked, directories, text_by_path):
    local = local_destination(source, destination)
    if local is None:
        return None
    target, fragment = local
    if target not in tracked and target not in directories:
        return f"missing or wrong-case tracked path: {target}"
    if fragment and target in text_by_path and not re.fullmatch(r"L\d+(?:-L\d+)?", fragment):
        if fragment not in anchors(text_by_path[target]):
            return f"missing Markdown anchor #{fragment} in {target}"
    return None


def normalize(source):
    return source.replace("\r\n", "\n").replace("\r", "\n").strip()


def png_source(data):
    """Read PlantUML source embedded in the PNG's international text chunk."""
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("invalid PNG signature")
    offset = 8
    while offset + 12 <= len(data):
        size, kind = struct.unpack_from(">I4s", data, offset)
        end = offset + size + 12
        if end > len(data):
            raise ValueError("truncated PNG chunk")
        chunk = data[offset + 8:end - 4]
        offset = end
        if kind != b"iTXt" or not chunk.startswith(b"plantuml\0"):
            continue
        flags, method = chunk[9:11]
        _, _, payload = chunk[11:].split(b"\0", 2)
        if flags == 1 and method == 0:
            payload = zlib.decompress(payload)
        elif flags != 0:
            raise ValueError("unsupported PNG text compression")
        return payload.decode("utf-8")
    raise ValueError("PNG lacks PlantUML source metadata")


def svg_source(data):
    """Decode legacy SRC comments or newer plantuml-src processing instructions."""
    match = re.search(rb"<!--SRC=\[([0-9A-Za-z_-]+)\]-->", data)
    if not match:
        match = re.search(rb"<\?plantuml-src ([0-9A-Za-z_-]+)\?>", data)
    if not match:
        raise ValueError("SVG lacks PlantUML SRC metadata")
    encoded = match[1].decode("ascii").translate(PLANTUML_ALPHABET)
    return zlib.decompress(base64.b64decode(encoded + "=" * (-len(encoded) % 4)), -15).decode("utf-8")


def preview_matches(source, preview, kind):
    source = normalize(source)
    if kind == ".png":
        rendered = normalize(png_source(preview))
        # CLI's documented -Playout=smetana flag adds the pragma to metadata;
        # remove only that synthetic line when absent in the canonical source.
        if not re.search(r"^!pragma layout smetana$", source, re.M):
            rendered = re.sub(r"^(@startuml[^\n]*\n)!pragma layout smetana\n", r"\1", rendered, count=1)
        rendered = re.sub(r"\n\s*\d+\.\d+\.\d+\s*$", "", rendered)
    else:
        # SVG metadata contains the single diagram body, without outer markers.
        source = re.sub(r"^@startuml[^\n]*\n|\n@enduml\s*$", "", source)
        rendered = svg_source(preview)
        if not re.search(r"^!pragma layout smetana$", source, re.M):
            rendered = re.sub(r"^!pragma layout smetana\n", "", rendered, count=1)
    return normalize(rendered) == normalize(source)


def published_releases():
    """Read the public GitHub release list; never publish or modify anything."""
    releases, page = [], 1
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "KanbanFlow-docs-check"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    while True:
        url = f"https://api.github.com/repos/{REPO}/releases?per_page=100&page={page}"
        request = urllib.request.Request(url, headers=headers)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(request, timeout=20) as response:
                    batch = json.load(response)
                break
            except urllib.error.HTTPError as error:
                if attempt == 2 or error.code not in {502, 503, 504}:
                    raise
                print(f"GitHub release API returned HTTP {error.code}; retrying read ({attempt + 1}/2).", file=sys.stderr)
                time.sleep(2 ** attempt)
        if not isinstance(batch, list):
            raise ValueError("unexpected GitHub release response")
        releases.extend(batch)
        if len(batch) < 100:
            break
        page += 1
    return {entry["tag_name"]: entry["published_at"][:10] for entry in releases
            if not entry["draft"] and not entry["prerelease"] and entry["published_at"] and VERSION.fullmatch(entry["tag_name"])}


def release_errors(index, docs_index, tags, tracked, published=None):
    errors = []
    versions = {tag for tag in tags if VERSION.fullmatch(tag)}
    rows = re.findall(r"^\|\s*(v\d+\.\d+\.\d+)\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|.*$", index, re.M)
    indexed = dict(rows)
    if not rows or len(indexed) != len(rows):
        errors.append("release index missing rows or repeating a version")
    latest = re.search(r"^## Latest source tag\n\s*\[(v\d+\.\d+\.\d+)\]", index, re.M)
    if not versions:
        errors.append("no stable version tags in checkout; fetch tags first")
    elif not latest or latest[1] != max(versions, key=lambda version: tuple(map(int, VERSION.fullmatch(version).groups()))):
        errors.append("latest source tag section disagrees with checked-out stable Git tags")
    docs_versions = {f"v{version}" for version in re.findall(r"^\|\s*(\d+\.\d+\.\d+)\s*\|", docs_index, re.M)}
    if docs_versions != set(indexed):
        errors.append(f"documentation release navigation does not match release index: {sorted(docs_versions ^ set(indexed))}")
    for version, _ in rows:
        if version not in versions:
            errors.append(f"indexed version has no Git tag: {version}")
        path = f"docs/SDLC/07-Deployment-Release/Release-History/{version}.md"
        if path not in tracked:
            errors.append(f"indexed version missing tracked record: {path}")
        row = next(line for line in index.splitlines() if re.match(rf"^\|\s*{re.escape(version)}\s*\|", line))
        if f"]({version}.md)" not in row or f"](https://github.com/{REPO}/releases/tag/{version})" not in row:
            errors.append(f"release row {version} lacks canonical local record or GitHub publication reference")
        if f"](SDLC/07-Deployment-Release/Release-History/{version}.md)" not in docs_index:
            errors.append(f"documentation index lacks local record link for {version}")
    if published is not None and indexed != published:
        errors.append(f"published stable release index differs from GitHub (index: {indexed}; GitHub: {published})")
    return errors



def layout_errors(tracked):
    """Keep the canonical documentation entry points and numbered phase files unambiguous."""
    errors = []
    top = {p.split('/')[1] for p in tracked if p.startswith('docs/') and len(p.split('/')) > 1}
    expected = {"README.md", "diagram-guide.md", "SDLC", "prototype"}
    if top != expected:
        errors.append(f"documentation entry-point layout differs: {sorted(top ^ expected)}")
    sdlc = {p.split('/')[2] for p in tracked if p.startswith('docs/SDLC/') and len(p.split('/')) > 2}
    expected_sdlc = set(CANONICAL_DELIVERABLES) | {"README.md", "DELIVERABLES.md"}
    if sdlc != expected_sdlc:
        errors.append(f"canonical SDLC phase layout differs: {sorted(sdlc ^ expected_sdlc)}")
    for phase, documents in CANONICAL_DELIVERABLES.items():
        prefix = f"docs/SDLC/{phase}/"
        expected_paths = {prefix + name for name in documents}
        actual = {p for p in tracked if p.startswith(prefix) and "/" not in p[len(prefix):]
                  and re.match(r"^\d{2}-\(", p[len(prefix):])}
        if actual != expected_paths:
            errors.append(f"{phase}: numbered deliverable paths differ: {sorted(actual ^ expected_paths)}")
        if prefix + "README.md" not in tracked:
            errors.append(f"{phase}: missing phase index")
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-published", action="store_true", help="compare stable release publication dates with GitHub REST API")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parents[1]
    tracked = tracked_paths(root)
    directories = {"."}
    directories.update(str(parent) for path in tracked for parent in Path(path).parents)
    markdown = {path: markdown_parts(read_markdown(root, path)) for path in sorted(tracked) if path.lower().endswith(".md")}
    text_by_path = {path: visible for path, (visible, _) in markdown.items()}
    errors = layout_errors(tracked)
    link_count = inline_count = preview_count = 0
    for path, (visible, blocks) in markdown.items():
        source_links = []
        for line, destination in links(visible):
            if local_destination(path, destination) is None:
                continue
            link_count += 1
            problem = check_link(path, destination, tracked, directories, text_by_path)
            if problem:
                errors.append(f"{path}:{line}: {problem} ({destination})")
            target, _ = local_destination(path, destination)
            if target.endswith(".puml"):
                source_links.append(target)
        if blocks:
            inline_count += len(blocks)
            if len(blocks) != len(source_links):
                errors.append(f"{path}: {len(blocks)} inline PlantUML blocks but {len(source_links)} source links")
            for (line, block), target in zip(blocks, source_links):
                if target in tracked and normalize(block) != normalize((root / target).read_text(encoding="utf-8")):
                    errors.append(f"{path}:{line}: inline PlantUML differs from {target}")
    for source in sorted(path for path in tracked if path.endswith(".puml")):
        previews = [str(Path(source).with_suffix(ext)) for ext in (".png", ".svg")]
        existing = [path for path in previews if path in tracked]
        if not existing:
            errors.append(f"{source}: missing tracked PNG or SVG preview")
            continue
        for path in existing:
            preview_count += 1
            try:
                if not preview_matches((root / source).read_text(encoding="utf-8"), (root / path).read_bytes(), Path(path).suffix):
                    errors.append(f"{path}: stale source metadata; regenerate from {source}")
            except (ValueError, zlib.error, IndexError, UnicodeError) as error:
                errors.append(f"{path}: unverifiable preview: {error}")
    try:
        published = published_releases() if args.verify_published else None
        errors.extend(release_errors(text_by_path[RELEASE_INDEX], text_by_path[DOCS_INDEX], git(root, "tag", "--list").splitlines(), tracked, published))
    except (OSError, ValueError, KeyError) as error:
        errors.append(f"release metadata verification failed: {error}")
    print(f"Checked {len(markdown)} Markdown files, {link_count} repository links, {inline_count} inline PlantUML blocks and {preview_count} previews.")
    print("Release checks: local Git tags and index navigation" + (" plus GitHub publication dates." if args.verify_published else "; remote publication dates not queried."))
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("Documentation checks passed. Embedded preview source matches; visual accuracy remains a manual review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

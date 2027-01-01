# KanbanFlow Diagram Guide

This guide defines how to author, render, and maintain diagrams alongside KanbanFlow documentation. Use PlantUML for the documentation categories already using `.puml` sources and committed PNG or SVG previews. GitHub displays the image preview; a fenced `plantuml` block provides readable source but does not itself provide a native GitHub diagram preview.

## Files and ownership

Keep each diagram close to the document it explains. The standalone `.puml` file is the canonical diagram source. Each model has a single inline owner, preferably the numbered deliverable and section explaining it. Historical reference documents retain their source blocks and link to that owner rather than repeat the same preview. If the document also includes a fenced PlantUML block, keep its contents identical to that source. Generate the PNG or SVG from the source and commit the source, preview and explanatory document together.

```text
docs/<category>/
  <document>.md
  diagrams/
    <document>.puml
    <document>.png
```

Most topic documents use the document basename for the diagram files. Existing SDLC guides use names such as `workflow.puml` and `lifecycle.puml`; preserve meaningful existing names and update all references when renaming. Canonical phase diagram folders use `Diagrams/` for phases 1–6 and `diagrams/` for phases 7–8; older supporting records preserve their nested diagram pairs. Milestone diagrams stay with their supporting records in [Planning reference](SDLC/01-Project-Planning/Reference/Project-Management/milestones.md).

For a document in a category folder, use relative links:

```markdown
![Short description of the diagram](diagrams/example.png)
[PlantUML source](diagrams/example.puml)
```

Describe the diagram's main message in surrounding prose so the document remains useful without the image. Use descriptive alternative text. The document author maintains the explanation, source, and preview; the reviewer checks their agreement with the supporting evidence.

## Choose a diagram

| Diagram type | Use when | Check against |
| --- | --- | --- |
| Activity | Showing a workflow, decision, review gate, or recovery path | Actual process steps and decision conditions |
| Sequence | Showing browser, API, and database interactions | Request handlers, authorization, and transaction boundaries |
| Component or context | Showing responsibilities and external systems | Implemented services and explicitly stated boundaries |
| Entity relationship | Explaining data relationships | Database migrations, keys, and model relationships |
| State | Showing allowed lifecycle transitions | Validation rules and status handling |
| Use case | Explaining actors and authorized capabilities | Routes, policies, and membership rules |

Prefer one clear question per diagram. Split a diagram when it mixes product scope, detailed implementation, and release procedures. Mark proposed behavior and historical snapshots explicitly; a diagram is an explanation, not proof that a feature or verification step is complete.

## Content and style conventions

- Use KanbanFlow consistently, with workspace, project, board, column, and task terminology.
- Add a short title and distinguish actors from application components and stored data.
- Label arrows and decision branches when their meaning is not clear from context.
- Include relevant failure, rejection, or rollback paths when explaining behavior that can fail.
- Keep text readable at normal document width; avoid tiny labels and unnecessary crossing lines.
- Use the approved high-contrast dark palette: #0B1422 canvas, #7DD3FC connectors, #67E8F9 titles, teal persistence/success, purple authorization and amber failure/recovery. Never rely on color alone to communicate status.
- Keep credentials, personal data, local machine details, and secret configuration values out of diagrams.
- Use self-contained sources where practical. Review includes and external resources before rendering; avoid undocumented remote dependencies.
- Separate a historical release's behavior from current behavior and future plans.

## Render locally

Use Java and a trusted PlantUML JAR obtained from the [official PlantUML download page](https://plantuml.com/download). Record the renderer version in verification evidence when reproducibility matters. This refreshed diagram series was generated with PlantUML 1.2026.10. Existing PNG/formal SVG pairs retain their paths and use Smetana, while the three added SVGs use the default layout engine.

Example PowerShell commands, run from the repository root after replacing the JAR path with your installed location:

```powershell
$plantumlJar = 'C:\tools\plantuml.jar'
java -jar $plantumlJar -version
java -jar $plantumlJar -Playout=smetana -tpng docs/SDLC/04-System-Design/Diagrams/Documentation-Index/diagram-guide.puml
```

The PNG is written next to its `.puml` source. Smetana supports the diagrams used here without a separate Graphviz installation. If a chosen diagram needs a different layout engine, record that dependency and validate its output. Rendering success verifies syntax and generation, not the truth of the diagram's content.

Render only changed sources during a focused edit. A renderer upgrade may change image layout without changing meaning; review regenerated previews before including them in a commit. Do not regenerate unrelated images merely to make a small wording change.

## Review and verification

| Check | Expected evidence |
| --- | --- |
| Source validity | Renderer exits successfully and creates the expected image |
| Source consistency | Embedded PlantUML matches the standalone `.puml` file |
| Preview freshness | PNG was generated from the final reviewed source |
| Visual readability | Inspect the PNG for clipped text, unreadable labels, or ambiguous paths |
| Relative links | Image and source links resolve from the containing Markdown file |
| Technical accuracy | Behavior matches the referenced code, configuration, or documented decision |
| Scope accuracy | Proposed, historical, and implemented behavior are clearly distinguished |
| Change hygiene | Review the diff and commit only the intended document assets |

Open the resulting image before committing. After pushing, check the document on GitHub for its preview and source links. Record unavailable checks honestly; a successful local render does not demonstrate a live GitHub preview or application behavior.

## Automated documentation checks

From the Git checkout root, use Python 3.10+ and Git (no Python packages or Java required). Fetch tags when using a shallow or tagless checkout. Stage new documentation and assets before checking so the same tracked-file inventory is tested as in CI.

```sh
git fetch --tags
python scripts/check_docs.py
python -B -m unittest discover -s scripts -p 'test_check_docs.py'
python scripts/check_docs.py --verify-published
```

`check_docs.py` validates repository-relative Markdown links and images (including case, directory paths, and Markdown headings), reference definitions, and this repository's `blob/main` / `tree/main` URLs. It skips fenced code examples, unrelated external websites, historical commit/tag URLs, and non-Markdown fragments. It is a focused checker for the Markdown conventions used here, not a general CommonMark parser or a live website crawler.

It checks inline PlantUML against its ordered source links, and compares each tracked `.puml` file with the source metadata embedded by PlantUML in its sibling PNG or SVG preview (legacy SRC comment and current plantuml-src processing instruction formats supported). Missing or stale metadata fails the check. The documented CLI-added Smetana layout directive and renderer version are normalized in PNG metadata; SVG metadata contains the diagram body without its outer `@startuml` / `@enduml` markers. This verifies source freshness, **not** visual correctness, renderer provenance, semantic accuracy, or unchanged image pixels. Render changed diagrams with the documented renderer and visually inspect the result as well.

The offline release checks compare source tags, the latest-tag section, indexed release record links, and documentation navigation. `--verify-published` also fetches the published stable release list from the read-only GitHub REST API and checks the exact UTC publication dates. This needs network access; temporary HTTP 502/503/504 responses are retried at most twice. Unavailable remote data is a failed check, not a presumed pass. A local `GITHUB_TOKEN` may be supplied for rate limits, but is not required for this public repository. Historical tag-only versions and draft/prerelease records are not treated as published stable releases.

The [Documentation checks workflow](../.github/workflows/docs.yml) runs the tests and the published-release comparison on pull requests and main pushes without touching application data, tags, or releases. It complements, rather than replaces, application tests and manual technical/visual review.

## Troubleshooting

| Symptom | Action |
| --- | --- |
| Source appears as plain code on GitHub | Add the committed PNG preview with a relative image link |
| Preview is missing | Check path spelling, filename case, committed image, and branch |
| Image shows old wording | Render the final source again and stage the regenerated PNG |
| Renderer reports syntax errors | Fix the reported source location, then render again |
| Layout requires Graphviz | Try the documented Smetana command or record and install the required engine |
| Diagram is too wide | Shorten labels or split it into focused diagrams |
| Embedded block differs from source | Reconcile with the canonical `.puml` and regenerate the preview |

## Mermaid and migration

Mermaid can be used for small diagrams where native GitHub rendering is useful, but keep the PlantUML assets required by the existing documentation structure. Avoid maintaining two independent diagrams of the same behavior. When changing a diagram format, update the document, remove only superseded assets after checking references, and explain the change in the commit.

## Related documentation

- [Documentation index](README.md)
- [Documentation traceability](SDLC/01-Project-Planning/Reference/Project-Management/documentation-traceability.md)
- [Release verification template](SDLC/07-Deployment-Release/Release-History/verification-template.md)
- [Release checklist](SDLC/07-Deployment-Release/Release-History/release-checklist.md)

## Diagram maintenance workflow

![KanbanFlow diagram authoring and review workflow](SDLC/04-System-Design/Diagrams/Documentation-Index/diagram-guide.png)

[PlantUML source](SDLC/04-System-Design/Diagrams/Documentation-Index/diagram-guide.puml)

```plantuml
@startuml
skinparam backgroundColor #0B1422
skinparam defaultFontName SansSerif
skinparam defaultFontColor #E8F3FF
skinparam defaultFontSize 14
skinparam shadowing false
skinparam ArrowColor #7DD3FC
skinparam ArrowFontColor #DCEBFA
skinparam lineColor #7DD3FC
skinparam stereotypeFontColor #E8F3FF
skinparam TitleFontColor #67E8F9
skinparam CaptionFontColor #A5C3DF
skinparam noteBackgroundColor #24384F
skinparam noteBorderColor #FBBF24
skinparam noteFontColor #F1F7FF
skinparam packageBackgroundColor #122237
skinparam packageBorderColor #60A5FA
skinparam packageFontColor #93C5FD
skinparam actorBorderColor #67E8F9
skinparam actorFontColor #E7F5FF
skinparam usecaseBackgroundColor #163C4A
skinparam usecaseBorderColor #67E8F9
skinparam usecaseFontColor #F3FAFF
skinparam classBackgroundColor #18364F
skinparam classBorderColor #60A5FA
skinparam classFontColor #F1F7FF
skinparam classAttributeFontColor #D9EAFE
skinparam classStereotypeFontColor #93C5FD
skinparam classFontStyle bold
skinparam componentBackgroundColor #173E4A
skinparam componentBorderColor #67E8F9
skinparam componentFontColor #F2F9FF
skinparam rectangleBackgroundColor #1A344D
skinparam rectangleBorderColor #60A5FA
skinparam rectangleFontColor #EAF6FF
skinparam databaseBackgroundColor #40304D
skinparam databaseBorderColor #C084FC
skinparam databaseFontColor #F6EAFE
skinparam nodeBackgroundColor #18364F
skinparam nodeBorderColor #60A5FA
skinparam nodeFontColor #EAF6FF
skinparam artifactBackgroundColor #174A43
skinparam artifactBorderColor #5EEAD4
skinparam artifactFontColor #F0FDFA
skinparam activityBackgroundColor #163C4A
skinparam activityBorderColor #67E8F9
skinparam activityFontColor #F0FAFF
skinparam activityDiamondBackgroundColor #4B3651
skinparam activityDiamondBorderColor #C084FC
skinparam activityDiamondFontColor #FAF0FF
skinparam activityStartColor #5EEAD4
skinparam activityEndColor #5EEAD4
skinparam stateBackgroundColor #1B3C52
skinparam stateBorderColor #7DD3FC
skinparam stateFontColor #EAF6FF
skinparam stateStartColor #5EEAD4
skinparam stateEndColor #5EEAD4
skinparam sequenceParticipantBorderColor #7DD3FC
skinparam sequenceParticipantBackgroundColor #163C4A
skinparam sequenceParticipantFontColor #F3FAFF
skinparam sequenceLifeLineBorderColor #5D85AA
skinparam sequenceArrowColor #7DD3FC
skinparam sequenceArrowFontColor #E8F3FF
skinparam sequenceGroupBorderColor #A78BFA
skinparam sequenceGroupHeaderFontColor #E9D5FF
skinparam sequenceGroupBackgroundColor #20324B
skinparam sequenceDividerBackgroundColor #24384F
skinparam sequenceDividerFontColor #E8F3FF
skinparam responseMessageBelowArrow true
skinparam entityBackgroundColor #18364F
skinparam entityBorderColor #60A5FA
skinparam entityFontColor #EAF6FF
skinparam interfaceBackgroundColor #174A43
skinparam interfaceBorderColor #5EEAD4
skinparam interfaceFontColor #E8F3FF
skinparam legendBackgroundColor #20324B
skinparam legendBorderColor #A78BFA
skinparam legendFontColor #F1F7FF

title KanbanFlow Documentation Diagram Workflow
start
:Identify document purpose and evidence; <<#1D4060>>
:Update canonical PlantUML source; <<#1D4060>>
:Match embedded source in Markdown; <<#1D4060>>
:Render PNG preview locally; <<#1D4060>>
if (Syntax, links, and visual review pass?) then (yes)
 :Commit document, source, and preview together; <<#174A43>>
else (no)
 :Correct source or layout and render again; <<#1D4060>>
endif
stop
@enduml
```

## Current contextual models and review

- [Actor and authorization use cases](SDLC/02-Requirements-Engineering/Diagrams/current-role-use-cases-dark.svg)
- [Persisted task lifecycle](SDLC/03-System-Analysis/Diagrams/current-task-state-dark.svg)
- [Proposed system evolution](SDLC/03-System-Analysis/Diagrams/proposed-system-evolution-dark.svg)

[Documentation expansion and contextual diagram verification](SDLC/06-Testing/Reference/sdlc-expansion-verification.md) lists all 34 updated documents, inline diagram owners and verification evidence. Historical assets remain where they were; no prior evidence is deleted or moved.

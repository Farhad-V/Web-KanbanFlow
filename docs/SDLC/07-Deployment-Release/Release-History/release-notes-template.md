# KanbanFlow Release Notes Template

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and use

Use this document to prepare notes for an actual KanbanFlow source release. It provides a copyable format and review guidance; it is not itself a published release, version approval, or deployment record.

Replace all placeholders with observed facts. Keep draft identity and missing evidence explicit. Do not invent dates, reviewers, test counts, user research, compatibility claims, or publication links.

## Copyable notes format

The following block is a template. Optional sections may be removed when genuinely irrelevant; required upgrade and known-gap information must remain clear.

````markdown
# KanbanFlow <version>

Status: <Draft or Published>
Published UTC date: <Actual date when published, or pending>
Tag: <Exact version tag>
Source commit: <Full SHA>
Previous release: <Baseline tag>

<One short paragraph describing the concrete user-visible outcome.>

## Added
- <New capability and who benefits; omit if none.>

## Fixed
- <Trigger/problem and corrected behavior; omit if none.>

## Changed and compatibility
- <Behavior, API, permission, runtime, or data effects.>
- <Affected users and any incompatible transition.>

## Validation
| Check | Tested commit/environment | Result | Evidence |
| --- | --- | --- | --- |
| Backend tests | <SHA, runtime, database> | <Actual result/counts> | <Log or CI link> |
| Frontend lint/build | <SHA, runtime> | <Actual result> | <Evidence> |
| Browser journeys | <SHA, browser, scenarios> | <Actual result or not run> | <Evidence/reason> |
| Relevant contention/recovery checks | <Environment/scenario> | <Actual result or not applicable with reason> | <Evidence/reason> |

<Explicit failed, skipped, or unverified boundaries.>

## Upgrade
- Migrations/data: <Actual required changes, or checked none.>
- Configuration: <Actual settings/host changes, or checked none.>
- Dependencies/runtime: <Actual requirement changes, or checked none.>
- Assets/services: <Rebuild/restart instructions as applicable.>
- Compatibility/recovery: <Limits and link to verified guidance.>

## Known issues
- <Open defect, policy decision, or verification gap and practical impact.>

## Source and publication
- Release: <Actual published URL, or pending in draft.>
- Comparison: <Actual previous-tag to new-tag comparison.>
- Verification record: <Actual evidence link.>
````

## Identity and version rules

Confirm the actual version using the [version policy](../../01-Project-Planning/Reference/Project-Management/versioning-strategy.md). Publication date is the actual release date, not a guessed implementation date.

Record exact commit/tag identity. Main can advance after release; immutable tag/commit references anchor historical evidence. A draft or local tag is not a published release.

Keep package/lockfile metadata, README version, changelog, notes, and tag consistent for the selected candidate. This template update does not bump the application version.

## Describe changes for users

Lead with the problem and resulting behavior. Explain additions, fixes, and compatibility effects at the level needed to understand the release. A raw commit list is supporting history rather than sufficient release notes.

For permission changes, identify affected users and access effects. For configuration fixes, identify the concrete host/session or runtime dependency. Avoid unrelated implementation detail, unsupported productivity claims, and vague descriptions such as “improvements” without explaining them.

## Validation and evidence

Record checks actually run against the final candidate. Historical counts from older releases cannot demonstrate a changed commit. Include the environment and actual logs/CI links when available.

Current [CI](../../../../.github/workflows/ci.yml) runs backend tests and frontend lint/build. [Backend tests](../../../../backend/phpunit.xml) use SQLite; they do not establish MySQL contention. Builds do not establish browser usability, deployment, or backup recovery.

Use the [verification template](verification-template.md). Label not-run and not-applicable checks honestly with a reason rather than implying they passed.

## Upgrade communication

Assess migrations, stored data, API/behavior compatibility, configuration, dependencies, assets, and service restarts. Say “none” only after reviewing the actual change.

Use deployment-specific URLs and avoid publishing secrets. Local development examples must be labeled local. Refer to [upgrade and rollback guidance](upgrade-and-rollback.md); a code checkout does not restore records or automatically reverse schema changes.

No database reset command should be presented as an ordinary upgrade step.

## Known issues and policy decisions

Older release notes retain the manager remove/re-add issue; v1.1.1 records its owner-only correction. New notes must distinguish that historical fix from fresh candidate checks and any new regressions.

Record other open defects, failed criteria, and operational limits specific to the candidate. The absence of a reported issue is not a guarantee of defect-free software.

If an older defect is fixed, name the corrected behavior and actual evidence. Preserve historical release context rather than silently changing what an earlier version delivered.

## Draft, publication, and correction

Prepare notes before publication and verify the final candidate after metadata/source changes. Follow the [release checklist](release-checklist.md) and [pipeline](../../01-Project-Planning/Reference/Project-Management/release-pipeline.md).

Publishing notes and pushing a tag are distinct operations. Verify final title, body, tag, draft/prerelease status, and source identity. If publication fails, inspect remote state before retrying.

Correct factual notes errors explicitly. Do not silently move a published source tag; released code fixes need a new verified version.

## Review checklist

- Is the version and exact source identity correct?
- Are user-visible changes explained and scope accurate?
- Are permission/compatibility effects explicit?
- Do validation claims have fresh candidate evidence?
- Are upgrade steps checked and environment-specific?
- Are known issues and unverified boundaries visible?
- Do publication/comparison/evidence links point to real records?
- Are secrets and personal data absent?
- Is source publication distinct from production deployment?

## Maintenance and examples

Consult the [release index](README.md) and existing version records for historical examples. Update this template when evidence practices, metadata, tooling, or operational requirements change.

Synchronize the PlantUML source and rendered preview. Do not copy historical results from examples into a future release.

## PlantUML diagram

![KanbanFlow release notes preparation](diagrams/release-notes-template.png)

[Editable source](diagrams/release-notes-template.puml)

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

title KanbanFlow Release Notes Preparation
start
:Identify version, baseline, and exact commit; <<#174A43>>
:Describe user-visible changes and compatibility; <<#1D4060>>
:Attach fresh verification and explicit gaps; <<#1D4060>>
:Record upgrade steps and known issues; <<#174A43>>
:Check metadata, links, and factual accuracy; <<#1D4060>>
if (Release publication authorized?) then (yes)
 :Publish and verify final notes; <<#174A43>>
else (no)
 :Keep notes clearly marked draft; <<#1D4060>>
endif
stop
@enduml
```
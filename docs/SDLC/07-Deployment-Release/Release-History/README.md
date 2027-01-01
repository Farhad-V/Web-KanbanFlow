# KanbanFlow Releases

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and evidence boundary

This section records published source releases and provides working guidance for preparing, verifying, publishing, upgrading, and assessing rollback. The [changelog](../../../../CHANGELOG.md) remains the main released change history.

A release record describes a particular source version and its reported validation. It does not establish production deployment, a service-level guarantee, or verified data recovery. Historical results are not fresh test evidence for current main.

## Latest source tag

[v1.2.0](v1.2.0.md) — 2026-10-11: responsive workbench redesign, motion and session retry improvements. Its annotated tag resolves to source commit [`a37c3a3`](https://github.com/Farhad-V/Web-KanbanFlow/commit/a37c3a3c864a78b30ce10f0b0f8114c84c6811a0). The GitHub Release is separately published; neither identity proves deployment.

## Published release index

| Version | Published UTC date | Main focus | Record |
| --- | --- | --- | --- |
| v1.2.0 | 2026-10-11 | Workbench UI, responsive motion, and session retry clarity. | [Local record](v1.2.0.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.2.0) |
| v1.1.1 | 2026-10-10 | Owner-only membership, session recovery, and regression coverage. | [Local record](v1.1.1.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.1.1) |
| v1.1.0 | 2026-10-07 | Light/Dark/System themes and broader UI/UX. | [Local record](v1.1.0.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.1.0) |
| v1.0.2 | 2026-10-06 | Session configuration, analytics refresh, and naming. | [Local record](v1.0.2.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.0.2) |
| v1.0.1 | 2026-10-06 | Privacy, authorization, ordering, and interactions. | [Local record](v1.0.1.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.0.1) |
| v1.0.0 | 2026-07-25 | Initial portfolio release. | [Local record](v1.0.0.md) · [GitHub release](https://github.com/Farhad-V/Web-KanbanFlow/releases/tag/v1.0.0) |

Dates are publication dates recorded by GitHub, not reconstructed implementation or decision dates. The older v0.1.0 tag exists but had no published release in the retrieved release list; no complete release claims are inferred from it.

The stable publication list and annotated tags were rechecked against GitHub on 2026-12-31. This index is maintained documentation, not a live feed. Run the [documentation checks](../../../diagram-guide.md#automated-documentation-checks) to compare publication dates and references again before a new release. Older release records preserve the evidence and publication boundaries recorded at the time.

## Candidate verification records (not releases)

- [Candidate `469791aa9689`, 2026-12-31](candidates/469791aa9689.md) — exact integrated source evidence for the follow-up quality scope; automatic checks PASSED while the publication decision remains BLOCKED. The record's later documentation commit is distinct from the tested source SHA.

## Release operations directory

| Document | Purpose |
| --- | --- |
| [Unreleased changes](unreleased.md) | Snapshot of later commits and working changes; distinguish them from published versions. |
| [Release checklist](release-checklist.md) | Preparation, verification, publication, and final checks. |
| [Verification template](verification-template.md) | Exact commit/environment evidence and known gaps. |
| [Repeatable evidence collection](verification-template.md#repeatable-exact-candidate-collection) | Read-only candidate identity, package/lockfile, baseline/publication, and exact CI check ledger. |
| [Upgrade and rollback](upgrade-and-rollback.md) | Compatibility, configuration, rebuild, data, and recovery boundaries. |
| [Release notes template](release-notes-template.md) | User-visible changes, validation, upgrades, and limitations. |
| [Version policy](../../01-Project-Planning/Reference/Project-Management/versioning-strategy.md) | Major/minor/patch assessment and metadata consistency. |
| [Release pipeline](../../01-Project-Planning/Reference/Project-Management/release-pipeline.md) | Manual source-release sequence and current automation limits. |

## How to use the section

### Understand a published version

Read its record and published notes, resolve the exact tag, and review known issues and upgrade effects. Consult later release records for corrections without backdating them into an older version.

### Assess current source

Compare main with the latest published tag and inspect actual Git history. Main can advance without a new application version. The unreleased document is a snapshot that needs maintenance; it is not an automatically complete commit list.

### Prepare a new release

Agree scope/version, align metadata, record changes and upgrade effects, and verify the final candidate. Publish only within the authorized action, then confirm the tag and release identities.

### Upgrade or recover

Review the target version, environment, data compatibility, and backup/recovery needs. Follow the project setup and upgrade guidance. Do not use database reset commands as ordinary upgrade steps or assume code rollback restores data.

## Source and delivery identities

| Identity | Meaning |
| --- | --- |
| Working tree | Local changes that may not be committed. |
| Main commit | Integrated source, possibly newer than the published release. |
| Annotated tag | Source identity for a version when pushed and verified. |
| GitHub release | Published title/notes associated with a tag. |
| Runtime deployment | Application services running in a particular environment. |

These states must be verified separately. A successful push or CI job does not prove release-note publication or production availability.

## Required evidence for a release

- Exact source commit and tag identity.
- User-visible changes and compatibility assessment.
- Relevant test/build/browser/concurrency results tied to that candidate.
- Environment and configuration assumptions.
- Upgrade, migration, dependency, rebuild, and restart effects.
- Known defects, failed/skipped checks, and operational limitations.
- Published notes and final remote identity verification.

Use the verification template rather than copying old passing counts into a new release.

## Current verification and automation limits

The [application CI workflow](../../../../.github/workflows/ci.yml) runs backend tests, frontend session tests, lint and build. Separate workflows verify [isolated MySQL contention and database recovery](../../../../.github/workflows/mysql-isolated-verification.yml) and [documentation links/diagram metadata/published release references](../../../../.github/workflows/docs.yml). The [isolated browser acceptance workflow](../../../../.github/workflows/browser-acceptance.yml) separately verifies specified protected journeys and retains candidate-specific evidence. None of these workflows automatically publishes tags/releases, deploys services, or proves production recovery.

Backend unit/feature tests use [in-memory SQLite](../../../../backend/phpunit.xml); they do not establish MySQL contention or browser usability. The isolated MySQL and browser workflows have their own bounded evidence. Production operation, target-specific backup/restore, and deployment still require separate authorization and verification.

## Known issue and historical qualifications

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. Older release notes retain the original issue; v1.1.1 records its correction. See the [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md).

Earlier release notes may describe issues later corrected, including authentication defaults, analytics refresh, and the local folder rename. Preserve that historical context and identify the later correction instead of implying the older release had it.

## Record structure and maintenance

Each release document should identify the version, publication/source links, changes, historical validation, upgrade effects, and known issues. New records must not fabricate reviewers, dates, research, or checks.

Keep package/lockfile metadata, README version, changelog, tag, and notes consistent when preparing an actual release. This documentation update does not bump the application version or create a tag.

Correct inaccurate notes explicitly; never silently retarget a published version tag. If publication fails, inspect remote state before retrying or recreating records.

## Diagrams and related documentation

Where a record or guide includes a diagram, keep its inline PlantUML, editable source in [diagrams](diagrams), and GitHub-visible PNG preview in agreement. Update both source copies and regenerate previews when diagrams change.

Related guidance:

- [Quality and risk plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md)
- [Milestone index](../../01-Project-Planning/Reference/Project-Management/milestones.md)
- [SDLC guides](../../README.md)
- [Sprint guides](../../05-Implementation/Reference/Sprints/README.md)
- [Project setup](../../../../README.md)

## PlantUML diagram

![KanbanFlow release documentation lifecycle](diagrams/README.png)

[Editable source](diagrams/README.puml)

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

title KanbanFlow Release Documentation Lifecycle
left to right direction
rectangle "Published version records" as H #174A43
rectangle "Later main / local changes\nUnreleased snapshot" as U #1D4060
rectangle "Version and notes preparation" as P #1D4060
rectangle "Exact candidate verification" as V #1D4060
rectangle "Authorized tag and publication" as R #1D4060
rectangle "Remote identity and notes checks" as C #1D4060
H --> U
U --> P
P --> V
V --> R
R --> C
C --> H : new historical record
note bottom of R
Source publication is not deployment.
Existing published tags remain immutable.
end note
@enduml
```
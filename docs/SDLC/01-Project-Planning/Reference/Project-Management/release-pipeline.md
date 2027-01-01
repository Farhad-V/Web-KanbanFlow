# KanbanFlow Release Pipeline

## Purpose and current status

This guide describes source-release preparation, verification, tagging, publication, and final identity checks. It is a working manual process supported by CI, not an automatic deployment pipeline.

A commit on main, a successful workflow, an annotated tag, a GitHub release, and a running deployment are distinct states. Do not claim a later state from evidence of an earlier one.

## Current automation

The [CI workflow](../../../../../.github/workflows/ci.yml) runs for pushes to main and pull requests targeting main.

| Job | Current behavior | Boundary |
| --- | --- | --- |
| Backend Tests | PHP 8.4, Composer dependencies, test environment/key setup, Laravel tests. | Tests use SQLite configuration; do not establish MySQL contention. |
| Frontend Build and Lint | Node.js 24, npm ci, lint, and TypeScript/Vite build. | Does not establish browser usability or production runtime. |

Workflow permissions are contents: read. The workflow does not automatically create tags, publish releases, deploy services, or restore backups. Successful checks on an earlier commit are not proof of the final release commit.

## Release inputs

- Agreed scope and release candidate.
- Compatibility assessment for APIs, behavior, data, configuration, and dependencies.
- Relevant acceptance and risk criteria.
- Actual authorization for publication.
- Version choice and complete change/upgrade notes.
- Fresh check evidence and known limitations.

Use the [version policy](versioning-strategy.md), [quality plan](quality-and-risk-plan.md), and [release checklist](../../../07-Deployment-Release/Release-History/release-checklist.md).

## Stage 1 — Scope and compatibility

Identify what changes from the previous published version and which users are affected. Review migrations, environment changes, dependency updates, and security consequences.

Do not label documentation or later main commits as a published patch without a real version/tag/release. Existing published tags must not be silently moved or reused.

## Stage 2 — Metadata and notes

Align frontend package and lockfile version metadata, README version, changelog, release notes, and planned tag. Record user-visible behavior, fresh validation, upgrades, and known issues.

Prepare metadata before verifying the final candidate. If any source or metadata changes afterward, inspect the new commit and rerun affected checks; do not tag an unverified follow-up merely because an earlier candidate passed.

## Stage 3 — Review and verification

Review the scoped diff and demonstrate the agreed criteria. Run relevant backend checks, frontend lint/build, and affected browser or concurrency scenarios. Check documentation links and diagram consistency.

Integrate the reviewed change into main using the agreed workflow. Verify the resulting exact commit and its CI result. A pull request is a review mechanism; this guide does not invent mandatory branch-protection rules.

Record commit, environment, commands/scenarios, results, and gaps using the [verification template](../../../07-Deployment-Release/Release-History/verification-template.md). Link the v1.1.1 owner-only membership correction and recheck affected candidates; preserve historical issue wording in older release records.

## Stage 4 — Publication readiness

| Gate | Required evidence |
| --- | --- |
| Scope | Changes and exclusions are understood. |
| Version | Metadata and planned tag agree. |
| Verification | Relevant criteria demonstrated for the exact candidate; gaps explicit. |
| Compatibility | Upgrade/data/configuration effects documented. |
| Repository | Candidate identity confirmed and no unrelated pending work included. |
| Authorization | Publication is within the explicitly authorized action. |

A failed required criterion remains failed or pending. Record an explicit review decision for unresolved risk rather than silently declaring readiness.

## Stage 5 — Tag and publish

Create an annotated release tag on the verified commit. Confirm that the version is unused locally and remotely before publishing it. Push the exact tag and publish notes that describe changes, validation, upgrade effects, and known issues.

Use the [release notes template](../../../07-Deployment-Release/Release-History/release-notes-template.md). A tag push alone does not establish that GitHub release notes were published; verify both operations.

## Stage 6 — Final verification

- Resolve the remote tag to its exact commit and compare with the intended release.
- Verify the published release's tag, title, notes, and draft/prerelease state.
- Confirm local and remote main identity when synchronization is part of the task.
- Confirm no unrelated working changes were lost or included.
- Link the published release, comparison, and actual CI evidence.
- Record remaining issues and operational limitations.

Tag identity is the release anchor. Main may legitimately advance after publication; that does not retarget the release.

## Publication failures and recovery

| Failure | Response |
| --- | --- |
| Commit succeeds but push fails | Preserve the commit and inspect the remote state before retrying. |
| Tag pushes but release creation fails | Verify the existing tag and whether a release exists; retry creation without retagging. |
| API or Git transport reports an error | Verify remote identity; an error message alone may not describe final state. |
| Release notes contain a factual error | Make an explicit notes/documentation correction; preserve source-tag integrity. |
| Released code needs a fix | Prepare a new version with verification rather than silently replacing the released tag. |

Keep retries bounded and diagnose repeated failures. Never reset or recreate the repository merely because publication failed.

## Deployment and rollback boundary

Deployment requires separate environment-specific authorization and evidence. CI/source publication does not demonstrate service availability, smoke checks, data compatibility, or recovery.

Review [upgrade and rollback guidance](../../../07-Deployment-Release/Release-History/upgrade-and-rollback.md). Code rollback does not restore database records, and older security behavior can reintroduce defects. Data restoration needs its own verified procedure and authorized scope.

## Release history and maintenance

Use the [release index](../../../07-Deployment-Release/Release-History/README.md) and [changelog](../../../../../CHANGELOG.md) for historical records. Keep [unreleased changes](../../../07-Deployment-Release/Release-History/unreleased.md) distinct from published versions.

Update this pipeline when triggers, jobs, permissions, publication tooling, metadata, or deployment responsibilities change. Keep the inline/standalone PlantUML and preview synchronized. This documentation change does not create a new release.

## PlantUML diagram

![KanbanFlow release pipeline](diagrams/release-pipeline.png)

[Editable source](diagrams/release-pipeline.puml)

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

title KanbanFlow Release Pipeline
start
:Agree scope and compatibility; <<#1D4060>>
:Prepare version metadata and release notes; <<#1D4060>>
:Review final candidate and relevant checks; <<#1D4060>>
:Verify integrated main commit and CI; <<#174A43>>
if (Publication authorized and criteria met?) then (yes)
 :Create annotated tag on exact commit; <<#174A43>>
 :Push tag and publish GitHub release; <<#1D4060>>
 :Verify remote identities and published notes; <<#174A43>>
 :Record release evidence; <<#174A43>>
else (no)
 :Keep candidate unpublished; <<#1D4060>>
 :Record missing decision or failed check; <<#174A43>>
endif
stop
@enduml
```
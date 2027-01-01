# KanbanFlow Release Checklist

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## How to use this checklist

Copy or reference this checklist for an actual release candidate. Tick an item only after it is demonstrated; record not-applicable items with a reason and keep pending/failed checks explicit.

This document is a template, not a completed release or deployment record. No version bump, tag, publication, or production action is authorized merely by editing it.

## Release identity record

| Field | Value to record |
| --- | --- |
| Intended version/tag | Actual agreed value. |
| Previous published tag | Comparison baseline. |
| Candidate commit | Full SHA after final metadata/source changes. |
| Environment | Runtime, database, browser, and isolated setup. |
| Review/evidence | Actual reviewer and result links when available. |
| Publication authorization | Actual scope and evidence. |
| Known issues | Residual defects and verification gaps. |

Use the [verification template](verification-template.md) for detailed evidence and the [read-only candidate collector](verification-template.md#repeatable-exact-candidate-collection) to produce the initial source identity and fresh CI ledger. Agree the target/source scope first; collection never implies authorization to publish or deploy.

## 1. Scope and compatibility

- [ ] Identify user-visible changes since the previous published tag.
- [ ] Confirm included scope and exclusions.
- [ ] Review API/behavior compatibility and affected permissions.
- [ ] Assess migrations, stored data, configuration, runtime, and dependencies.
- [ ] Review security consequences and rollback limitations.
- [ ] Select the version using the [version policy](../../01-Project-Planning/Reference/Project-Management/versioning-strategy.md).
- [ ] Identify open decisions and dependencies.

A commit prefix or file count does not determine version significance. Record the v1.1.1 owner-only correction and disclose any new membership regressions with candidate-specific evidence.

## 2. Metadata and release notes

- [ ] Align frontend package and lockfile root versions and dependency declarations; review the Composer and browser test lockfiles.
- [ ] Record SHA-256 hashes and relevant locked dependency versions from the exact candidate (not working-tree copies).
- [ ] Align version references in README where present and update the changelog for the agreed version.
- [ ] Prepare notes describing changed behavior rather than only commit titles.
- [ ] State fresh validation and distinguish it from historical results.
- [ ] Document migration/configuration/dependency and rebuild/restart effects.
- [ ] Record known issues, skipped checks, and operational limits.
- [ ] Check comparison and source links.

Use the [notes template](release-notes-template.md). Say no migrations or dependency changes only after inspecting actual scope. Metadata should not introduce unrelated dependency churn.

## 3. Source review and final candidate

- [ ] Review the complete scoped diff, including documentation and metadata.
- [ ] Confirm no secrets, unrelated changes, or unapproved data are included.
- [ ] Integrate through the agreed review workflow.
- [ ] Record the exact final candidate SHA.
- [ ] Check pending working changes without discarding unrelated work.

If source or metadata changes after verification, assess the new commit and rerun affected checks. Do not tag an unverified follow-up because an earlier commit passed.

## 4. Automated verification

- [ ] Run relevant backend tests in an isolated test configuration.
- [ ] Run frontend lint and session regression tests.
- [ ] Run frontend build, including TypeScript checks.
- [ ] Confirm applicable main push CI workflows, jobs, and critical check steps completed successfully on the exact integrated candidate; do not substitute a PR run or earlier successful commit.
- [ ] Record command, environment, result, and evidence.
- [ ] Classify each result independently as PASSED, FAILED, SKIPPED, or BLOCKED and explain every non-pass; do not copy previous counts.

Current [application CI](../../../../.github/workflows/ci.yml) runs backend tests, frontend session tests, lint, and build. [Backend tests](../../../../backend/phpunit.xml) use in-memory SQLite; the separate [isolated MySQL workflow](../../../../.github/workflows/mysql-isolated-verification.yml) covers bounded contention and database recovery. Use the [isolated browser acceptance workflow](../../../../.github/workflows/browser-acceptance.yml) for its [demonstrated protected journeys](../../06-Testing/Reference/browser-acceptance.md) and the [documentation workflow](../../../../.github/workflows/docs.yml) for link, diagram-source, and release-reference checks. These are non-deploying checks; target-specific verification remains separate.

## 5. Affected runtime and risk checks

Apply checks proportionate to the release. Mark genuinely unaffected items SKIPPED/not applicable with a reason.

- [ ] Authentication and session configuration, including failure/expiry paths.
- [ ] Backend direct and nested-resource authorization.
- [ ] Task persistence, assignment, movement, ordering, and WIP behavior.
- [ ] Failed optimistic updates, rollback, and state after refresh.
- [ ] Relevant MySQL concurrency/stale-state scenarios in isolation.
- [ ] Keyboard focus/dialog/movement and narrow layouts.
- [ ] Theme readability and preference persistence.
- [ ] Collaboration, notifications, and analytics refresh when affected.

Build success is not browser usability. Generic passing tests cannot close a risk whose boundary was not exercised. Follow the [quality plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md).

## 6. Documentation checks

- [ ] Verify relative links and moved-file references.
- [ ] Compare inline PlantUML with standalone source.
- [ ] Render affected previews and inspect readability.
- [ ] Separate proposed work, historical validation, and fresh evidence.
- [ ] Confirm current release records and unreleased snapshot descriptions are accurate.

Use [documentation traceability](../../01-Project-Planning/Reference/Project-Management/documentation-traceability.md).

## 7. Publication readiness gate

- [ ] Review demonstrated criteria and remaining risks.
- [ ] Record an explicit decision for unmet criteria rather than marking them passed.
- [ ] Confirm authorization for tag/release publication.
- [ ] Confirm the intended version is unused locally and remotely; verify the preceding published tag resolves to the recorded ancestor commit and its actual GitHub Release.
- [ ] Confirm the exact candidate identity and final notes.

Record the final decision explicitly, including the owner's acceptance or refusal and any residual risk. Readiness is BLOCKED when required policy or evidence is missing. A documentation update alone does not resolve an authorization defect.

## 8. Tag and publish

- [ ] Create an annotated tag on the verified commit.
- [ ] Push the exact new tag.
- [ ] Publish the intended title and complete release notes.
- [ ] Preserve existing published tags; do not silently move or reuse them.
- [ ] Record the actual publication result.

A tag push and release-note publication are distinct operations. Follow the [release pipeline](../../01-Project-Planning/Reference/Project-Management/release-pipeline.md).

## 9. Final remote verification

- [ ] Resolve the remote tag to the intended commit.
- [ ] Verify published release tag, title, notes, and draft/prerelease status.
- [ ] Confirm source comparison and CI evidence links.
- [ ] Verify local/remote main synchronization when included in the task.
- [ ] Confirm unrelated local work was preserved.
- [ ] Link the published release and record residual limitations.

Main may advance after publication; the release tag still anchors its source.

## 10. Failure handling

- [ ] Inspect remote state after a failed publication command before retrying.
- [ ] Preserve committed work when push fails.
- [ ] If the tag exists but release creation failed, retry notes publication without retagging.
- [ ] Keep failure evidence and known gaps visible.
- [ ] Use a new verified version for released code fixes; make notes corrections explicit.

An error message alone may not establish final remote state. Do not reset or recreate the repository merely because publication failed.

## Deployment and recovery boundary

The isolated database rehearsal proves recovery of its disposable test fixture, not a deployed installation, production data volume, file storage, keys, retention, off-site encryption, or RPO/RTO. Deployment is separate from source publication and requires environment-specific authorization and checks. Before deployment claims, assess configured URLs/cookies, compatible assets/data, smoke checks, backup protection, and recovery evidence.

Read [upgrade and rollback guidance](upgrade-and-rollback.md). Code rollback does not restore records or automatically undo migrations. Older versions may reintroduce security defects.

## Closure and maintenance

Link the actual release record in the [index](README.md), preserve historical evidence, and update the checklist when tooling or release practices change. No automatic release, deployment, or completed-check ledger is claimed by this template.

## PlantUML diagram

![KanbanFlow release checklist gates](diagrams/release-checklist.png)

[Editable source](diagrams/release-checklist.puml)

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

title KanbanFlow Release Checklist Gates
start
:Confirm scope, compatibility, and version; <<#1D4060>>
:Align metadata and prepare notes; <<#1D4060>>
:Verify final candidate and exact CI commit; <<#174A43>>
if (Required criteria demonstrated?) then (yes)
 :Review known risks and publication authorization; <<#51402C>>
 :Create and push new annotated tag; <<#1D4060>>
 :Publish notes; <<#1D4060>>
 :Verify remote tag, release state, and evidence; <<#174A43>>
else (no)
 :Record failure, blocker, or missing evidence; <<#51402C>>
 :Keep release pending; <<#51402C>>
endif
stop
@enduml
```
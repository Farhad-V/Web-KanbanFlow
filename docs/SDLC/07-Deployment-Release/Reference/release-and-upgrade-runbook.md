# KanbanFlow Release and Upgrade Runbook

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Runbook status

This is a preparation and execution framework. Fill in the actual target, operators, commands/service controls, timings, and evidence before use. No production operation, deployment authorization, or recovery success is inferred from this document.

## Prepare the operation

1. Record current running SHA/tag/assets and intended candidate; review exact release notes/diff.
2. Identify authorized target and change scope, maintenance/traffic approach, and failure decision criteria.
3. Review runtime/lockfiles, request contracts, migration/data compatibility, and configuration.
4. Verify recoverable data/configuration and a compatible known-good source/assets combination.
5. Rehearse the candidate and affected smoke checks in an isolated representative environment.

Use [release checklist](../Release-History/release-checklist.md), [versioning strategy](../../01-Project-Planning/Reference/Project-Management/versioning-strategy.md), and [dependency baseline](../../05-Implementation/Reference/dependency-baseline.md). A documentation push alone neither creates a release tag nor updates the runtime.

## Apply the assessed candidate

Publish source/assets through the target's controlled procedure, install intended locked dependencies as needed, apply only reviewed configuration/migrations, and manage relevant services/caches. Preserve application key and local secrets. Do not use destructive reset commands or assume every migration has a safe reverse operation.

Record results at each step. If a material step fails, contain the operation and assess the current state before retrying. Match frontend assets and API source; a successful build in a different checkout is insufficient identity evidence.

## Verify and decide

Observe services, actual database-backed requests, sign-in/sign-out/session behavior, denied/private paths, existing records, relevant task ordering/WIP, and affected UI/collaboration behavior. Capture logs without secrets. Use the [manual checklist](../../06-Testing/Reference/manual-acceptance-checklist.md) for scoped journeys.

If checks meet the operation criteria, record acceptance and residual issues. Otherwise choose a scoped forward correction or compatible rollback using current source/schema/data/security evidence. Older permission behavior can reintroduce known defects; older is not automatically safer.

## Recovery and closeout

Use [upgrade and rollback](../Release-History/upgrade-and-rollback.md) and [backup runbook](backup-and-recovery-runbook.md). Source rollback does not restore data, and database restore can discard writes since the recovery point. Reverify the recovered runtime before accepting it.

Record candidate/target identity, actual steps/results, backup references, recovery decisions, and follow-up in a [verification record](../Release-History/verification-template.md). Keep publication, runtime deployment, and recovery evidence distinct.

## Operation identity and event boundaries

Record whether the requested operation is source publication, release/tag publication, runtime upgrade, or recovery. Each has its own result: a remote commit is not a deployed application, a tag is not post-rollout acceptance, and a code rollback is not a data restore.

| Field | Record before an actual operation |
| --- | --- |
| Scope/target | Actual installation, authorized actions, operators, and affected data/services. |
| Current/target identity | Full SHA/tag, matching frontend artifacts, lockfiles/runtime, and schema/configuration. |
| Release content | Exact included changes, known issues, verification, compatibility, and upgrade/recovery implications. |
| Procedure | Actual service/traffic/cache/migration controls and target-specific commands. |
| Recovery | Usable recovery point, protected key/configuration, compatible prior runtime, and restore evidence. |
| Acceptance | Planned smoke criteria, isolated fixtures, evidence capture, and failure decisions. |

Keep secrets and dumps outside shared records. Do not invent an approver, maintenance window, host, published version, or successful rehearsal.

## Readiness gates

| Gate | Required assessment | If unresolved |
| --- | --- | --- |
| Candidate | Exact diff/release scope and candidate-specific verification. | Keep readiness pending; historical results do not transfer automatically. |
| Runtime/dependencies | Actual PHP/extensions/Node and locked installation/build compatibility. | Diagnose mismatch; do not bypass platform requirements. |
| Data/schema | Existing-record compatibility, reviewed migrations, and old/new runtime assumptions. | Resolve before applying data-affecting changes. |
| Configuration/assets | Hosts/origins/session settings, key preservation, build-time API URL, and matching artifacts. | Correct assessed configuration and reverify relevant journeys. |
| Recovery | Protected consistent backup/configuration and viable rollback/restore evidence. | Record missing evidence before risking the affected state. |
| Authorization/control | Actual target/scope, traffic/services, and operator actions. | Do not infer runtime authorization from documentation/source publication. |

Use [environment guide](environment-and-configuration.md), [deployment architecture](deployment-architecture.md), and [testing layers](../../06-Testing/Reference/verification-layers.md). CI configures tests/lint/build but does not deploy; an actual candidate run must be inspected before claiming CI success.

## Publication and versioning

When release publication is requested, select the version using the accepted change and [versioning strategy](../../01-Project-Planning/Reference/Project-Management/versioning-strategy.md), prepare accurate release notes, and verify the intended tag/source identity. Do not create a patch tag for every documentation expansion or rewrite historical release claims to describe later main commits.

Follow [change delivery](../../05-Implementation/Reference/change-delivery.md) for review, staged scope, commit, push, and fetched remote identity checks. Record publication separately from a later runtime operation; package metadata alone does not identify what a target runs.

## Upgrade checkpoint sequence

1. Reconfirm actual target, current/desired identities, authorized scope, readiness evidence, and recovery access.
2. Apply agreed traffic/service controls and preserve relevant starting-state diagnostics.
3. Prepare the intended source, locked dependencies, frontend build, and assessed configuration.
4. Apply only reviewed migrations/changes with compatibility and failure handling understood.
5. Refresh affected cache/service state through actual target controls; reconcile relevant background work.
6. Observe runtime identity and scoped smoke criteria with actual responses and persisted state.
7. Record acceptance or contain failure and choose the assessed corrective/recovery path.

No provider-specific rollout, zero-downtime topology, automatic migration reversal, or worker restart is assumed. Do not regenerate the established application key or run destructive reset/setup scripts as an upgrade shortcut.

## Smoke and acceptance record

Use the identified DEP scenarios in [deployment guide](deployment.md) and relevant [manual cases](../../06-Testing/Reference/manual-acceptance-checklist.md). Inspect real browser sessions, allowed/denied/private paths, existing data, accepted/rejected mutations, task ordering/WIP, changed UI, and relevant collaboration/services.

Record criterion-specific Pass, Fail, Blocked, Not run, or justified Not applicable. A healthy endpoint does not prove database readiness, and SQLite tests do not prove deployed MySQL contention. Verify the target includes the DEC-003 owner-only correction and keep open defects visible; source publication alone does not establish deployed behavior.

## Failure decision table

| Observation | Required handling |
| --- | --- |
| Apply step fails | Contain, preserve diagnostics, identify resulting source/schema/service state, and assess before retry. |
| Smoke exposes data/authority defect | Retain impact/state evidence and select scoped correction or compatible recovery. |
| Assets/API/configuration mismatch | Identify actual running units and correct the assessed combination; do not report build success as runtime acceptance. |
| Older code incompatible with current schema/data | Do not blindly roll back source; assess a safe forward correction or explicit restore procedure. |
| Restore would discard newer writes | Record loss/reconciliation implications and required operational decision before overwrite. |
| Required evidence unavailable | Keep operation/readiness pending and state the blocker. |

Use [backup and recovery](backup-and-recovery-runbook.md) and [upgrade/rollback guidance](../Release-History/upgrade-and-rollback.md). Preserve the original failed operation and distinguish corrected/recovered candidate observations. Reverify resulting runtime before accepting it.

## Copyable closeout record

````markdown
# Release / upgrade outcome — <actual candidate and target>

- Operation type, authorized scope, operator, timestamps/timezone: <actual>
- Starting and intended source/assets/schema/configuration: <identities without secrets>
- Published commit/tag/release references: <actual or not performed>
- Runtime steps, service controls, and outcomes: <actual or not performed>
- Backup/recovery point and compatibility evidence: <protected references>
- Smoke results and evidence by criterion: <actual states>
- Failures, corrective/recovery identity, and rechecks: <actual or none observed>
- Residual issues/loss and acceptance decision: <actual or pending>
- Follow-up and recorded responsibility: <known actions/owners only>
````

Link [release verification](../Release-History/verification-template.md) for detailed checks and [maintenance](../../08-Maintenance-Evolution/README.md) for follow-up. This runbook performs no tag creation, release publication, deployment, migration, rollback, or restoration by its existence.

## PlantUML diagram

[View KanbanFlow release and upgrade runbook](../diagrams/release-and-upgrade-runbook.png) · [Inline figure in numbered deliverable](../02-%28RP%29-Release-Planning.md)

[Editable PlantUML source](../diagrams/release-and-upgrade-runbook.puml)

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

title KanbanFlow Release and Upgrade Readiness Gates
start
:Identify operation, actual target, candidate, and authorized scope; <<#1D4060>>
:Assess verification, runtime, schema, configuration, and recovery; <<#1D4060>>
if (Required gates satisfied?) then (yes)
 :Record any separately requested source/tag publication; <<#174A43>>
 :Apply assessed runtime/service changes when authorized; <<#1D4060>>
 :Observe running identity and scoped smoke criteria; <<#1D4060>>
 if (Material failure or acceptance gap?) then (yes)
  :Contain and preserve resulting state/diagnostics; <<#1D4060>>
  :Assess forward correction or compatible rollback/restore; <<#51402C>>
  :Reverify corrected runtime and disclose residual impact; <<#1D4060>>
 else (no)
  :Record observed acceptance and remaining limits; <<#174A43>>
 endif
else (no)
 :Keep operation pending with explicit missing evidence; <<#51402C>>
endif
:Record distinct publication/runtime/recovery outcomes; <<#174A43>>
:Link closeout and maintenance follow-up; <<#1D4060>>
stop
@enduml
```

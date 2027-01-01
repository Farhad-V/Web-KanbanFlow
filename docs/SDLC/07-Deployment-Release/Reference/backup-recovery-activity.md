# KanbanFlow Backup Recovery Activity

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and inputs

This activity supports backup verification and recovery decisions. Inputs include an actual incident/rehearsal scope, authorized target, selected recovery point, protected backup/configuration, compatible runtime, and agreed recovery objectives. It asserts no completed restore.

## Workflow checkpoints

1. Identify affected data/services and contain further harmful changes where required.
2. Verify backup identity, integrity, access, and the acceptable recovery point.
3. Assess source/schema/key compatibility and data loss before the authorized restore.
4. Restore into an isolated target for rehearsal, or the explicitly authorized incident target.
5. Verify records/files, relationships, permissions, sessions, and relevant application journeys.
6. Record measured outcomes, residual loss/issues, and acceptance or further recovery action.

## Failure and acceptance

If the backup is unusable or the restored application fails checks, preserve evidence and reassess the procedure/recovery point. Do not claim success from a completed import alone. Avoid accidental notification/job side effects during rehearsal, and reconcile relevant queued work before resuming normal operation.

Acceptance requires the agreed recovery criteria and actual verification evidence, including known data loss. Retain non-secret backup identifiers, timestamps, selected runtime, observations, and follow-up. Use [backup and recovery runbook](backup-and-recovery-runbook.md) and [verification record](../Release-History/verification-template.md).

## Choose the activity mode

| Mode | Target and purpose | Required controls |
| --- | --- | --- |
| Backup verification/rehearsal | Isolated destination used to demonstrate recoverability. | Prevent unintended outbound messages/jobs, protect copied data, and keep the live installation intact. |
| Incident recovery | Explicitly authorized affected target and selected recovery point. | Contain harmful writes, assess lost writes/overwrite scope, preserve appropriate diagnostics, and control reopening. |

Neither mode is implied by editing this document. Identify actual operators, target, authorization, agreed recovery objectives, and procedures through the [backup runbook](backup-and-recovery-runbook.md).

## Decision gates

| Gate | Required evidence | If missing or failed |
| --- | --- | --- |
| Scope | Affected dataset/services, target identity, intended activity mode, and authorized operation. | Stop before changing data; resolve target/scope uncertainty. |
| Recovery point | Actual backup identity/time, required artifacts, access and integrity observations. | Retain diagnostics and assess another usable recovery point or procedure. |
| Compatibility | Database/schema, source/assets/runtime, configuration/key, required files, and side-effect controls. | Resolve compatibility before restore; do not improvise key regeneration or schema reversal. |
| Data-loss decision | Expected lost writes and agreed recovery objectives for the selected point. | Record uncertainty and obtain the required operational decision before overwrite. |
| Restore execution | Material step results through the target-specific tested procedure. | Contain failed state and reassess before repeating operations. |
| Acceptance | Actual data/application checks, residual issues, and measured recovery outcomes where assessed. | Keep recovery unaccepted and choose further corrective action. |

Backup existence or a successful import is insufficient evidence at the acceptance gate. Checksums address artifact integrity, not every semantic or application relationship.

## Step evidence

1. Record incident/rehearsal context, current runtime/data state, timestamps/timezone, and protected evidence references.
2. Identify the selected recovery artifacts and coordinated point across database, files, and key/configuration as applicable.
3. Confirm target isolation or authorized overwrite, compatibility, containment, and relevant service controls.
4. Execute only the assessed restore procedure and capture each material result without secrets.
5. Inspect recovered records/relationships, actual stored files, real sessions, allowed/denied paths, and relevant persisted mutations.
6. Reconcile relevant queued or external side effects before resuming services; do not replay work blindly.
7. Record actual elapsed recovery/data gap, acceptance or failure, remaining loss/issues, and follow-up.

For engine-specific or browser checks use [verification layers](../../06-Testing/Reference/verification-layers.md). A healthy endpoint does not establish database readiness; soft deletion does not establish recovery capability.

## Recheck and failure paths

If an artifact is unreadable, required key/configuration is absent, or runtime compatibility is unresolved, stop the restore path and retain the reason. If execution fails, inspect the resulting state before retrying or selecting another point. Preserve relevant diagnostics and avoid destructive resets that obscure the incident.

If application validation fails after import, record expected/actual response and persisted state; assess whether the cause is data, source/assets, configuration, services, or a known product defect. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. A forward correction or compatible recovery needs its own identified candidate and recheck.

Code rollback, database restoration, and migration reversal are distinct choices with different consequences. See [upgrade and rollback](../Release-History/upgrade-and-rollback.md); older source can reintroduce security defects, and restore can discard newer writes.

## Acceptance and closeout record

| Field | Actual observation to capture |
| --- | --- |
| Operation identity | Mode, target, operator, authorization, and source/assets/runtime. |
| Backup point | Non-secret artifact identifiers, timestamps, integrity/access results, and restored scope. |
| Execution | Steps/results, controlled services and side effects, failures and rechecks. |
| Validation | Criterion-specific Pass/Fail/Blocked/Not run, data relationships, sessions/authority, and application journeys. |
| Recovery outcomes | Measured elapsed recovery/data gap or explicitly not measured; comparison to previously agreed objectives. |
| Decision | Actual acceptance or pending/failed state, residual loss, next action, and recorded owner when known. |

Use [release verification records](../Release-History/verification-template.md) and [incident triage](../../08-Maintenance-Evolution/Reference/incident-triage.md) for linked evidence. Do not invent approval, successful restore, zero loss, or a recovery-time achievement. Retain failed attempts separately from corrected results.

## Maintenance boundary

Review this activity when database/schema versions, storage use, key handling, service layout, or actual recovery procedures change. Update the editable diagram and preview together. This guide creates no backup scheduler, monitoring service, or runtime recovery action; it defines a process requiring environment-specific evidence.

## PlantUML diagram

[View KanbanFlow backup recovery activity](../diagrams/backup-recovery-activity.png) · [Inline figure in numbered deliverable](../03-%28PR%29-Production-Release.md)

[Editable PlantUML source](../diagrams/backup-recovery-activity.puml)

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

title KanbanFlow Recovery Activity with Decision Gates
start
:Identify rehearsal or incident scope, target, and authorization; <<#40345C>>
:Select coordinated recovery point and required artifacts; <<#1D4060>>
if (Identity, integrity, and access verified?) then (yes)
 :Assess runtime/schema/key compatibility and lost writes; <<#174A43>>
 if (Restore scope and prerequisites confirmed?) then (yes)
  :Apply assessed restore with service/side-effect controls; <<#51402C>>
  :Validate data, files, sessions, authority, and journeys; <<#40345C>>
  if (Acceptance criteria demonstrated?) then (yes)
   :Record actual outcomes, residual loss, and acceptance; <<#174A43>>
  else (no)
   :Preserve failed observations and assess further correction; <<#1D4060>>
  endif
 else (no)
  :Stop and resolve compatibility or scope uncertainty; <<#1D4060>>
 endif
else (no)
 :Retain failure and reassess recovery point or procedure; <<#51402C>>
endif
:Link evidence and maintenance follow-up; <<#1D4060>>
stop
@enduml
```

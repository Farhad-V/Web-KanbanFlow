# KanbanFlow Upgrade Activity

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose

The activity below describes an upgrade decision process. It is not a record of an upgrade performed. Use the [release and upgrade runbook](release-and-upgrade-runbook.md) to supply target-specific controls and commands.

## Decision checkpoints

| Checkpoint | Required observation or decision |
| --- | --- |
| Candidate | Exact current/target identities and assessed diff/release effects. |
| Compatibility | Source/assets/runtime/schema and configuration agree; migration consequences understood. |
| Recovery | Appropriate backups, restore evidence, and known-good compatible combination identified. |
| Authorization | Actual target and operational scope authorized. Documentation/source publication does not supply this. |
| Application | Results of assessed changes and service/cache actions captured. |
| Smoke | Actual authentication, authority, existing data, and changed journeys verified. |
| Outcome | Accept with stated limits, correct forward, or use a compatible recovery path. |

## Failure behavior

Pause the rollout on a material failure, preserve useful diagnostics and current state, and assess side effects before repeating mutations. Do not automatically reverse migrations or discard data to restore a green health response. Recovered or corrected candidates require new scoped verification.

## Evidence

Record timestamps, operator, target, source/assets identity, non-secret environment assumptions, step outcomes, and unresolved issues. Link [release verification](../Release-History/verification-template.md) and [upgrade/rollback guidance](../Release-History/upgrade-and-rollback.md); the diagram alone does not prove readiness.

## Activity inputs and boundaries

Identify the current running source/assets, intended candidate, actual target, authorized scope, assessed release effects, and candidate-specific verification. Record effective runtime/schema/configuration, relevant service/traffic controls, protected recovery point, and agreed smoke criteria. Do not infer runtime identity from package version metadata or source synchronization.

Source publication, tag/release publication, runtime upgrade, and recovery are separate events. This activity describes runtime decision checkpoints; optional publication steps need their own actual identities and outcomes. No production host, operator, maintenance window, approval, or performed upgrade is invented here.

## Gate behavior

| Gate | Pass basis | Unresolved/failure path |
| --- | --- | --- |
| Scope and identity | Actual target, current/desired SHA/assets, operator and authorized changes. | Resolve ambiguity before modifying runtime or data. |
| Candidate evidence | Required acceptance results and disclosed known issues for the intended candidate. | Keep readiness pending and obtain missing verification. |
| Compatibility | Runtime/lockfiles, source/assets/API, existing records, migrations and configuration assessed together. | Diagnose mismatch or change the plan; do not bypass requirements. |
| Recovery readiness | Protected usable backup/key/configuration, compatible recovery combination, and appropriate restore evidence. | Resolve recovery gap before the affected operation. |
| Apply steps | Actual assessed source/configuration/migration/service results. | Contain and inspect the resulting state before retry. |
| Smoke acceptance | Actual sessions, authority, existing data, changed journeys, and relevant services verified. | Preserve failure and choose scoped correction or compatible recovery. |

The gates are evidence checkpoints rather than automatically assigned approvals. Use [environment guidance](environment-and-configuration.md) and [backup runbook](backup-and-recovery-runbook.md) for the actual target details.

## Execution stages

1. Reconfirm readiness and recovery access immediately before applying the operation.
2. Establish agreed traffic/service controls and preserve relevant starting-state diagnostics.
3. Prepare the assessed source, locked dependencies, and matching frontend artifacts.
4. Apply only reviewed configuration/migrations and target-specific cache/service actions.
5. Observe running identity, database-backed behavior, real browser sessions, denied/private paths, and affected persistence/UI.
6. Record acceptance or follow the contained failure path; reverify any corrected/recovered runtime.
7. Close out the actual outcome, residual issues/loss, and maintenance follow-up.

No universal migration reversal, zero-downtime topology, worker restart command, or deployment provider is assumed. Avoid destructive resets and routine regeneration of the established application key.

## Verification and observed state

Use DEP scenario IDs in [deployment guide](deployment.md) and affected [manual acceptance cases](../../06-Testing/Reference/manual-acceptance-checklist.md). Check the response, visible behavior, and authoritative persisted state; a successful build or health response does not establish complete readiness.

Record database/browser/runtime context and criterion-specific Pass, Fail, Blocked, Not run, or justified Not applicable. SQLite regression results do not prove MySQL contention. CI configuration is not an observed passing run and does not deploy the application. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Correction and recovery choices

| Option | Assessment required |
| --- | --- |
| Scoped forward correction | Actual cause, affected contracts/data, corrected candidate, and meaningful recheck. |
| Source/assets rollback | Compatible dependencies/configuration/current schema and security consequences. |
| Data restoration | Selected recovery point, overwrite authorization, lost writes, compatible source/schema/key/files, and restore verification. |
| Further investigation | Preserved diagnostics/state and explicit unresolved evidence before more mutations. |

Older source can reintroduce known defects. Code rollback does not restore deleted data or reverse migrations automatically, and restoring data can discard newer writes. Follow [upgrade and rollback](../Release-History/upgrade-and-rollback.md) and [recovery activity](backup-recovery-activity.md).

Keep original failure and corrected/recovered observations separate. Do not repeatedly reapply a failed operation without inspecting current state or report recovery success from a completed command alone.

## Closeout evidence

| Field | Record |
| --- | --- |
| Identity/scope | Actual target, starting/intended/resulting source/assets, operator, authorization and timestamps/timezone. |
| Readiness | Compatibility, candidate checks, recovery evidence, and remaining pre-operation gaps. |
| Execution | Material step results, traffic/services/configuration/migrations, and any failed apply state. |
| Acceptance | Actual smoke observations, persisted effects, limitations, and acceptance or pending decision. |
| Recovery | Selected option, resulting identity, actual restore/rollback/recheck outcome, and residual loss. |
| Follow-up | Linked defects, next action, and recorded responsibility when known. |

Link [release verification](../Release-History/verification-template.md) and [maintenance](../../08-Maintenance-Evolution/README.md). Keep secrets and private data outside shared evidence. This document performs no upgrade, release/tag creation, migration, service change, or restoration.

## PlantUML diagram

[View KanbanFlow upgrade activity](../diagrams/upgrade-activity.png) · [Inline figure in numbered deliverable](../03-%28PR%29-Production-Release.md)

[Editable PlantUML source](../diagrams/upgrade-activity.puml)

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

title KanbanFlow Upgrade Activity and Recovery Decisions
start
:Identify current/desired identities, target, and authorized scope; <<#1D4060>>
:Assess candidate evidence, compatibility, and recovery gates; <<#1D4060>>
if (Readiness gates satisfied?) then (yes)
 :Apply agreed controls and assessed runtime changes; <<#1D4060>>
 :Observe resulting identity, sessions, authority, and data; <<#40345C>>
 if (Apply and smoke criteria met?) then (yes)
  :Record acceptance and residual limitations; <<#174A43>>
 else (no)
  :Contain failure and preserve current state/diagnostics; <<#51402C>>
  :Choose assessed forward correction, rollback, or restore; <<#51402C>>
  :Reverify resulting runtime and record impact/loss; <<#174A43>>
 endif
else (no)
 :Keep operation pending and resolve missing evidence; <<#51402C>>
endif
:Record actual outcome and maintenance handoff; <<#174A43>>
stop
@enduml
```

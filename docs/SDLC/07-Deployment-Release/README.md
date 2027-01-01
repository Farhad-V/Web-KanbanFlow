# KanbanFlow Deployment

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Numbered phase deliverables

- [01 (PP) Production Preparation](01-(PP)-Production-Preparation.md)
- [02 (RP) Release Planning](02-(RP)-Release-Planning.md)
- [03 (PR) Production Release](03-(PR)-Production-Release.md)
- [04 (GLH) Go Live and Handover](04-(GLH)-Go-Live-and-Handover.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [Release readiness assessment](Reference/Evidence-Summaries/01-Release/RELEASE-READINESS.md)
- [Deployment and recovery runbook](Reference/Evidence-Summaries/02-Operations/DEPLOYMENT-RUNBOOK.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Purpose and status

This phase prepares a named application candidate for an identified runtime environment and records the outcome of an authorized rollout. These documents are operational guidance, not evidence that production hosting, backups, restoration, or deployment have occurred. GitHub source publication and CI checks are separate from deployment.

## Document catalog

| Document | Purpose |
| --- | --- |
| [Deployment](Reference/deployment.md) | Entry conditions, rollout controls, and completion evidence. |
| [Deployment architecture](Reference/deployment-architecture.md) | Runtime components and operational boundaries. |
| [Environment and configuration](Reference/environment-and-configuration.md) | Hosts, credentials, services, and environment review. |
| [Release and upgrade runbook](Reference/release-and-upgrade-runbook.md) | Candidate preparation, rollout, verification, and recovery decisions. |
| [Upgrade activity](Reference/upgrade-activity.md) | Upgrade decision flow and evidence checkpoints. |
| [Backup and recovery runbook](Reference/backup-and-recovery-runbook.md) | Recovery objectives, backup scope, restore verification, and access control. |
| [Backup recovery activity](Reference/backup-recovery-activity.md) | Recovery workflow and failure handling. |

Each document includes an editable PlantUML source and rendered preview. Use the runbooks with actual target-specific procedures and evidence before an operation.

## How to use this section

Start with [deployment architecture](Reference/deployment-architecture.md) to identify the actual components and environment decisions. Assess [configuration](Reference/environment-and-configuration.md), candidate compatibility, and data recovery through the [backup runbook](Reference/backup-and-recovery-runbook.md). Use [deployment guidance](Reference/deployment.md) and the [release/upgrade runbook](Reference/release-and-upgrade-runbook.md) for preparation and execution. The activity documents summarize decision checkpoints; they are not evidence of performed operations.

The repository does not establish a production provider, domain, service manager, redundant topology, backup schedule, or on-call roster. Fill in those operational details for the authorized target rather than assuming the local XAMPP setup supplies them.

## Distinct delivery events

| Event | Evidence required |
| --- | --- |
| Source publication | Actual pushed commit and fetched remote identity. |
| Release/tag publication | Actual tag/release identity, included changes, and release assessment. |
| Runtime deployment | Target source/assets/configuration identity and observed rollout results. |
| Post-deployment acceptance | Actual smoke/affected journey and persisted-state checks. |
| Recovery | Selected recovery point, compatible runtime/data, actual restore/rollback observations, and residual loss/issues. |

CI runs backend tests and frontend lint/build; it does not automatically deploy or restore this application. Package version metadata, a tag, or a successful health response alone does not establish running target identity or complete readiness.

## Entry checklist

- Record current and intended full SHA/tag, matching assets, actual target, and authorized operation scope.
- Review acceptance evidence, exact diff/release notes, known issues, and unverified boundaries.
- Assess PHP/Node/extensions, locked dependencies, database version, storage, and relevant services.
- Review URL/origin/session configuration and protect existing secrets/application key.
- Identify migrations, existing-record compatibility, traffic/maintenance controls, and failure criteria.
- Verify appropriate backup availability and restore evidence, including configuration/key recovery.
- Define actual service/cache actions, smoke cases, and compatible recovery options for the target.

Do not use destructive database resets or routine key regeneration as upgrade shortcuts. Migrations, dependency/setup scripts, and restore actions require assessment against the actual existing installation.

## Responsibilities and evidence

| Responsibility | Required contribution |
| --- | --- |
| Target/operation ownership | Identify environment, scope, access, traffic decisions, and authorized actions. |
| Engineering compatibility | Explain source/assets/runtime/schema changes and viable recovery combinations. |
| Verification | Record actual candidate/environment results and required post-rollout observations. |
| Recovery | Identify protected data/configuration, recovery point, restore procedure, and observed rehearsal limits. |
| Closeout/maintenance | Record outcome, residual impact, known issues, and follow-up. |

These are responsibilities, not assigned people or invented approvals. Capture actual operators/reviewers only when known. Exclude passwords, tokens, cookies, dumps, and private data from shared operational records.

## Execution and stop conditions

Apply the assessed candidate using the target's established procedure, keeping backend source/dependencies and frontend build coherent. Record each material step and manage relevant services/configuration caches as required. Provider-specific commands and service controls must be selected for the actual environment.

Stop and assess state when a material step fails, a required backup cannot be verified, compatibility is uncertain, or smoke checks expose confidentiality/integrity problems. Preserve diagnostics and avoid repeated destructive mutations. Choose a scoped forward correction or compatible recovery from evidence; older source can reintroduce security defects.

## Post-rollout acceptance

| Area | Observe |
| --- | --- |
| Identity/reachability | Intended source/assets/services and database-backed application behavior. |
| SPA session | Real login/logout, protected requests, cookies/CSRF/origins, and relevant existing sessions. |
| Authority/privacy | Allowed and denied resource paths, current membership, private content, and affected downstream views. |
| Data/workflow | Existing records, accepted/rejected mutations, refreshed persistence, ordering/WIP where affected. |
| Client/collaboration | Changed UI journeys, themes/focus, comments, notifications, activity, and relevant analytics. |
| Operations | Relevant service/log behavior and assessed rollback/recovery outcomes when performed. |

Use [manual acceptance](../06-Testing/Reference/manual-acceptance-checklist.md) and [verification layers](../06-Testing/Reference/verification-layers.md) to select checks. SQLite tests do not establish MySQL contention, and builds do not establish browser behavior. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Recovery and phase exit

Code rollback, migration reversal, and database restore are different actions. Assess source/assets/schema/key/security compatibility and possible lost writes before intervention. A backup file's existence is not proof of restorability, and rollback of source does not recover deleted data. Follow [upgrade and rollback](Release-History/upgrade-and-rollback.md).

Exit records actual target/candidate identity, step outcomes, smoke evidence, residual issues/data loss, and acceptance or further corrective work. Use [release verification records](Release-History/verification-template.md), then hand recurring incidents and follow-up to [maintenance](../08-Maintenance-Evolution/README.md). This index asserts no performed runtime operation, measured recovery objective, or service availability achievement.

## Phase inputs and outputs

Inputs include exact candidate identity, actual verification evidence, target ownership/configuration, compatibility assessment, recoverable data/configuration, and operation authorization. Outputs include observed runtime identity, smoke results, data integrity observations, residual issues, and the selected recovery or acceptance outcome.

Do not advance a failed or unverified operation solely because the source push succeeded. See [testing](../06-Testing/README.md), [release checklist](Release-History/release-checklist.md), [upgrade and rollback](Release-History/upgrade-and-rollback.md), and [maintenance](../08-Maintenance-Evolution/README.md).

## PlantUML diagram

[View KanbanFlow Deployment Phase](diagrams/workflow.png) · [Inline figure in numbered deliverable](04-%28GLH%29-Go-Live-and-Handover.md)

[Editable PlantUML source](diagrams/workflow.puml)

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

title KanbanFlow Deployment Readiness and Operational Handoff
start
:Identify target, current/desired identities, and authorized scope; <<#1D4060>>
:Review verification, compatibility, configuration, and recovery evidence; <<#1D4060>>
if (Required readiness evidence available?) then (yes)
 :Apply assessed source, assets, configuration, and migrations; <<#174A43>>
 :Observe running identity, smoke journeys, and persisted state; <<#174A43>>
 if (Material failure or acceptance gap?) then (yes)
  :Contain failure and preserve diagnostics; <<#51402C>>
  :Assess forward correction or compatible recovery; <<#1D4060>>
  :Reverify resulting runtime and disclose residual impact; <<#1D4060>>
 else (no)
  :Record observed acceptance and limitations; <<#174A43>>
 endif
else (no)
 :Record blocker and obtain required evidence before rollout; <<#174A43>>
endif
:Link operation results and maintenance follow-up; <<#1D4060>>
stop
@enduml
```

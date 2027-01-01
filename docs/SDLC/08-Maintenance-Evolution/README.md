# KanbanFlow Maintenance

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Numbered phase deliverables

- [01 (MR) Monitoring and Reliability](01-(MR)-Monitoring-and-Reliability.md)
- [02 (CP) Corrective and Preventive](02-(CP)-Corrective-and-Preventive.md)
- [03 (SI) Support and Incidents](03-(SI)-Support-and-Incidents.md)
- [04 (AI) Adaptive and Improvements](04-(AI)-Adaptive-and-Improvements.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [Maintenance plan](Reference/Evidence-Summaries/01-Operations/MAINTENANCE-PLAN.md)
- [Known limitations and follow-up](Reference/Evidence-Summaries/02-Risks/KNOWN-LIMITATIONS.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Purpose and status

Maintenance converts observed defects, user feedback, operational signals, and dependency changes into scoped, verified improvements. This catalog defines working procedures; it does not establish an active monitoring service, on-call rota, incident response agreement, or completed production operation.

## Document catalog

| Document | Responsibility |
| --- | --- |
| [Maintenance](Reference/maintenance.md) | Intake, prioritization, verification, and closure. |
| [Dependency and change management](Reference/dependency-and-change-management.md) | Controlled upgrades, compatibility, and delivery evidence. |
| [Incident triage](Reference/incident-triage.md) | Evidence collection, impact assessment, containment, and diagnosis. |
| [Monitoring and incident response](Reference/monitoring-and-incident-response.md) | Signals, response workflow, recovery, and follow-up. |

Every document includes PlantUML source and a rendered diagram. Apply the guidance to an identified candidate or operational target, with actual evidence and responsibilities recorded.

## How to use this section

Use [maintenance guidance](Reference/maintenance.md) for reproducible reports, prioritization, scoped fixes, and closure. Use [dependency and change management](Reference/dependency-and-change-management.md) for package/runtime/schema/configuration changes. Route suspected operational incidents through [triage](Reference/incident-triage.md), and use [monitoring and response](Reference/monitoring-and-incident-response.md) to define actual signals and follow-up.

The guides describe responsibilities and procedures, not an installed monitoring system or assigned support team. No scheduler, alert channel, response-time objective, maintenance window, or approved production action is created by this catalog.

## Intake and classification

| Report type | Initial evidence and path |
| --- | --- |
| Product defect | Actor, trigger, expected/actual behavior, source/assets, fixture, reproduction, and impact; route to a scoped implementation task. |
| Configuration/runtime problem | Actual target/tools/settings and safe diagnostics; distinguish environment mismatch from product behavior. |
| Confidentiality/integrity incident | Affected access/data, ongoing effects, containment needs, and restricted evidence; use incident triage. |
| Availability/degradation | Affected services/journeys, scope/duration, actual resource/service signals, and recent changes. |
| Dependency/advisory change | Exact lockfile/runtime, dated reason/advisory evidence, compatibility, and affected verification. |
| Documentation/request | Source contract or user need, concrete outcome, affected links/diagrams, and verification scope. |

Collect enough context to diagnose without exposing passwords, session cookies, tokens, environment files, dumps, or private user content. Record hypotheses separately from confirmed observations.

## Priorities and known issues

Prioritize observed confidentiality/integrity failures, ongoing harmful mutations, widespread disruption, and blocked core journeys before cosmetic defects. Record uncertainty, workaround limits, acceptance cases, and dependencies. Use [quality and risk plan](../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) rather than inventing numerical severity, response deadlines, or a service agreement.

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. The dated QA correction records backend enforcement and direct/indirect regressions; recheck affected maintenance candidates. Proposed file/PDF/sharing/password-change designs remain separate from implemented capabilities.

## Responsibilities

| Responsibility | Contribution to record |
| --- | --- |
| Intake/scope | Reproducible report, actual environment, expected result, impact, and exclusions. |
| Policy/priority | Material decisions, agreed acceptance criteria, and unresolved dependencies. |
| Diagnosis/implementation | Confirmed cause, scoped correction, contracts/data effects, and regression coverage. |
| Verification/review | Actual candidate/environment observations, failures, limits, and final-diff assessment. |
| Operations/recovery | Identified target, authorized actions, compatible procedure, and observed outcome. |
| Closeout | Evidence-backed status, residual issues, follow-up, and updated documentation. |

These are responsibilities, not an assigned roster. Record actual owners/operators/reviewers only when known; avoid reconstructed approval dates or commitments.

## Maintenance change cycle

1. Capture and classify the report with safe evidence and current identity.
2. Assess impact/urgency, isolate reproduction, and resolve material policy questions.
3. Trace actual client/API/authority/persistence or operational boundaries and identify cause.
4. Implement a focused correction through [implementation guidance](../05-Implementation/Reference/implementation.md).
5. Verify affected criteria and shared consumers through [test strategy](../06-Testing/Reference/test-strategy.md).
6. Review and publish the intended candidate through [change delivery](../05-Implementation/Reference/change-delivery.md).
7. Perform separately assessed runtime actions only for the authorized target and scope.
8. Record outcome, remaining risks, and follow-up; update backlog/status and source-linked guidance.

Preserve unrelated work and original failure evidence. Substantive corrections, conflict resolutions, dependencies, or configuration changes require relevant checks on the resulting candidate. More unchanged passing runs do not fill a missing browser, database, or operational layer.

## Verification and closure gates

| Gate | Evidence required |
| --- | --- |
| Cause/scope | Reproduction or operational observations support the diagnosis and accepted correction. |
| Behavior/integrity | Affected normal, denied, invalid, stale, or failure cases demonstrate expected outcomes and persisted state. |
| Environment | Relevant browser/MySQL/runtime/service checks supplement narrower static/SQLite evidence. |
| Delivery | Actual commit/publication identity; runtime rollout or recovery outcome only when performed. |
| Closure | Acceptance evidence, residual risks, and required follow-up recorded; unresolved items remain visible. |

CI configuration and historical releases are not fresh passing results. Frontend lint/build do not prove browser usability, SQLite does not prove MySQL contention, and a source push does not prove users run a fix. Use [verification records](../06-Testing/Reference/verification-record-template.md).

## Operational handoff and recovery

For runtime/configuration/schema changes follow [deployment guidance](../07-Deployment-Release/README.md), [release/upgrade runbook](../07-Deployment-Release/Reference/release-and-upgrade-runbook.md), and [backup/recovery](../07-Deployment-Release/Reference/backup-and-recovery-runbook.md). Preserve diagnostics and assess current state before repeated actions. Code rollback does not recover data or automatically reverse migrations.

Record actual target/source/assets, authorized operation, step results, smoke evidence, residual impact/loss, and acceptance or further action. A cleared error log or successful health response alone does not close an incident.

## Continuous improvement and evidence limits

Track recurring defects, missed regression cases, unclear guidance, and recovery lessons as explicit backlog actions. Reassess dependency/platform changes, monitoring signals, and runbooks when actual behavior/environment changes. Use agreed schedules when established; this documentation introduces none.

Preserve historical records and link new candidate-specific evidence through [traceability](../01-Project-Planning/Reference/Project-Management/traceability.md). No new application suite, security/accessibility audit, runtime incident response, measured availability, or backup restoration is claimed by this index.

## Inputs and outcomes

Inputs include reproducible reports, actual target/candidate identity, safe diagnostics, known issues, and agreed acceptance criteria. Outcomes include a maintained backlog, scoped fixes with verification, documented operational decisions, updated guidance, and visible residual risks.

Preserve the recorded DEC-003 owner-only outcome and verify affected candidates. Source publication alone does not close an operational incident or prove deployment.

See [quality and risk plan](../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md), [testing](../06-Testing/README.md), [deployment](../07-Deployment-Release/README.md), [releases](../07-Deployment-Release/Release-History/README.md), and [SDLC index](../README.md).

## PlantUML diagram

![KanbanFlow Maintenance Phase](diagrams/workflow.png)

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

title KanbanFlow Maintenance Intake and Evidence-Based Closure
start
:Capture report, actual identity, safe evidence, and impact; <<#1D4060>>
:Classify defect, environment issue, incident, or change request; <<#1D4060>>
:Prioritize risk and resolve material policy dependencies; <<#51402C>>
:Diagnose actual cause and implement scoped correction; <<#1D4060>>
:Verify affected criteria and record candidate/environment limits; <<#174A43>>
if (Closure evidence sufficient?) then (yes)
 :Record delivery and any separately observed runtime outcome; <<#174A43>>
 :Close assessed scope with residual issues and follow-up; <<#1D4060>>
else (no)
 :Keep issue open and identify required next evidence; <<#1D4060>>
endif
:Update backlog, traceability, and source-linked guidance; <<#1D4060>>
stop
@enduml
```

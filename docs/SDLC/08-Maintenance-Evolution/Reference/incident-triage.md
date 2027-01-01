# KanbanFlow Incident Triage

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and prerequisites

Triage determines observed impact, immediate containment needs, and the next evidence-based action. No active incident, on-call owner, response-time commitment, or notification channel is established here. Select those responsibilities for the actual environment.

## Safe initial record

Capture detection time/timezone, reporter/operator when known, target and running source/assets, affected journeys/users, symptoms, recent changes, and available diagnostics. Distinguish confirmed observations from hypotheses. Restrict sensitive evidence and sanitize shared excerpts without destroying required incident context.

## Impact and containment

Assess confidentiality, data integrity, availability, scope, ongoing writes, and recovery risk. For suspected exposure or corrupt mutations prioritize restricting the affected operation through an authorized environment-specific control. Avoid repeated retries, destructive resets, or broad configuration changes that obscure evidence or worsen data loss.

## Diagnosis matrix

| Symptom | Evidence to collect |
| --- | --- |
| Login/protected access failure | Actual API status, browser origin/cookies/CSRF behavior, session configuration, backend reachability. |
| Missing/private resource | Current membership, role/visibility, nested ancestry, actual endpoint authority, soft-delete state. |
| Failed ordering/WIP | Source/destination IDs, stale state/conflict response, persisted ordering, concurrent operations. |
| Missing signals | Relevant accepted mutation, activity/notification records, actual queue configuration and services where applicable. |
| UI inconsistency | Running asset identity, response/cache behavior, browser/version, theme, pending/error recovery. |
| Runtime degradation | Actual server/database/storage/service diagnostics, resource pressure, and recent changes. |

The health endpoint response alone does not establish database readiness. Laravel logs and domain activity have different purposes; activity records are not a complete operational or tamper-proof audit log.

## Decision and verification

Choose a scoped correction, compatible rollback, data recovery, or further investigation using actual cause/state evidence. Record authorization for operational actions. Follow [upgrade guidance](../../07-Deployment-Release/Reference/release-and-upgrade-runbook.md) and [backup/recovery](../../07-Deployment-Release/Reference/backup-and-recovery-runbook.md) where relevant.

Verify affected journeys, data, denied paths, and relevant services after intervention. Record residual issues and follow-up regression cases. Close only when the agreed scope is verified; source publication or a cleared error log is insufficient.

## Intake fields and uncertainty

| Field | Capture without secrets |
| --- | --- |
| Incident identity/time | Actual record reference, detection/observation times and timezone. |
| Target and source | Actual installation, running backend/frontend assets, runtime/database/service context. |
| Symptom and reproduction | Actor/role, resource ancestry, trigger, expected/actual response and visible state. |
| Impact | Confirmed affected journeys/data/users, duration, ongoing writes/exposure, and scope uncertainty. |
| Change context | Actual recent source/configuration/schema/service changes, not inferred deployment history. |
| Evidence | Safe logs/request/state observations and restricted references for sensitive material. |
| Decisions | Authorized containment/intervention scope, actual operators, actions and outcomes. |

Keep confirmed facts, plausible causes, and unknowns separate. A single report does not establish affected-user count, compromise, or data loss. Record missing evidence rather than assigning invented severity scores, deadlines, or approvals.

## Initial triage sequence

1. Confirm the target and observed symptom using safe, non-destructive checks.
2. Assess confidentiality, integrity, availability, ongoing effects, and immediate containment needs.
3. Preserve relevant diagnostics/state and identify the actual operator/authorized scope.
4. Trace the affected browser/API/authority/data/service boundary and compare recent changes.
5. Select a scoped intervention or further investigation based on evidence.
6. Verify resulting behavior/state and document residual impact and follow-up.

Avoid reproducing harmful writes or exposure against real users to prove a hypothesis. Prefer isolated fixtures for additional reproduction. Do not reset databases, regenerate keys, weaken permissions, or repeatedly retry destructive operations without an assessed cause and scope.

## Impact-driven decisions

| Observation | Triage attention |
| --- | --- |
| Unauthorized data exposure | Affected content/routes/actors, current visibility/membership, possible ongoing access, and restricted evidence. |
| Unauthorized or corrupt mutation | Persisted changes/side effects, ongoing writes, containment, and recovery-point implications. |
| Login or service outage | Actual response/origin/session/service/database behavior and affected scope; do not assume credentials are wrong. |
| Intermittent stale/movement issue | Competing operations, source/destination, conflicts, final ordering/WIP, and engine-specific behavior. |
| Client-only inconsistency | Running assets/API, response/cache state, failure recovery, browser context, and persistence after refresh. |
| Known policy issue | Link the relevant decision; DEC-003 records the corrected owner-only rule and regression evidence, not a current open defect. |

Prioritize confirmed confidentiality/integrity risk and ongoing harm. If impact remains uncertain, keep the uncertainty visible while gathering bounded evidence; unrelated successful checks do not disprove the reported problem.

## Evidence collection by boundary

Correlate available timestamps, actor/fixture, request method/path/status, source identity, relevant server diagnostics, and pre/post persisted state. Do not assert correlation IDs or audit guarantees that are not implemented. Domain activity records may describe accepted actions but are not a complete tamper-proof security log.

For SPA access failures inspect actual API responses, cookie/CSRF/origin behavior, effective session configuration, and database reachability. For authorization inspect current membership, nested IDs, private visibility, and invoked controller checks. For side effects inspect actual accepted mutations and configured service behavior; do not assume every notification is queued.

Use [security matrix](../../06-Testing/Reference/security-regression-matrix.md), [manual acceptance](../../06-Testing/Reference/manual-acceptance-checklist.md), and [environment guidance](../../07-Deployment-Release/Reference/environment-and-configuration.md) for controlled observations. Source/build/SQLite evidence cannot substitute for every browser or MySQL question.

## Containment and intervention record

Describe the selected target-specific action, purpose, authorized scope, operator, expected effect, and reversibility/data implications. Record actual outcome rather than assuming restriction or restart succeeded. Preserve useful starting-state evidence where appropriate and assess consequences for sessions, writes, services, and queued work.

Choose among scoped correction, compatible source/assets/configuration rollback, assessed data restore, or further investigation. Older source may reintroduce defects; source rollback does not restore data, and restore can discard newer writes. Use [recovery activity](../../07-Deployment-Release/Reference/backup-recovery-activity.md) and [upgrade/rollback guidance](../../07-Deployment-Release/Release-History/upgrade-and-rollback.md).

External communication needs actual authorized recipients/channels and scope. This guide sends no messages, creates no alerting, and establishes no escalation rota.

## Verification and closure gates

| Gate | Required observation |
| --- | --- |
| Intervention identity | Actual resulting source/assets/configuration/data/service state. |
| Affected behavior | Expected response and user journey, plus authoritative persistence/side effects where relevant. |
| Authority/privacy | Relevant allowed/denied actors, current membership, and affected private/downstream views. |
| Operational state | Actual service/log behavior and recovery outcome within the assessed target. |
| Residual impact | Remaining loss, uncertainty, defects, and required follow-up made explicit. |

Record Pass, Fail, Blocked, Not run, or justified Not applicable for scoped criteria using [verification records](../../06-Testing/Reference/verification-record-template.md). Retain original failure and corrected/recovered rechecks separately. A cleared log, health response, or pushed commit alone does not close an operational incident.

## Copyable incident record

````markdown
# Incident triage — <actual reference>

- Detection/observation times and timezone: <actual>
- Target, running identity, operator and authorized scope: <actual or unknown>
- Confirmed symptoms/impact and reproduction: <safe evidence>
- Hypotheses and unknowns: <explicit>
- Relevant recent changes and diagnostics: <references>
- Containment/intervention decisions and results: <actual or pending>
- Resulting candidate/runtime/data state and verification: <criterion-specific evidence>
- Residual loss/issues, closure state, and follow-up: <actual>
````

Store sensitive evidence through restricted procedures; sanitize shared records without fabricating or hiding required incident facts. Capture assigned owners/approvals only when known. Add meaningful regression cases and runbook improvements through [maintenance](maintenance.md), preserving historical outcomes for their actual candidates.

This document performs no incident investigation, containment, recovery, security audit, or external notification on a live target.

## PlantUML diagram

[View KanbanFlow incident triage](../diagrams/incident-triage.png) · [Inline figure in numbered deliverable](../03-%28SI%29-Support-and-Incidents.md)

[Editable PlantUML source](../diagrams/incident-triage.puml)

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

title KanbanFlow Incident Triage and Closure Evidence
start
:Identify actual target, symptom, time, and safe evidence; <<#1D4060>>
:Separate confirmed impact, hypotheses, and unknowns; <<#1D4060>>
if (Ongoing harmful access or writes?) then (yes)
 :Assess authorized target-specific containment; <<#1D4060>>
 :Record outcome and preserve relevant state; <<#174A43>>
endif
:Trace affected boundary and diagnose actual cause; <<#1D4060>>
:Choose scoped correction, compatible recovery, or investigation; <<#1D4060>>
:Record intervention identity and actual results; <<#174A43>>
:Verify affected journeys, authority, data, and services; <<#174A43>>
if (Closure criteria demonstrated?) then (yes)
 :Record outcome and residual impact; <<#174A43>>
else (no)
 :Keep incident open with gaps and required next action; <<#1D4060>>
endif
:Link regression and maintenance follow-up; <<#1D4060>>
stop
@enduml
```

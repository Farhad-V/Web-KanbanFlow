# Milestone 6 — Notifications

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Historical status and source identity

**Recorded status: Completed.** The original record states completion after PR #31 merged. Local Git history confirms b02b0b5 as the notifications-frontend merge commit.

- [Completion commit](https://github.com/Farhad-V/Web-KanbanFlow/commit/b02b0b5)
- [Milestone index](../milestones.md)

This is a historical delivery record. No completion date, named reviewer, measured coverage percentage, or fresh test result is reconstructed here.

## Purpose

Milestone 6 added persistent in-app notifications for task assignments and reassignments. The intended outcome is that a recipient can discover relevant assignment updates and manage unread state inside KanbanFlow.

Notifications support awareness; they do not establish a guaranteed immediate-delivery service or a measured productivity improvement.

## Historical scope and objectives

| Area | Recorded objective |
| --- | --- |
| Assignment | Notify users when a task is assigned to them. |
| Reassignment | Notify the new assignee when an existing task is reassigned. |
| Unnecessary events | Prevent duplicate and unnecessary notifications. |
| Persistence | Store notifications in the database. |
| Access | Provide authenticated notification endpoints. |
| Interface | Add a notification panel with unread-state management. |
| Regression | Preserve task activity and authorization behavior. |

The original record's complete-test-coverage objective did not include a coverage report or exact check results. It is not treated as proof of measured full coverage.

## Pull requests

| PR | Historical description | Reference |
| --- | --- | --- |
| #30 | Notifications backend | [PR #30](https://github.com/Farhad-V/Web-KanbanFlow/pull/30) |
| #31 | Notifications frontend | [PR #31](https://github.com/Farhad-V/Web-KanbanFlow/pull/31) |

Descriptions come from the original document. Source integration does not imply production deployment or a complete browser verification record.

## Notification interaction

1. A permitted user creates or changes a task assignment.
2. The backend validates and authorizes the task operation.
3. Accepted changes persist task state and eligible notification records.
4. A signed-in recipient requests their notifications and unread count.
5. The panel presents those records and supports permitted state actions.
6. Subsequent requests reflect accepted read/deletion changes.

Current documentation includes listing, unread filtering/counts, marking one or all read, and deleting notifications. Inspect historical source at the completion commit for the exact milestone-time implementation; main may contain later changes.

## Recipient and access boundaries

Notifications must be scoped to the authenticated recipient. A user must not read or mutate another user's notification through a direct request.

Self-assignment, unchanged assignment, reassignment, and unassignment need distinct checks so notification behavior matches accepted work changes rather than generating unnecessary events. Task visibility and current access remain important when opening referenced resources.

Frontend controls are not authorization. Backend request checks and persisted records determine accepted state.

## Implementation and test references

- [API routes](../../../../../../backend/routes/api.php)
- [Notification tests](../../../../../../backend/tests/Feature/NotificationApiTest.php)
- [Task tests](../../../../../../backend/tests/Feature/TaskApiTest.php)
- [Activity tests](../../../../../../backend/tests/Feature/ActivityLogApiTest.php)

These are navigation links to current source. They do not assert unchanged historical test contents or a freshly executed pass result.

## Acceptance and verification criteria

| Concern | Relevant evidence |
| --- | --- |
| Assignment awareness | Eligible assignment creates the expected recipient notification. |
| Reassignment | The accepted assignee change produces the intended notification behavior. |
| Duplicate/self cases | Unchanged or unnecessary operations do not generate unwanted records. |
| Recipient isolation | Cross-user list/read/delete requests do not expose or alter another recipient's records. |
| Unread state | Count/filter and read actions agree with persisted state. |
| Persistence | Accepted actions remain correct after refresh. |
| Error handling | Invalid, denied, or failed actions show understandable feedback. |
| Regression | Task authorization and activity behavior remain valid. |

These are verification targets, not newly executed milestone results. The original document provides no exact historical test count or environment. Record fresh checks with the [verification template](../../../../07-Deployment-Release/Release-History/verification-template.md).

## Scope exclusions and operational limits

This milestone concerns database notifications. It does not promise email, SMS, push services, external messaging, or guaranteed real-time synchronization.

Database/service availability and session configuration affect retrieval and state changes. Browser refresh or polling behavior should be verified against the actual implementation rather than inferred from notification persistence.

## Related milestones, releases, and open risks

[Milestone 5](MILESTONE_5.md) introduced comments and activity. [Milestone 7](MILESTONE_7.md) extended analytics and assignee controls while preserving assignment notification behavior.

Consult [release records](../../../../07-Deployment-Release/Release-History/README.md) for later delivery and corrections. The manager remove/re-add membership loophole remains a separate unresolved policy issue; this milestone does not close it.

Backend SQLite tests do not prove MySQL contention or browser usability. Use the [quality plan](../quality-and-risk-plan.md) for proportionate checks.

## Completion interpretation and maintenance

Historical completion identifies the recorded feature integration. It does not establish a service-level guarantee, production deployment, recovery capability, or defect-free future behavior.

Preserve the original completion identity and link later changes to their actual commits/releases. Keep diagram source and preview synchronized and avoid backdating later validation.

## PlantUML diagram

![KanbanFlow Milestone 6 database notifications](diagrams/MILESTONE_6.png)

[Editable source](diagrams/MILESTONE_6.puml)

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

title KanbanFlow Milestone 6 Database Notifications
left to right direction
actor "Authorized task editor" as Editor
actor Assignee
rectangle "Task assignment request" as Request #174A43
rectangle "Backend validation and access" as Backend #40345C
database "Task and notification records" as Data #174A43
rectangle "Notification panel\nUnread state and read actions" as Panel #1D4060
Editor --> Request
Request --> Backend
Backend --> Data : persist accepted assignment
Backend --> Data : notify eligible recipient
Assignee --> Panel : inspect own notifications
Panel --> Backend : authenticated requests
Data --> Backend : recipient-scoped records
note bottom of Backend
Check self-assignment and duplicate cases.
Database notifications do not imply email or SMS.
end note
@enduml
```
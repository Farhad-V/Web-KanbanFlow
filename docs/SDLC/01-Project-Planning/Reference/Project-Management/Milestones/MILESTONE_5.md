# Milestone 5 — Collaboration and Activity Tracking

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Historical status and source identity

**Recorded status: Completed.** The original milestone record states completion after PR #29 merged. The local Git history confirms that cc326c6 is the merge commit for the activity-feed frontend pull request.

- [Completion commit](https://github.com/Farhad-V/Web-KanbanFlow/commit/cc326c6)
- [Milestone index](../milestones.md)

No completion date, named reviewer, or fresh test result is reconstructed here. This is a historical delivery record, not proof that every collaboration scenario is defect-free on current main.

## Purpose

Milestone 5 added task discussion and workspace activity history so permitted users could inspect collaboration context alongside work. Comments preserve discussion associated with tasks, while activity records make supported work events available through a workspace feed.

This intended benefit is not a measured productivity claim.

## Delivered scope described by the record

| Area | Historical outcome |
| --- | --- |
| Comments backend | Task comments with authorship, timestamps, validation, and authorization rules. |
| Comments frontend | User interface for task discussion and permitted comment operations. |
| Activity backend | Workspace-scoped recording of supported task/work operations. |
| Activity frontend | Workspace activity feed with filtering. |

The scope does not promise chat, external collaboration integrations, email/SMS delivery, or a guaranteed real-time update transport.

## Historical objectives

- Allow permitted workspace users to discuss tasks.
- Preserve comment authorship and timestamps.
- Restrict comment editing and deletion through backend authorization.
- Record important supported work operations in activity history.
- Provide an inspectable, filtered workspace activity feed.
- Verify affected backend behavior and frontend build compatibility.

The original text mentioned full test coverage, but it did not provide coverage measurement or check results. This expanded record does not turn that objective into a quantified coverage claim.

## Pull request sequence

| PR | Historical description | Reference |
| --- | --- | --- |
| #26 | Task comments backend | [PR #26](https://github.com/Farhad-V/Web-KanbanFlow/pull/26) |
| #27 | Task comments frontend | [PR #27](https://github.com/Farhad-V/Web-KanbanFlow/pull/27) |
| #28 | Workspace activity logging backend | [PR #28](https://github.com/Farhad-V/Web-KanbanFlow/pull/28) |
| #29 | Workspace activity feed frontend | [PR #29](https://github.com/Farhad-V/Web-KanbanFlow/pull/29) |

Descriptions are retained from the historical document. The completion commit identifies source integration, not production deployment or customer acceptance.

## Collaboration flow

1. A signed-in user opens a permitted workspace and task.
2. The frontend requests comments or submits a comment operation.
3. The backend checks current access and validates the request.
4. Accepted operations persist records and preserve associated authorship.
5. Supported work events are available through the activity feed.
6. The feed presents permitted records and relevant filters.

This flow describes the intended/current collaboration boundary. Consult historical tagged source when investigating the precise behavior at milestone completion; main has received later corrections.

## Implementation and check references

- [API routes](../../../../../../backend/routes/api.php)
- [Comment tests](../../../../../../backend/tests/Feature/TaskCommentApiTest.php)
- [Activity tests](../../../../../../backend/tests/Feature/ActivityLogApiTest.php)
- [Review regression tests](../../../../../../backend/tests/Feature/ReviewRegressionTest.php)

These current-source references help navigation. Their presence does not establish that they existed unchanged at cc326c6 or that they passed in a fresh run for this documentation edit.

## Acceptance and verification boundaries

| Concern | Relevant observation or check |
| --- | --- |
| Saved discussion | Accepted comments remain associated with the correct task and author after refresh. |
| Modification permissions | Allowed edits/deletions succeed; denied requests do not change persisted records. |
| Current membership | Removed users do not retain unauthorized comment modification access. |
| Visibility | Private-board and nested-resource access rules apply to comments and activity. |
| Activity scope | Feed records belong to permitted workspace/resource context. |
| Failure feedback | Invalid or denied operations show understandable feedback. |

These are verification criteria, not newly executed milestone test results. The original record supplies no exact historical test count or environment evidence. Use the [verification template](../../../../07-Deployment-Release/Release-History/verification-template.md) when recording fresh checks.

## Later corrections and residual risks

[v1.0.1](../../../../07-Deployment-Release/Release-History/v1.0.1.md) later refined private-board visibility and revoked comment changes for removed members. Those changes should not be backdated into this milestone's initial delivery claims.

The manager remove/re-add role-change loophole remains a separate unresolved membership-policy issue. It is not closed by this milestone or documentation update. See the [decision register](../decision-register.md) and [quality plan](../quality-and-risk-plan.md).

## Completion and follow-up interpretation

Historical completion means the milestone's recorded feature sequence reached integration at the cited commit. It does not imply complete browser coverage, MySQL contention verification, production availability, or absence of future defects.

Link future corrections to their actual commits/releases. Preserve historical identities and keep proposed improvements in the [product backlog](../product-backlog.md).

## PlantUML diagram

![KanbanFlow Milestone 5 collaboration and activity](diagrams/MILESTONE_5.png)

[Editable source](diagrams/MILESTONE_5.puml)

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

title KanbanFlow Milestone 5 Collaboration and Activity
left to right direction
actor "Authorized workspace user" as U
rectangle "Task comment interface" as C #174A43
rectangle "Backend access and validation" as B #40345C
database "Comments and activity records" as D #174A43
rectangle "Workspace activity feed" as F #1D4060
U --> C : read or submit comment
C --> B : permitted request
B --> D : accepted comment operations
B --> D : record supported work events
U --> F : inspect and filter activity
F --> B : request permitted activity
D --> B : scoped records
note bottom of B
Historical milestone delivery is recorded.
Later releases refined visibility and
removed-member comment authorization.
end note
@enduml
```
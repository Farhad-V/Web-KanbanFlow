# Milestone 7 — Workspace Analytics and Task Assignment

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Historical status and source identity

**Recorded status: Completed.** The original milestone record states completion after PR #35 merged. Local Git history confirms 1e85e85 as the task-assignee frontend merge commit.

- [Completion commit](https://github.com/Farhad-V/Web-KanbanFlow/commit/1e85e85)
- [Milestone index](../milestones.md)

No completion date, named reviewer, measured coverage report, or fresh check result is reconstructed here. Historical completion identifies source integration, not production deployment or the absence of later defects.

## Purpose

Milestone 7 added workspace-level progress summaries, deadline visibility, personal task tracking, and frontend assignee controls. The intended outcome is that permitted users can inspect work distribution and update task ownership in the application.

Analytics make recorded information visible; they do not guarantee forecasting accuracy, productivity improvements, or real-time reporting.

## Historical scope and objectives

| Area | Recorded outcome |
| --- | --- |
| Workspace summaries | Summary statistics for permitted workspace work. |
| Project distribution | Project counts by status. |
| Task distribution | Task counts by status and priority. |
| Deadline views | Overdue, due-today, and upcoming tasks. |
| Personal work | Tasks assigned to the current user. |
| Access boundaries | Workspace-scoped analytics authorization. |
| Assignment controls | Assignee selection during task creation and editing. |
| Regression | Preserve assignment and reassignment notification behavior. |

The original record included broad backend/frontend verification as an objective but no exact test counts or environment results. Do not infer complete measured coverage from that objective.

## Pull request sequence

| PR | Historical description | Reference |
| --- | --- | --- |
| #33 | Workspace analytics backend | [PR #33](https://github.com/Farhad-V/Web-KanbanFlow/pull/33) |
| #34 | Workspace analytics frontend | [PR #34](https://github.com/Farhad-V/Web-KanbanFlow/pull/34) |
| #35 | Task assignee frontend controls | [PR #35](https://github.com/Farhad-V/Web-KanbanFlow/pull/35) |

Descriptions are retained from the original document. The completion commit anchors historical integration; current main contains later changes.

## Analytics flow

1. A signed-in user opens a permitted workspace summary.
2. The frontend requests analytics through the backend.
3. The backend applies workspace and relevant resource-access rules.
4. Permitted project/task records supply counts and task lists.
5. The frontend presents distributions, deadline views, and personal work.
6. Relevant accepted mutations must refresh affected displayed data.

Refresh behavior is a current correctness concern; v1.0.2 later corrected stale analytics after project creation, editing, and deletion. That correction must not be backdated into initial milestone delivery.

## Assignment flow

1. A permitted user selects an assignee when creating or editing a task.
2. The backend validates the task request and eligible assignment.
3. Accepted changes persist the assigned user or unassigned state.
4. Assignment/reassignment follows the existing notification behavior.
5. Task views and relevant personal-work summaries reflect accepted state.

Frontend controls are not authorization. Requests and persisted data determine whether an assignment is accepted.

## Data and access boundaries

- Workspace membership limits analytics access.
- Board visibility and nested-resource restrictions remain relevant to summaries and task lists.
- Personal-work views must represent the authenticated user's permitted work.
- Invalid or denied assignment changes must not alter accepted records.
- Deadline results depend on actual due-date values and the application's date/time interpretation.

Inspect source when evaluating exact grouping, filtering, and date behavior; this document does not invent timezone guarantees or reporting formulas.

## Implementation and check references

- [API routes](../../../../../../backend/routes/api.php)
- [Workspace analytics tests](../../../../../../backend/tests/Feature/WorkspaceAnalyticsApiTest.php)
- [Task tests](../../../../../../backend/tests/Feature/TaskApiTest.php)
- [Notification tests](../../../../../../backend/tests/Feature/NotificationApiTest.php)
- [Review regression tests](../../../../../../backend/tests/Feature/ReviewRegressionTest.php)

These current-source links provide navigation. They do not imply unchanged historical tests or a fresh pass result for this documentation edit.

## Acceptance and verification criteria

| Concern | Relevant observation or check |
| --- | --- |
| Summary accuracy | Counts and distributions agree with permitted stored records. |
| Deadline boundaries | Relevant due-date cases appear in the intended categories. |
| Personal work | Current-user task lists reflect assignment and access rules. |
| Authorization | Denied users cannot retrieve workspace/private-resource information. |
| Assignment persistence | Accepted assignment changes remain correct after refresh. |
| Invalid assignment | Rejected requests preserve the previous stored state and show feedback. |
| Notification regression | Assignment/reassignment follows intended recipient behavior. |
| Cache refresh | Relevant project/task changes update displayed summaries. |
| Empty and failure states | Missing data and failed requests produce understandable views. |

These are criteria for fresh checks, not historical test results. Record exact commit, environment, scenarios, and outcomes with the [verification template](../../../../07-Deployment-Release/Release-History/verification-template.md).

## Later corrections and known issues

[v1.0.1](../../../../07-Deployment-Release/Release-History/v1.0.1.md) refined private-board visibility, including analytics-related access. [v1.0.2](../../../../07-Deployment-Release/Release-History/v1.0.2.md) corrected project-change analytics invalidation and recorded browser refresh validation.

The manager remove/re-add role-change loophole remains unresolved and requires its own policy decision and enforcement. See the [decision register](../decision-register.md).

Backend SQLite evidence does not establish MySQL contention behavior; browser evidence is needed for cache refresh and assignee controls. Use the [quality plan](../quality-and-risk-plan.md).

## Relationships, exclusions, and maintenance

[Milestone 6](MILESTONE_6.md) provides the notification context preserved by assignment changes. [Milestone 8](MILESTONE_8.md) later added CI and build improvements.

This milestone does not promise forecasting, billing, time tracking, external reporting integrations, email/SMS delivery, or guaranteed real-time synchronization.

Preserve the historical completion identity, link later corrections to their actual releases, and synchronize the PlantUML source and preview when this record changes.

## PlantUML diagram

![KanbanFlow Milestone 7 analytics and assignment](diagrams/MILESTONE_7.png)

[Editable source](diagrams/MILESTONE_7.puml)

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

title KanbanFlow Milestone 7 Analytics and Assignment
left to right direction
actor "Authorized workspace user" as U
rectangle "Workspace analytics view" as A #1D4060
rectangle "Task assignee controls" as T #174A43
rectangle "Backend access and validation" as B #40345C
database "Projects, tasks, membership" as D #40345C
rectangle "Assignment notification behavior" as N #1D4060
U --> A : inspect summaries and deadlines
A --> B : request scoped analytics
B --> D : permitted records
U --> T : create or edit assignment
T --> B : validated task mutation
B --> D : persist accepted assignment
B --> N : eligible assignment event
note bottom of A
v1.0.2 later corrected analytics refresh
after project changes.
end note
@enduml
```
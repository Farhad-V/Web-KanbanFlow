# KanbanFlow Overview and Goals

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Product overview

KanbanFlow is a full-stack, browser-based project management application. It organizes collaborative work into workspaces, projects, boards, workflow columns, and tasks so users can inspect ownership and progress in a shared place.

The React and TypeScript frontend provides the interface. The Laravel backend handles authentication, authorization, validation, and persistence through the configured database. MySQL is the documented application setup. See the [system context](project-context-diagram.md) and [project README](../../../../../README.md) for implementation and setup details.

## Purpose and problem

The working problem hypothesis is that scattered task information makes ownership, priorities, and workflow progress hard to follow. KanbanFlow responds with structured boards, assigned tasks, and task-related collaboration.

This purpose is a product definition, not proof of increased productivity. Validate the hypothesis with representative users and observed journeys; see the [problem statement](project-problem-statement.md).

## Intended users

| User | Intended use |
| --- | --- |
| Workspace owner | Organize the workspace and make membership decisions. |
| Manager | Coordinate work within the permissions enforced by the backend. |
| Member | Contribute to tasks and collaborate within permitted workspaces. |
| Viewer | Inspect information within permitted workspaces. |
| Maintainer or operator | Develop, verify, configure, and run the application. |

These descriptions are not a complete authorization matrix. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Work model

| Level | Purpose |
| --- | --- |
| Workspace | Collaboration boundary with membership and roles. |
| Project | Group related work and its boards. |
| Board | Present a workflow for a project. |
| Column | Represent a workflow stage and optional WIP limit. |
| Task | Record actionable work, priority, ownership, and related discussion. |

A typical journey is to sign in, open or create a permitted workspace, select a project and board, create workflow columns, then add, assign, and move tasks. Access and management actions depend on authorization.

## Current capabilities

- Registration, login, logout, authenticated sessions, and protected routes.
- Workspace membership and project/board management.
- Ordered columns and tasks, drag-and-drop interaction, keyboard movement, and WIP limits.
- Task priorities, descriptions, due dates, assignments, and completion state.
- Comments, activity history, database notifications, and workspace analytics.
- List search, responsive navigation, Light/Dark/System themes, and browser-saved preferences.
- Validation feedback, password visibility controls, keyboard-aware dialogs, and error recovery screens.

The [release history](../../../07-Deployment-Release/Release-History/README.md) records published changes. Current main can include later untagged changes; a capability list does not establish that every journey has been freshly tested on every commit.

## Product goals and acceptance targets

| ID | Goal | Observable acceptance target | Suggested evidence |
| --- | --- | --- | --- |
| G-01 | Make ownership visible | A saved task displays the assigned member after refresh. | Assignment journey and persistence checks. |
| G-02 | Make progress visible | Moving a task changes its workflow stage and persists. | Board movement and ordering checks. |
| G-03 | Control active work | Applicable WIP limits reject a move into a full column with clear feedback. | Backend regression, browser rollback, and relevant MySQL contention checks. |
| G-04 | Keep collaboration attached to work | Authorized users can inspect saved comments and activity for a task. | Comment and activity journeys with permission checks. |
| G-05 | Provide understandable feedback | Failed actions explain the error without presenting unsaved work as accepted. | Validation, session, and failed-mutation scenarios. |
| G-06 | Support accessible navigation | Core journeys work with a keyboard and on narrow layouts; selected theme persists. | Browser focus, layout, and theme checks. |
| G-07 | Protect workspace boundaries | Resource access follows the agreed role and visibility policy. | Backend authorization checks, including closure of the known loophole. |

These are verification targets rather than universal guarantees. Record results against an exact commit and environment using the [verification template](../../../07-Deployment-Release/Release-History/verification-template.md).

## Success evaluation

Evaluate whether a representative user can complete the workspace-to-task journey without assistance, identify ownership and stage, and recover from an invalid or failed action. Capture observed difficulties and use them to prioritize improvements.

No numeric adoption, time-saving, performance, availability, or capacity targets have been agreed in this document. Establish baselines before setting numerical goals. Automated test counts describe verification coverage, not product success.

## Scope and exclusions

The current working definition covers task-based collaboration and workflow tracking. It does not promise billing, payroll, time tracking, offline editing, third-party synchronization, email/SMS delivery, or a guaranteed real-time synchronization service.

Consult [scope and stakeholders](scope-and-stakeholders.md), the [scope boundary](scope-boundary-diagram.md), and [assumptions and constraints](assumptions-and-constraints.md) before expanding requirements.

## Priorities and maintenance

Preserve the owner-only membership rule and assess role boundaries against candidate-specific regression evidence. Proposed user guidance, recovery procedures, and usability reviews are tracked in the [roadmap](../Project-Management/roadmap.md); they are not dated delivery commitments.

Update this overview when implemented capabilities, target users, scope, or agreed goals change. Keep source diagrams and image previews synchronized, and keep historical validation separate from fresh results.

## PlantUML diagram

[View KanbanFlow overview and goals](diagrams/overview-and-goals.png) · [Inline figure in numbered deliverable](../../../02-Requirements-Engineering/01-%28BRS%29-Business-Requirements-Specification.md)

[Editable source](diagrams/overview-and-goals.puml)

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

title KanbanFlow Overview and Goals
left to right direction
actor "Workspace users" as U
rectangle "KanbanFlow" {
 rectangle "Organize work\nWorkspace > Project > Board" as O #1D4060
 rectangle "Track workflow\nColumns, tasks, WIP limits" as W #174A43
 rectangle "Collaborate\nAssignments, comments, activity" as C #1D4060
 rectangle "Inspect progress\nNotifications and analytics" as A #1D4060
}
rectangle "Intended outcomes\nVisible ownership\nReliable saved state\nAccessible interaction" as R #1D4060
U --> O
O --> W
W --> C
C --> A
W --> R
A --> R
note bottom of R
Acceptance targets require verification.
No productivity or uptime guarantee is implied.
end note
@enduml
```
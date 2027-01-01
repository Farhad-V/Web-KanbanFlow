# KanbanFlow Scope and Stakeholders

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose

This document defines the current working product boundary and the people who use, maintain, or operate KanbanFlow. It separates delivered capabilities, stakeholder responsibilities, exclusions, and unresolved policy decisions.

Responsibilities described here are not a complete authorization matrix or a record of named project assignments. Backend policies and resource access checks determine actual permitted actions.

## Included product scope

| Area | Included capabilities | Boundary |
| --- | --- | --- |
| Accounts and sessions | Registration, login, logout, authenticated-user access, and protected routes. | Correct session, cookie, origin, and CSRF configuration is required. |
| Workspaces and membership | Workspace organization and owner, manager, member, and viewer membership roles. | All membership mutations are owner-only; the bypass is corrected under DEC-003/PB-001. |
| Projects and boards | Project organization, board visibility, ordered boards, and resource-list search. | Visibility and nested resource access must be enforced by the backend. |
| Workflow columns | Ordered stages and optional WIP limits. | Limits and ordering require appropriate integrity and contention checks. |
| Tasks | Creation, editing, priorities, descriptions, due dates, assignments, completion, and movement. | Management and contribution actions depend on authorization. |
| Collaboration | Comments, activity history, database notifications, and workspace analytics. | Information is scoped to permitted resources; email/SMS delivery is not promised. |
| Interface | Navigation, themes, responsive layouts, validation feedback, keyboard interaction, and error recovery. | Browser behavior requires runtime verification, not build success alone. |

The [project README](../../../../../README.md) describes implemented features. The [release records](../../../07-Deployment-Release/Release-History/README.md) identify published history; later main commits do not automatically constitute a new release.

## Work and data boundaries

The collaboration hierarchy is workspace, project, board, column, and task. Membership establishes a workspace access context, while board visibility and nested-resource rules add further restrictions.

Task-related comments, activity, notifications, and summaries must respect applicable access rules. Frontend controls assist navigation and feedback; they cannot replace backend authorization.

Browser-local theme preferences are separate from shared work records. Database availability and accepted backend mutations determine whether collaborative changes persist.

## Stakeholder register

| Stakeholder | Need or interest | Responsibility | Participation |
| --- | --- | --- | --- |
| Workspace owner | Controlled workspace organization and membership | Make membership decisions and administer permitted workspace operations. | Clarify membership policy and validate administration journeys. |
| Manager | Coordinated work and visible progress | Coordinate resources within backend-enforced permissions. | Validate management flows and policy consequences. |
| Member | Clear assignments and task context | Contribute to permitted work and maintain task information. | Exercise assignment, movement, and collaboration journeys. |
| Viewer | Readable, permitted progress information | Inspect resources available to the role. | Validate read-only journeys and access denials. |
| Maintainer | Correct, reviewable implementation | Implement changes, review source, and record verification evidence. | Assess dependencies, regressions, and documentation impacts. |
| Operator | Available services and recoverable data | Configure runtime, database access, backups, and recovery processes. | Review deployment requirements and operational checks. |

These are stakeholder categories. Names, staffing, dates, approval authority, and organizational reporting lines have not been assigned in this document.

## Responsibility versus permission

A responsibility explains a stakeholder's intended contribution. A permission specifies which action the system allows on a resource. Do not infer an allowed action from a role description alone.

Examples requiring backend verification include private-board access, nested task/comment requests, membership changes, removed-member access, and workspace-scoped analytics. The known manager removal/re-addition path must be assessed alongside direct role updates.

Only owners can mutate membership under the implemented rule. See the [decision register](../Project-Management/decision-register.md) for the recorded owner-only policy.

## Supporting systems and project activities

React/TypeScript and Laravel provide the application interface and backend. MySQL is the documented application database. GitHub and GitHub Actions support source management and automated checks.

Development review, testing, documentation, release preparation, and operational guidance are project activities that support delivery. They are not user-facing integrations. A GitHub release does not prove production deployment or backup restoration.

See [system context](project-context-diagram.md) and [external systems](stakeholders-and-external-systems.md).

## Excluded from the current working definition

- Billing, payroll, and time tracking.
- Offline task editing.
- Third-party task synchronization.
- Guaranteed real-time multi-user synchronization.
- Email or SMS notification delivery.
- Numerical availability, capacity, performance, or productivity guarantees.

These exclusions describe current scope, not a permanent prohibition on future features. Any addition needs agreed requirements, affected users, data boundaries, permission rules, and verification criteria.

## Open decisions and dependencies

| Topic | Needed decision or evidence |
| --- | --- |
| Future manager membership delegation | Requires a new explicit safe policy and direct/indirect regression coverage; current mutations are owner-only. |
| Browser support | Agree the supported matrix and verify relevant browser and keyboard journeys. |
| Operational readiness | Define hosting, recovery objectives, backups, and restore evidence before production claims. |
| Product success targets | Establish user observations and baselines before numerical commitments. |

Track candidate improvements in the [product backlog](../Project-Management/product-backlog.md). Do not interpret roadmap proposals as scheduled commitments.

## Scope-change process

1. State the user problem and the affected stakeholders.
2. Identify current behavior and the proposed addition or change.
3. Assess API, data, authorization, compatibility, and operational impacts.
4. Agree acceptance criteria and unresolved decisions.
5. Record the decision and update relevant definitions, diagrams, and backlog items.
6. Implement and verify the scoped change before recording it as delivered.

No new feature or policy is approved merely by adding it to documentation.

## Acceptance and review

Validate included scope through representative permitted journeys and direct denied-access checks. Link results to an exact commit and environment. Use the [risk and success criteria](risks-and-success-criteria.md) to identify material failure boundaries.

Review this document when capabilities, role rules, integrations, or operational responsibilities change. Keep exclusions and open decisions visible and synchronize the PlantUML source and preview.

## Related definitions

- [Overview and goals](overview-and-goals.md)
- [Scope boundary diagram](scope-boundary-diagram.md)
- [Assumptions and constraints](assumptions-and-constraints.md)
- [Problem statement](project-problem-statement.md)

## PlantUML diagram

![KanbanFlow scope and stakeholders](diagrams/scope-and-stakeholders.png)

[Editable source](diagrams/scope-and-stakeholders.puml)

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

title KanbanFlow Scope and Stakeholders
left to right direction
actor "Workspace owner" as Owner
actor Manager
actor Member
actor Viewer
actor Maintainer
actor Operator
rectangle "KanbanFlow product scope" {
 rectangle "Membership and workspace organization" as W #40345C
 rectangle "Projects, boards, columns, tasks" as T #174A43
 rectangle "Comments, activity, notifications, analytics" as C #1D4060
}
rectangle "Development and operation" as Ops #1D4060
Owner --> W : administer
Manager --> T : coordinate permitted work
Member --> T : contribute where authorized
Viewer --> T : inspect permitted resources
T --> C : collaboration context
Maintainer --> Ops : implementation and checks
Operator --> Ops : configuration and recovery
Ops ..> W : supports application
note bottom of W
Responsibilities are not an authorization matrix.
Membership mutations are owner-only.
end note
@enduml
```
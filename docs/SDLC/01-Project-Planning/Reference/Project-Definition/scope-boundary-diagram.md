# KanbanFlow Scope Boundary Diagram

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and interpretation

This document shows which capabilities belong to KanbanFlow's current working product definition, which responsibilities support it, and which capabilities are excluded. It complements the [system context](project-context-diagram.md): a system boundary describes components and interactions, while a scope boundary describes the work the product is intended to cover.

Included scope does not mean every behavior is defect-free or freshly verified. Exclusion does not permanently prohibit a future feature. No new requirement is approved merely because it is mentioned here.

## Included capabilities

| Area | Included scope | Boundary condition |
| --- | --- | --- |
| Authentication | Registration, login, logout, authenticated sessions, and protected routes. | Requires correctly configured origins, cookies, and CSRF behavior. |
| Workspace organization | Workspaces, membership roles, and permitted management operations. | All membership mutations are owner-only; managers retain project/board management. |
| Project organization | Projects and boards, visibility, ordering, and list search. | Backend access rules apply to direct and nested requests. |
| Workflow | Ordered columns, tasks, movement, and optional WIP limits. | Valid ordering and applicable limits must survive relevant concurrent operations. |
| Task details | Priorities, descriptions, due dates, assignments, and completion state. | Changes must be accepted and persisted by the backend. |
| Collaboration | Comments, activity history, database notifications, and workspace analytics. | Information must respect permitted workspace and board access. |
| Interface | Navigation, responsive layouts, Light/Dark/System themes, keyboard interaction, validation, and recovery feedback. | Browser usability and failure recovery require runtime checks. |

Consult the [overview](overview-and-goals.md) and [project README](../../../../../README.md) for product behavior. Use [release records](../../../07-Deployment-Release/Release-History/README.md) for published history rather than treating all current main commits as a release.

## Outside the current working definition

| Capability | Exclusion and implication |
| --- | --- |
| Billing and payroll | No billing, payment, or payroll workflow is promised. |
| Time tracking | Task management is not a time-accounting service. |
| Offline editing | Saved collaborative work depends on available application services and accepted requests. |
| Guaranteed real-time synchronization | No transport or cross-user update guarantee is established here. |
| Third-party task synchronization | No external task-system integration is promised by this definition. |
| Email or SMS delivery | Current notification scope describes database notifications. |
| Numerical service guarantees | Availability, capacity, response-time, and productivity commitments require agreed targets and measurement. |

These exclusions are planning boundaries rather than assertions about all possible future architecture.

## Supporting responsibilities

Source review, automated checks, documentation, release preparation, runtime configuration, database operation, and recovery planning support the product. They are separate from user-facing capabilities.

GitHub and GitHub Actions support development. Current CI runs backend tests and frontend lint/build, without automatically deploying the application. Publishing a GitHub release does not establish production availability or backup restoration.

Operators must define deployment-specific settings, data protection, backup ownership, and recovery evidence before making operational claims. See [upgrade and rollback guidance](../../../07-Deployment-Release/Release-History/upgrade-and-rollback.md).

## Permission and data boundaries

- Workspace membership and board visibility restrict resource access.
- Nested tasks, comments, activity, and summaries must respect applicable backend authorization.
- Hidden frontend controls cannot substitute for direct-request enforcement.
- Browser-local theme preferences are separate from persistent shared work data.
- Rejected mutations must not leave the interface presenting unsaved changes as accepted.
- Code rollback does not automatically reverse database changes or restore records.

The diagram describes scope; it is not a complete role/action matrix, database model, or security certification.

## Open decisions and assumptions

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. Preserve the selected owner-only rule and regression-test direct and indirect membership paths when affected.

Supported browser coverage, hosting topology, recovery objectives, and numerical capacity targets require explicit decisions and environment evidence. Review [assumptions and constraints](assumptions-and-constraints.md) before broadening claims.

## Scope-change process

1. State the user problem and affected stakeholders.
2. Describe the proposed behavior and its relationship to existing scope.
3. Assess data, API, permissions, compatibility, and operational dependencies.
4. Define observable acceptance criteria and required verification.
5. Record the agreed decision and update scope, backlog, and related diagrams.
6. Implement and verify the change against an exact commit.
7. Record delivered behavior and limitations in the relevant release documentation.

Track candidate changes in the [product backlog](../Project-Management/product-backlog.md) and decisions in the [decision register](../Project-Management/decision-register.md). Proposed work is not a dated delivery commitment.

## Acceptance and evidence

Verify included journeys and affected denied-access paths using isolated data. Match check depth to risk: static checks and build results do not establish browser usability, MySQL contention, deployment, or recovery correctness.

Use the [risk and success criteria](risks-and-success-criteria.md) and [verification template](../../../07-Deployment-Release/Release-History/verification-template.md) to record results, exact commit/environment, failures, and unverified boundaries.

## Diagram notation and maintenance

The included box contains product capabilities. Supporting responsibilities are shown separately with dashed relationships. The excluded box records planning boundaries and has no integration arrows, since no implementation of those capabilities is promised.

Review this boundary whenever product scope, role policy, integrations, or operational commitments change. Keep the editable PlantUML source and rendered preview synchronized.

## Related documents

- [Scope and stakeholders](scope-and-stakeholders.md)
- [Problem statement](project-problem-statement.md)
- [Stakeholders and external systems](stakeholders-and-external-systems.md)

## PlantUML diagram

[View KanbanFlow product scope boundary](diagrams/scope-boundary-diagram.png) · [Inline figure in numbered deliverable](../../02-%28SS-WBS%29-Scope-Statement-and-Work-Breakdown-Structure.md)

[Editable source](diagrams/scope-boundary-diagram.puml)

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

title KanbanFlow Product Scope Boundary
left to right direction
actor "Workspace users" as Users
rectangle "Included product scope" {
 rectangle "Authentication and membership" as Auth #40345C
 rectangle "Projects, boards, columns, tasks" as Work #174A43
 rectangle "Assignments, comments, activity" as Collaboration #1D4060
 rectangle "Database notifications and analytics" as Insights #174A43
 rectangle "Search, themes, accessible interaction" as UX #40345C
}
rectangle "Supporting responsibilities" {
 rectangle "Source review and CI" as CI #1D4060
 rectangle "Runtime, database, backup decisions" as Operations #174A43
}
rectangle "Outside current working scope" {
 rectangle "Billing, payroll, time tracking" as Business #1D4060
 rectangle "Offline editing and guaranteed real-time sync" as Sync #1D4060
 rectangle "Third-party task synchronization" as Integration #174A43
 rectangle "Email and SMS delivery" as Delivery #1D4060
}
Users --> Auth
Auth --> Work
Work --> Collaboration
Collaboration --> Insights
Users --> UX
CI ..> Work : supports delivery
Operations ..> Auth : supports operation
note bottom of Auth
Membership mutations are owner-only.
Included scope is not proof of complete enforcement.
end note
note bottom of Integration
Future additions require agreed requirements,
permissions, and verification.
end note
@enduml
```
# KanbanFlow Project Context

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose

This document locates KanbanFlow among its users, supporting services, and development infrastructure. It explains the major interaction and responsibility boundaries without prescribing a hosting provider or deployment topology.

The diagram is a high-level context view with the frontend and backend shown inside the application boundary. It is not a complete component, database, endpoint, or network diagram.

## System of interest

KanbanFlow is a browser-based application for workspace collaboration, project organization, and Kanban task workflows. Its frontend presents boards and user interactions; its backend authenticates requests, checks permissions, validates changes, and accesses persistent records.

The application boundary includes the React/TypeScript frontend and Laravel backend. MySQL is shown as the supporting persistence service used in the documented application setup. GitHub and GitHub Actions support development rather than ordinary task-management requests.

## Actors and responsibilities

| Actor | Interaction or responsibility |
| --- | --- |
| Workspace owner | Uses the application to organize work and administer permitted membership operations. |
| Manager | Coordinates work within backend-enforced permissions. |
| Member | Contributes to tasks and collaboration within permitted resources. |
| Viewer | Inspects permitted workspace information. |
| Maintainer | Changes source, reviews implementation, and examines automated verification. |
| Operator | Configures and runs services, maintains database availability, and plans recovery. |

Responsibilities are distinct from a complete authorization matrix. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Systems and boundaries

| Boundary | Included behavior | Important limit |
| --- | --- | --- |
| User to frontend | Browser interaction, navigation, forms, and board workflows. | Browser usability requires runtime verification. |
| Frontend to backend | API requests and responses, session authentication, validation feedback. | URLs, stateful origins, cookies, and CSRF must be configured consistently. |
| Backend to database | Persistent users, membership, projects, boards, tasks, and related records. | Data access and integrity must be enforced by backend logic and database operations. |
| Maintainer to GitHub | Source history, review, and automated checks. | GitHub availability is not required for an already-running application's ordinary task requests. |
| Operator to runtime | Configuration, assets, service operation, and recovery preparation. | A published source release does not demonstrate production deployment or restore capability. |

The browser stores theme preference locally. This preference is not represented as shared account data synchronized across devices.

## Main interaction flows

### Authentication

A user submits registration or sign-in through the frontend. The frontend and backend participate in the configured Sanctum session/CSRF flow. Subsequent protected requests depend on the authenticated session and backend authorization.

Authentication failures, expired sessions, validation errors, and unavailable services must produce understandable feedback. Correct deployment-specific origins and cookie settings are prerequisites, not details the context diagram can guarantee.

### Task management and collaboration

A permitted user opens a workspace, project, and board. The frontend requests resource data from the backend. The backend checks access and reads the configured database.

Changes such as creating, assigning, commenting on, or moving a task are validated and persisted by the backend. Failed requests must not leave the frontend presenting rejected changes as accepted. Ordering and WIP limits need appropriate transaction and contention verification.

### Development and verification

Maintainers submit source changes through Git. GitHub Actions runs the configured backend tests and frontend lint/build for main pushes and pull requests targeting main. Those checks do not automatically deploy services or establish browser usability.

### Operation and recovery

Operators supply runtime configuration, database connectivity, and service availability. Backup, retention, restore, capacity, and deployment decisions require their own operational evidence. A code checkout does not restore application data.

## Data and trust boundaries

- Credentials and session state cross the browser/backend authentication boundary; do not place secrets in diagrams or documentation.
- Workspace membership, board visibility, and resource permissions must be enforced by the backend, even when frontend controls are hidden.
- Database records contain application and user information; operational access and backups require appropriate protection.
- Browser-local preferences are separate from persisted collaborative work.
- Development logs and verification artifacts should avoid exposing credentials or personal data.

This document describes architectural responsibilities, not a security certification or a promise that every threat has been tested.

## Exclusions and open decisions

The view does not promise offline editing, a guaranteed real-time synchronization service, external task integrations, billing, or email/SMS delivery. Current notification documentation describes database notifications.

Hosting topology, numerical availability/capacity targets, recovery objectives, and a supported browser matrix remain operational decisions. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Diagram notation

Solid arrows represent application interaction or source-management interaction. Dashed arrows represent development or operational responsibility. They do not imply a specific deployment transport, executable deployment pipeline, or automatic production changes.

## Related evidence

- [API routes](../../../../../backend/routes/api.php)
- [Sanctum configuration](../../../../../backend/config/sanctum.php)
- [CI workflow](../../../../../.github/workflows/ci.yml)
- [Overview and goals](overview-and-goals.md)
- [Stakeholders and external systems](stakeholders-and-external-systems.md)
- [Assumptions and constraints](assumptions-and-constraints.md)
- [Scope boundary](scope-boundary-diagram.md)
- [Upgrade and rollback guidance](../../../07-Deployment-Release/Release-History/upgrade-and-rollback.md)

Review this context when system boundaries, integrations, authentication, deployment responsibilities, or scope change. Keep the PlantUML source and preview synchronized.

## PlantUML diagram

[View KanbanFlow system context](diagrams/project-context-diagram.png) · [Inline figure in numbered deliverable](../../../03-System-Analysis/02-%28CSA%29-Current-System-Analysis.md)

[Editable source](diagrams/project-context-diagram.puml)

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

title KanbanFlow System Context
left to right direction
actor "Workspace users\nOwners, managers, members, viewers" as Users
actor "Maintainer" as Maintainer
actor "Operator" as Operator
rectangle "KanbanFlow application boundary" {
 component "React / TypeScript frontend\nNavigation, boards, task interaction" as Frontend #174A43
 component "Laravel backend\nSessions, authorization, validation" as Backend #40345C
}
database "MySQL\nPersistent application records" as Database #174A43
cloud "GitHub and GitHub Actions\nSource history and automated checks" as GitHub
Users --> Frontend : browser interaction
Frontend --> Backend : HTTP requests and responses\nsession cookies and CSRF
Backend --> Database : authorized reads and writes
Maintainer --> GitHub : changes and review
GitHub ..> Backend : development checks
Operator ..> Frontend : runtime configuration and assets
Operator ..> Backend : service and environment operation
Operator ..> Database : availability and recovery
note bottom of GitHub
Development infrastructure.
No automatic deployment is implied.
end note
note bottom of Frontend
Theme preference is browser-local.
end note
@enduml
```
# Assumptions and Constraints

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

This document defines the conditions KanbanFlow depends on and the boundaries that affect its design, verification, and operation. Assumptions require confirmation in the target environment; constraints describe current implementation or explicit scope boundaries. Proposed operational targets are not service guarantees.

## User and collaboration assumptions

| ID | Assumption | Validation or consequence |
| --- | --- | --- |
| A-01 | Users have a modern browser, network access, and cookies enabled. | Verify sign-in and core journeys in the supported target browsers; no browser compatibility matrix has been established. |
| A-02 | Users organize work through workspaces, projects, boards, columns, and tasks. | Validate the workspace-to-task journey with representative users. |
| A-03 | Workspace owners make membership decisions. | All membership mutations are owner-only under DEC-003; retain denied-manager regression checks. |
| A-04 | Operators provide reachable application services and a configured database. | Verify runtime connectivity and environment configuration before use. |
| A-05 | Users need visible task state and ownership. | Treat productivity benefits as hypotheses until supported by user observations. |

## Technical constraints

| Area | Current constraint and evidence |
| --- | --- |
| Backend | Laravel with Sanctum session authentication. The [Composer manifest](../../../../../backend/composer.json) declares PHP ^8.3 and Laravel ^13.8; exact installed requirements also depend on the lockfile. |
| Frontend | React, TypeScript, Vite, and Tailwind; [package.json](../../../../../frontend/package.json) defines dependency ranges and lint/build commands. |
| Verified CI runtime | [CI](../../../../../.github/workflows/ci.yml) uses PHP 8.4 and Node.js 24. These are the configured CI versions, not an independently established universal minimum. |
| Persistence | Application data uses the configured database; MySQL is the documented local application setup. |
| Authorization | Backend access checks must enforce resource permissions. Hidden buttons alone do not protect resources. |
| Preferences | Theme preference is stored in the browser, rather than synchronized as an account setting across devices. |
| Test database | [PHPUnit configuration](../../../../../backend/phpunit.xml) uses in-memory SQLite. MySQL contention requires separate verification. |

Use lockfiles for reproducible dependency installation. A successful build does not prove browser usability, production capacity, or database concurrency correctness.

## Authentication and configuration dependencies

The frontend URL, backend URL, stateful origins, cookie settings, and CSRF flow must agree. Mixing hostnames can break session behavior even when both services respond.

For the documented local setup:

| Setting | Local example |
| --- | --- |
| APP_URL | http://localhost:8000 |
| VITE_API_URL | http://localhost:8000 |
| FRONTEND_URL | http://localhost:5173 |
| SANCTUM_STATEFUL_DOMAINS | localhost:5173,localhost:8000 |

These examples are for local development. Production values must match the deployed domains and transport. Review [Sanctum configuration](../../../../../backend/config/sanctum.php), [session configuration](../../../../../backend/config/session.php), and the [setup guide](../../../../../README.md). Clear stale configuration and restart services after relevant environment changes. Keep secrets and real environment files out of documentation and commits.

## Data and workflow constraints

- Saved changes depend on successful backend requests and database availability.
- Task movements must preserve valid ordering and respect applicable WIP limits.
- Failed optimistic UI updates must recover to the server's accepted state.
- Concurrent users can affect ordering and task state; changes at these boundaries require relevant regression and contention checks.
- A code rollback does not automatically reverse database changes or restore deleted data.

These are behavioral requirements and verification boundaries. They do not imply that every scenario has been freshly tested for every commit.

## Product scope boundaries

Offline editing, a guaranteed real-time synchronization service, billing, payroll, and third-party task synchronization are outside the current working definition. Current notification documentation describes database notifications, without promising email or SMS delivery.

See the [scope boundary](scope-boundary-diagram.md) before proposing additions. New integrations require explicit requirements for data, permissions, errors, and operational dependencies.

## Operational constraints and open decisions

| Topic | Current position | Decision or evidence needed |
| --- | --- | --- |
| Availability and capacity | No numerical uptime, throughput, or response-time commitment is established. | Agree targets and measure them in the intended environment. |
| Backup and recovery | A source release is not a data backup. | Define backup ownership, retention, restore steps, and a verified restore exercise. |
| Deployment | CI runs checks; it does not establish a production deployment. | Confirm hosting, environment, deployment authorization, and smoke checks. |
| Browser support | Modern browser use is assumed; no full compatibility matrix is recorded here. | Select and verify supported browsers and assistive interaction. |
| Membership permissions | Membership mutations are owner-only under DEC-003/PB-001. | Preserve backend enforcement and direct/indirect regression coverage. |

Only owners can mutate membership under the implemented rule. Track its decision in the [decision register](../Project-Management/decision-register.md).

## Validation and maintenance

For each affected change, identify the exact commit and environment, run relevant tests, and document unverified boundaries. Browser journeys should cover authentication, saved state, themes, keyboard use, and narrow layouts when affected. Database contention checks should use an isolated database.

Review this document when dependency/runtime requirements, deployment topology, authentication configuration, browser support, permissions, or scope changes. Historical checks remain historical; use a [verification record](../../../07-Deployment-Release/Release-History/verification-template.md) for fresh release evidence.

## PlantUML diagram

![KanbanFlow assumptions and constraints](diagrams/assumptions-and-constraints.png)

[Editable source](diagrams/assumptions-and-constraints.puml)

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

title KanbanFlow Assumptions and Constraints
left to right direction
actor "Workspace user" as User
rectangle "Modern browser\nNetwork access and cookies" as Browser #40345C
rectangle "React frontend\nLocal theme preference" as Frontend #1D4060
rectangle "Session boundary\nOrigins, cookies, CSRF" as Session #40345C
rectangle "Laravel backend\nAuthorization and validation" as Backend #1D4060
database "MySQL\nPersistent work data" as Database #174A43
rectangle "Operator decisions\nHosting, backups, capacity" as Ops #1D4060
User --> Browser
Browser --> Frontend
Frontend --> Session
Session --> Backend
Backend --> Database
Ops ..> Session : configure
Ops ..> Database : protect and recover
note bottom of Backend
Membership mutations are owner-only.
SQLite tests do not prove MySQL contention.
end note
@enduml
```
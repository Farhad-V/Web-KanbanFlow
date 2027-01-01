# KanbanFlow Development Workflow

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Prepare the local checkout

Inspect branch, remote, working-tree changes, and applicable repository instructions before editing. Preserve existing work and identify the exact requirement and affected paths. Use a focused branch for a new application change when appropriate; inspect its base before integrating. Do not reset or discard unrelated changes to obtain a clean tree.

Use the project [README](../../../../README.md) for setup. Install backend dependencies from `backend/composer.lock` with `composer install` and frontend dependencies from `frontend/package-lock.json` with `npm ci`. Inspect scripts before running setup: the backend Composer setup script generates an application key and runs migrations, so it is not a harmless verification command for an existing environment.

## Configure and run

Keep `.env` and credentials local. The backend example uses MySQL, `http://localhost:8000`, a frontend at `http://localhost:5173`, and stateful SPA domains. Align the actual frontend API URL, backend URL, CORS, session, and Sanctum settings; use a consistent host rather than mixing `localhost` and `127.0.0.1` unintentionally. These are example settings, not a production prescription.

Start the backend and frontend using their documented commands. Confirm API reachability and an authenticated journey before diagnosing a UI failure as a credential problem. Never publish actual local account passwords in development notes.

## Develop in small steps

1. Define acceptance cases and reproduce the relevant behavior.
2. Inspect the actual caller, authority checks, data contract, and consuming views.
3. Implement the smallest coherent change with meaningful regression coverage.
4. Check normal, denied, invalid, stale, and failed paths as relevant.
5. Update affected documentation and inspect the complete diff.

## Establish the task and baseline

Record the requirement/backlog reference, intended actor, trigger, expected result, affected journeys, and exclusions. Inspect current source instead of assuming a design proposal is implemented. Consult [implementation status](implementation-status.md), [request contracts](../../04-System-Design/Reference/route-and-request-contracts.md), and [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md) for known boundaries.

Identify the starting commit, intended branch/remote, and existing staged, unstaged, or untracked work. A clean checkout is not required to begin a scoped task, but unrelated changes must stay identifiable and preserved. If remote integration or conflicts alter behavior, recheck the affected candidate before delivery.

## First setup versus existing installation

| Situation | Appropriate preparation |
| --- | --- |
| New isolated installation | Follow the project setup guide, create local environment files, provision an isolated database, and review key generation/migrations before execution. |
| Existing working installation | Preserve its key, credentials, data, and local settings; apply only required dependency/configuration/migration changes. |
| Test environment | Inspect PHPUnit settings and confirm isolation; do not point destructive fixture/reset operations at shared data. |
| Runtime mismatch | Inspect actual PHP/Node executables, extensions, and lockfile platform/engine requirements; correct the mismatch rather than bypassing checks. |

Use [dependency baseline](dependency-baseline.md) for declared and locked versions. Commands run from `backend/` and `frontend/` affect different package contexts; backend framework tooling is not the application frontend.

## Local application checks

Run `php artisan serve` from `backend/` and `npm run dev` from `frontend/` for the documented local development pattern, with the configured database available. Use actual URLs printed by the tools and align environment settings if a default port is unavailable. Do not assume an existing service uses the intended checkout merely because its port responds.

Confirm the frontend calls the expected API, complete a real authenticated journey, and verify one accepted data change after refresh using isolated fixtures. Local development servers and frontend preview are not a production deployment procedure. Keep service logs and browser diagnostics safe for sharing.

## Trace the change before editing

| Change | Sources and behavior to inspect |
| --- | --- |
| API behavior | Route, nested ancestry, invoked controller/policy, validation, response shape, and client consumers. |
| Ordering/WIP | Movement endpoint, transactions/locks, source/destination, stale state, active versus completed tasks, and failed optimistic recovery. |
| Shared UI | Component consumers, labels, pending/error states, keyboard/focus, supported themes, and layout. |
| Membership/visibility | Direct and indirect server paths plus downstream lists, analytics, activity, and comments. |
| Schema/dependencies | Existing records, runtime/lockfile compatibility, migration consequences, and recovery baseline. |

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. Do not silently choose a policy through a local fix or infer server enforcement from hidden UI actions.

## Failure diagnosis

| Symptom | Investigate before changing code |
| --- | --- |
| Login failure | API response, actual origin, CSRF/cookies, session settings, database reachability, and credential validation. |
| Client cannot reach API | Build-time API URL, process/port, host consistency, CORS, and transport errors. |
| Missing or forbidden resource | Current membership/role, private visibility, nested identity, and soft-delete state. |
| Failed move or stale UI | Conflict/validation response, persisted state, cache recovery, and current source/destination. |
| Install/build failure | Actual tool versions, lockfile consistency, platform requirements, and relevant error output. |

Record reproducible steps and distinguish observed causes from hypotheses. Preserve original failure evidence and verify the corrected candidate. Avoid password resets, broad permission changes, or destructive database resets as an unsupported diagnosis shortcut.

## Evidence and handoff

Use [verification records](../../06-Testing/Reference/verification-record-template.md) to capture the candidate, commands/scenarios, environment, expected/actual results, failures, and Not run boundaries. Start with targeted relevant checks, then complete the required suites/static/build checks. Broaden testing when changed behavior or unresolved risk warrants it.

Inspect the final staged diff and documentation links/diagrams before committing. Use [change delivery](change-delivery.md) for publication and local/remote identity checks. Record remaining work and how to reproduce any unresolved issue so another developer can continue without guessing. Runtime deployment and data recovery follow their separately assessed [deployment procedures](../../07-Deployment-Release/README.md).

## Verification commands and limits

| Working directory | Command | What it checks |
| --- | --- | --- |
| `backend/` | `php artisan test` | Existing backend unit/feature suites in the configured test environment. |
| `frontend/` | `npm run lint` | ESLint rules. |
| `frontend/` | `npm run build` | TypeScript project build and Vite production bundle. |
| Repository root | `git diff --check` | Whitespace and patch formatting. |

Backend PHPUnit configuration uses in-memory SQLite and test-specific services. Passing it does not prove MySQL locking or concurrency behavior. Frontend lint/build do not prove browser behavior or accessibility; the frontend manifest currently has no automated test script. For UI changes perform affected browser journeys, themes, keyboard/focus, and failure checks using [UI guidance](../../04-System-Design/Reference/ui-and-accessibility-design.md).

Record actual commands, candidate commit, environment, results, and remaining gaps. Do not turn historical README claims or configured CI jobs into fresh passing evidence. Deliver through [change delivery](change-delivery.md).

## PlantUML diagram

[View KanbanFlow development workflow](../Diagrams/development-workflow.png) · [Inline figure in numbered deliverable](../01-%28BFD%29-Backend-Foundation-and-Data.md)

[Editable PlantUML source](../Diagrams/development-workflow.puml)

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

title KanbanFlow Local Development and Verification Workflow
start
:Define task, acceptance cases, and source baseline; <<#174A43>>
:Inspect checkout and preserve unrelated work; <<#1D4060>>
:Prepare assessed runtime, locked dependencies, and isolated data; <<#174A43>>
:Align local URLs, sessions, and actual service identity; <<#40345C>>
:Trace affected client, API authority, and persistence; <<#174A43>>
:Implement scoped behavior and relevant regression coverage; <<#1D4060>>
:Run appropriate checks and observe affected journeys; <<#1D4060>>
if (Material check fails?) then (yes)
 :Capture reproduction and diagnose actual cause; <<#1D4060>>
 :Correct scoped issue and recheck candidate; <<#1D4060>>
else (no)
 :Record demonstrated acceptance and evidence limits; <<#174A43>>
endif
:Review final diff and update source-linked documentation; <<#1D4060>>
:Hand off candidate and remaining issues for authorized delivery; <<#1D4060>>
stop
@enduml
```

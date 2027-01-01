# KanbanFlow Repository Layout

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Scope and design

`frontend/` contains the React application, with route pages in `src/pages`, shared components in `src/components`, feature code in `src/features`, and API configuration in `src/api`. `backend/` contains Laravel routes, controllers, policies, models, migrations, and tests.

`docs/` organizes project definition, project management, releases, sprints, and SDLC guidance. Each design topic links a PlantUML source and rendered PNG in this directory's `diagrams/` folder.

Keep runtime secrets outside tracked source and avoid committing generated dependency/build directories unnecessarily. Consult existing scripts and lockfiles for verification commands; repository layout alone does not establish deployment topology.

## Top-level map

```text
Web-KanbanFlow/
├── .github/workflows/ci.yml
├── backend/
│   ├── app/{Http,Models,Notifications,Policies,Providers,Services}/
│   ├── bootstrap/ and config/
│   ├── database/{migrations,factories,seeders}/
│   ├── routes/, public/, resources/, storage/
│   ├── tests/{Feature,Unit}/ and phpunit.xml
│   └── artisan, composer.json, composer.lock, .env.example
├── frontend/
│   ├── src/{api,assets,components,features,pages}/
│   ├── public/, index.html
│   └── package.json, package-lock.json, TypeScript/Vite/ESLint config
├── docs/{Project-Definition,Project-Management,Releases,Sprints,SDLC}/
├── docker/
└── README.md, CHANGELOG.md, .gitignore
```

This is a selected source map, not every tracked or local file. `docker/` exists in the inspected checkout without listed assets; its presence does not establish a working container deployment. Locally installed dependencies, build outputs, and environment files may appear in directory listings without being tracked.

## Frontend responsibilities

| Path relative to frontend | Responsibility |
| --- | --- |
| `src/main.tsx` | Mount application; compose router, query, and theme providers |
| `src/App.tsx` | Lazy route pages, shell, error boundary, Suspense, and guest/protected navigation |
| `src/pages/` | Home/auth/dashboard and workspace/project/board route journeys |
| `src/components/auth/` | Guest/session navigation guards |
| `src/components/layout/`, `theme/`, `ui/` | Shared shell, appearance, controls, and feedback |
| `src/features/auth/` | Authentication helpers, types, and error messaging |
| `src/features/workspaces`, `projects`, `boards`, `columns`, `tasks`, `notifications` | Feature APIs/types and interaction components |
| `src/api/client.ts` | Configured Axios JSON/session/XSRF boundary |
| `src/index.css`, assets/public | Shared style/assets and served static content; no file-upload feature inferred |
| `package.json`, lockfile, config files | Declared scripts/dependencies and build/lint configuration |

The top-level React application is `frontend/`. Laravel also contains its own resources/package/Vite files; do not assume that installing/building the backend package produces the standalone React application.

## Backend responsibilities

| Path relative to backend | Responsibility |
| --- | --- |
| `routes/web.php` | Registration/login/logout session entry points |
| `routes/api.php` | Public health and authenticated resource/secondary API routes |
| `app/Http/Controllers/` | Auth and API endpoint behavior, ancestry, authorization invocation, validation, persistence, and responses |
| `app/Policies/`, relevant model scopes | Resource authority and visibility; inspect actual controller invocation |
| `app/Models/` | Relationships, casts, soft deletion, and model persistence |
| `app/Services/ActivityLogger.php` | Workspace-scoped activity recording where invoked |
| `app/Notifications/` | Assignment notification behavior; not proof of email or streaming |
| `app/Providers/`, `bootstrap/`, `config/` | Service/middleware composition, login limiter, runtime configuration |
| `database/migrations/` | Physical schema, keys, indexes, and delete actions |
| `database/factories/`, `seeders/` | Test/demo data construction; inspect selected environment before use |
| `tests/Feature/`, `tests/Unit/`, `phpunit.xml` | Automated test source and test configuration |
| `storage/`, `bootstrap/cache/` | Runtime outputs/state; not source-of-truth feature documentation |

Domain rules currently live in selected controller/model paths; do not assume a separate service exists for every feature because `Services/` exists. A policy method or migration table alone does not prove an exposed capability.

## Documentation map

| Area | Purpose |
| --- | --- |
| [Project Definition](../../01-Project-Planning/Reference/Project-Definition/README.md) | Problem, goals, scope, stakeholders, constraints, and success criteria |
| [Project Management](../../01-Project-Planning/Reference/Project-Management/README.md) | Backlog, decisions, roadmap, traceability, and milestone records |
| [Releases](../../07-Deployment-Release/Release-History/README.md) | Historical versions, release/verification templates, upgrade/rollback guidance |
| [Sprints](../../05-Implementation/Reference/Sprints/README.md) | Planning, ready/done, progress, review, retrospective, and metrics guidance |
| [SDLC](../../README.md) | Planning through maintenance lifecycle documents |
| [Design catalog](../README.md) | UI/API/data/authority/operational design topics and diagram previews |
| [Diagram guide](../../../diagram-guide.md) | Source/embedded-block/preview consistency and rendering conventions |

Milestone records reside under `docs/SDLC/01-Project-Planning/Reference/Project-Management/Milestones/`. PlantUML sources and PNG previews belong in the relevant area's `diagrams/` folder. Documentation filenames retained for resume interactions describe KanbanFlow resources, not a CV feature.

## Locating a change

| Task | Start with | Continue through |
| --- | --- | --- |
| Form or page behavior | Route page and feature component | Types/API helper, endpoint, acceptance evidence |
| Session/login failure | Client/auth helpers and guards | Web routes, auth controller, middleware/configuration |
| Permission/privacy issue | Selected API endpoint and ancestry | Invoked policy/visibility scope, secondary responses, negative checks |
| Task order/WIP/move | Task/column feature interaction and controller | Transaction/lock/domain paths and final persisted state |
| Schema/lifecycle change | Migration and model | Existing rows, controller behavior, backup/recovery, compatibility |
| Theme/accessibility | Theme/shared UI and consuming views | Representative browser/keyboard/layout checks |
| Release claim | Version record/CHANGELOG | Exact tag/commit and its historical checks; later candidates need fresh evidence |

Use paths and source evidence to bound the change; avoid modifying unrelated files merely because they share a directory. Preserve the DEC-003/PB-001 owner-only outcome and direct/indirect regression evidence.

## Verification entry points

| Working directory | Existing command/config | Meaning and limit |
| --- | --- | --- |
| `frontend/` | `npm run lint` | ESLint source checks; not browser behavior/accessibility validation |
| `frontend/` | `npm run build` | TypeScript build plus Vite bundle; not proof of API/runtime correctness |
| `frontend/` | `npm run dev`, `npm run preview` | Development or built-output preview; not production deployment evidence |
| `backend/` | `php artisan test`, `composer test` | Automated backend checks; composer test includes config clear before tests |
| Root | `.github/workflows/ci.yml` | Backend test and frontend lint/build jobs on main push/PR; inspected config uses PHP 8.4/SQLite extensions and Node 24 |

Dependency lockfiles describe resolved inputs; manifests and CI configuration define current constraints/checks. Do not claim all runtime versions are supported from a single CI environment. SQLite checks do not establish MySQL contention. This documentation update runs link/diagram/format checks, not the application test suite or a deployment.

## Tracked source and local output

The root ignore rules exclude environment files except `.env.example`, backend vendor/node_modules/runtime logs/cache/session/view outputs, frontend node_modules/dist/Vite cache, and common editor/log files. Never treat `.env.example` as a secret-free guarantee without reviewing its content; do not commit real credentials or private test evidence.

Generated PlantUML PNGs are intentional documentation previews alongside editable sources. Build bundles and installed dependencies serve a different purpose. An ignore rule does not remove a file already tracked, so inspect actual staged changes before publication.

Do not move directories or rename interfaces as part of documenting the layout. Any later reorganization must update imports, routes/scripts, configuration, documentation links, and relevant checks. A local folder layout does not establish server document roots or deployment topology.

## Maintenance and handoff

Update this map when responsibility boundaries or authoritative paths change. Pair it with [component dependencies](component-diagram.md), [system architecture](system-architecture-diagram.md), [request contracts](route-and-request-contracts.md), and [documentation traceability](../../01-Project-Planning/Reference/Project-Management/documentation-traceability.md).

For a handoff, record candidate commit, branch/status, affected paths, checks actually run, unresolved issues, and next scoped action. Historical release counts and diagram rendering are not substitute evidence for a new application change.

## Review and evidence

Record the candidate commit, actor, environment, affected source paths, proposed change, observed checks, and remaining questions. Link implementation and acceptance evidence; keep untested behavior explicit. This document adds no application feature or newly executed security/behavior test.

## Related guidance

- [Design catalog](../README.md)
- [Requirements](../../02-Requirements-Engineering/README.md)
- [Analysis](../../03-System-Analysis/README.md)
- [Decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md)
- [Verification record](../../07-Deployment-Release/Release-History/verification-template.md)
- [Diagram guide](../../../diagram-guide.md)

## PlantUML diagram

[View Repository Layout](../Diagrams/repository-layout.png) · [Inline figure in numbered deliverable](../../05-Implementation/03-%28UIF%29-UI-Foundation.md)

[Editable PlantUML source](../Diagrams/repository-layout.puml)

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

title KanbanFlow Repository Responsibility Map
rectangle "Web-KanbanFlow" as Root #1D4060
package "frontend/" as Front {
 rectangle "src/pages and App composition" as Pages #1D4060
 rectangle "src/features" as Features #1D4060
 rectangle "src/components and src/api" as Shared #1D4060
 rectangle "Scripts / Lockfile / Build config" as FrontConfig #1D4060
}
package "backend/" as Back {
 rectangle "routes and app/Http" as Routes #1D4060
 rectangle "Policies / Models / Services / Notifications" as Domain #1D4060
 rectangle "database and tests" as DataTests #174A43
 rectangle "bootstrap / config / manifests" as BackConfig #1D4060
}
rectangle "docs/ - lifecycle, decisions, releases, diagrams" as Docs #1D4060
rectangle ".github/workflows/ci.yml" as CI #1D4060
rectangle "README / CHANGELOG / ignore rules" as Meta #1D4060
Root --> Front
Root --> Back
Root --> Docs
Root --> CI
Root --> Meta
CI ..> FrontConfig : frontend lint/build
CI ..> DataTests : backend tests
note bottom of Root : Source map; not a deployment topology.
@enduml
```

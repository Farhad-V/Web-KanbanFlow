# High-Level Design (HLD)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** source at `b1e53e6374622572c3009f4534f10ee61318c069`, 1 January 2027. This is a description of the existing local/full-stack application and its boundaries; a target production host and operational deployment have not been established by this document.

## Design objectives and scope

KanbanFlow supports a workspace-based collaboration model: authenticated users navigate workspaces, projects and boards; permitted users create and reorder columns and tasks; authorized participants collaborate through comments, assignment notices, analytics and activity. The architecture must preserve isolation between workspaces and private boards, avoid lost ordering updates, and keep the distinction between completed and active tasks in WIP accounting. The system should remain understandable and deployable without introducing independent microservices or unverified integrations.

| Architectural driver | Structural decision | Acceptance evidence |
|---|---|---|
| Prevent cross-workspace access | Laravel middleware, explicit ancestry checks, policies and scoped Eloquent queries | Direct negative API tests, private-board visibility tests |
| Consistent workflow state | Relational hierarchy and transaction boundaries for ordered resources | Persisted positions, move and WIP rejection tests, isolated MySQL contention |
| Clear browser interaction | React feature modules, typed API functions and TanStack Query cache invalidation | Frontend tests, protected browser journeys |
| Authentication without client token handling | First-party Laravel web session, Sanctum stateful API, CSRF cookie | Session creation/regeneration/logout and credentialed client tests |
| Maintainable presentation | Shared shell, semantic CSS tokens, dialogs and route guards | Lint/build and source inspection; accessibility is separately verified |
| Reproducible change delivery | Composer/npm lockfiles, migration history and CI workflows | Exact candidate job and dependency evidence |

## System context and architectural components

The application is a separated full-stack modular monolith, not a distributed microservice system. The browser renders the React application; HTTP requests reach the Laravel backend; Eloquent maps relational records to MySQL. SQLite is the CI test database and must not be presented as production proof of MySQL concurrency. The static interactive prototype is a different browser-only artifact with sample records: it does not call the Laravel API, authenticate users, or persist real workspace data.

| Component | Source location | Responsibilities and interface |
|---|---|---|
| Browser application | `frontend/src/main.tsx`, `App.tsx`, `pages/` | React Router navigation, route protection, screen composition and query provider |
| Shared presentation infrastructure | `components/layout/`, `components/auth/`, `components/ui/`, `components/theme/` | Shell, session states, dialogs, icons, theme preference; no authorization authority |
| Feature modules | `frontend/src/features/` | Feature-specific API calls, types, forms, lists, mutation and loading states |
| HTTP client | `frontend/src/api/client.ts` | Configured API origin, JSON, credentialed requests and XSRF header |
| Request boundary | `backend/routes/web.php`, `routes/api.php`, `bootstrap/app.php` | Web-session lifecycle, stateful Sanctum, API routing, JSON error rendering |
| Domain request processing | `app/Http/Controllers/Api/` | Resource CRUD, validation, explicit nested ancestry, reorder and transaction operations |
| Access control | `app/Policies/`, `app/Models/Board.php` | Workspace ownership, role checks and visibility filtering; enforced independently of UI |
| Data and collaboration | `app/Models/`, `database/migrations/`, `app/Services/ActivityLogger.php` | Relationships, persistence constraints, ordered resources, activity records and notifications |
| Verification | `backend/tests/`, `frontend/tests/`, `frontend/browser-qa/` | Isolated backend, frontend and browser checks, not a production monitoring system |

The component view should show the dependency direction clearly: browser feature modules → HTTP client → Laravel routes/middleware/controllers → policies/models → relational database. It must not imply a separate API gateway, independent deployment unit for each controller, a message broker, or external identity provider.

![Formal UML component structure](Diagrams/uml-component.svg)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Diagrams/uml-component.puml).

## Execution environments and deployment boundary

The documented local configuration uses a Vite frontend at `http://localhost:5173`, an application server at `http://localhost:8000`, and MySQL. The browser reaches the configured API origin through Axios. For local setup, use the same host spelling in the frontend URL, backend URL and Sanctum stateful domains. Mismatching `127.0.0.1` and `localhost` can break cookie/session behavior. Server configuration and database credentials are not embedded into the static bundle.

The local deployment view has three logical execution environments: browser, PHP application runtime, and database server. Development Vite serves frontend assets; production would instead require an approved static build origin, HTTPS, Laravel runtime configuration and a protected database. Laravel's source and generated build output are artifacts, not running services by themselves. Session and cache use database stores by default in the local environment template; a queue configuration exists but no externally managed queue installation is established by this source.

Production topology is proposed only. An approved target must choose domain/origin relationships, TLS, document root, environment secrets, database access control, backup storage, service supervision, and rollback. Pages hosting serves the prototype only; that is not the application deployment.

![Formal UML local development deployment](Diagrams/uml-deployment.svg)

*Documented local development only; not a claim of production deployment.* [Editable PlantUML source](Diagrams/uml-deployment.puml).

## Security and integrity architecture

The request path starts with current session identity, never an identity supplied by an editable form. Laravel rejects unauthenticated API requests. Each nested endpoint verifies ancestor IDs so unrelated descendants cannot be accessed through a forged parent path. Resource visibility is based on actual workspace membership and board scope. Privileged project/board/task mutations are limited to workspace owner or manager when policy allows; workspace activity is viewable by members, with task-subject activity filtered to visible tasks for those without manageProjects authority; changing workspace membership is owner-only. Comment mutation is separately checked by author and owner rules. Client controls mirror permissions for usability but cannot grant them.

Sensitive items are server configuration, database records, session cookies, CSRF values and user passwords. Passwords are hashed server-side; authenticated responses use web sessions; session identifiers regenerate on successful login or registration. Logout invalidates the session and regenerates the token. The frontend stores theme preference, not a replacement credential, in browser storage. Preventing secret disclosure, secure cookie flags on production, origin allowlisting and retention must be reviewed on the approved target.

Resource ordering is persisted rather than inferred from drag coordinates. Board/column moves lock the relevant parent/siblings, and task movement locks involved columns in deterministic identifier order and the task row. A stale parent condition can return conflict. Active tasks are those with no completion timestamp; a completed task does not consume WIP capacity. These behaviors form part of the domain boundary, not just the UI.

## Design alternatives and trade-offs

| Alternative | Selected approach and rationale | Remaining trade-off |
|---|---|---|
| Server-rendered full-page forms vs SPA | React/TypeScript supports interaction, drag state and reusable UI; Laravel remains API authority | More care required for cross-origin credentials, cache and build |
| JWT in browser storage vs cookie session | Existing Sanctum stateful session and CSRF contract; no persistent bearer token workflow in SPA | Origin, cookie and CSRF setup must be correct |
| Schemaless nested document vs relational rows | MySQL hierarchy, FK constraints, indexed position and membership enforce physical structure | Reorder transactions and serialized access are necessary |
| Independent microservices vs application modules | One Laravel application with explicit resource controllers, policies and models | Scale planning must be validated on measured target rather than presumed |
| Purely local drag ordering vs authoritative moves | Dedicated move endpoints; mutation recovery followed by refetch | Network or validation errors require visible recovery, not false success |

These are current engineering interpretations of the implemented design. The recorded decision register retains historical decisions: DEC-002 covers browser-local appearance and DEC-003/PB-001 establishes owner-only membership manipulation. No new architecture decision is represented as previously approved.

## Quality gates and design change control

A change affecting an endpoint, role, WIP invariant, data relationship or state transition must update its requirements and acceptance mapping, implementation, affected diagram and tests together. Inspect route definitions and migration constraints against the low-level design before adding a new flow. Before a production claim, verify target-specific deployment and recovery separately. Known risks include stale concurrent moves, private-board information leakage, cross-origin session setup, slow board queries or oversized data sets, and mismatched source versus preview. Measure actual target behavior before introducing performance thresholds or architectural scale claims.

## Source and verification references

- [Software design description](Reference/Evidence-Summaries/01-Architecture/SDD.md) · [Component design](Reference/component-diagram.md) · [System context](Reference/system-architecture-diagram.md)
- [Technology choices](Reference/technology-choices.md) · [Decision register](../01-Project-Planning/Reference/Project-Management/decision-register.md) · [Low-level design](02-%28LLD%29-Low-Level-Design.md)
- [API routes](../../../backend/routes/api.php) · [Browser composition](../../../frontend/src/App.tsx) · [Local setup](../07-Deployment-Release/Reference/local-setup.md)
- [Exact historical candidate evidence](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** source-grounded current design. Historical diagrams remain available as evidence; titles and source model semantics, not legacy filenames, determine their relevance.

# Low-Level Design (LLD)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** `b1e53e6374622572c3009f4534f10ee61318c069` (source inspection, 1 January 2027). This specifies existing implementation contracts; it is not an applied database dump or production security approval. Route behavior is governed by controllers, policies and models, not the static prototype.

## Authentication and authorization request contract

The browser calls `GET /sanctum/csrf-cookie` before `POST /register`, `POST /login` or `POST /logout`. Axios is configured with `withCredentials`, `withXSRFToken`, `XSRF-TOKEN` and `X-XSRF-TOKEN`; the Laravel bootstrap includes stateful API middleware. Registration validates required name (≤255 characters), unique lowercase email (≤255), and confirmed password of at least eight characters. Login validates email/password and optional remember flag. The login limiter caps attempts at five per minute per lowercased email/IP pair and thirty per minute per IP. Successful login and registration regenerate the session; logout invalidates it and regenerates the CSRF token. `GET /api/user` is the authoritative current-user inquiry. Authentication success returns user JSON rather than a browser-local bearer token.

| Actor or condition | Allowed access | Restriction |
|---|---|---|
| Visitor / missing valid session | Public homepage, registration, login and API health | Protected API returns 401; guest-route UI is not a security boundary |
| Workspace owner | Workspace update/delete, member add/change/remove, manage projects and boards and corresponding columns/tasks | Owner cannot be removed or have role changed |
| Manager member | Manage projects; visible board and allowed board/task mutations; task activity available across workspace under manageProjects | Cannot add/remove/change workspace membership or edit/delete workspace |
| Member / viewer | View workspace resources within visibility scope; comment routes use board-view and comment ownership/controller checks | Cannot mutate project/board/column/task resources through manager endpoints |
| Private-board access | Workspace members if creator, owner, or manager; workspace-visibility boards to members | Non-member or unauthorized private board access denied; visibility enforced in collections and direct endpoints |
| Comment author | Update authored comment; deletion allowed by author or workspace owner subject to board visibility check | Other user cannot modify it; manager alone is not blanket deletion authority |

Current policies: WorkspacePolicy, ProjectPolicy, BoardPolicy, TaskCommentPolicy. Controllers verify resource ancestry at every level; a valid child ID on a different parent path fails with 404. Membership writes use owner-only policy (DEC-003/PB-001), not a mutable client role flag.

![Session and resource authorization sequence](Diagrams/authentication-and-authorization.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Diagrams/authentication-and-authorization.puml).

## REST interface inventory

Notation below: `W = /api/workspaces/{workspace}`; `P = W/projects/{project}`; `B = P/boards/{board}`; `C = B/columns/{column}`; `T = C/tasks/{task}`. Collection CRUD uses GET (list), POST (create); item supports GET, PATCH/PUT, DELETE via Laravel apiResource. Dedicated ordering operations use PATCH. All listed resource endpoints require `auth:sanctum`; `GET /api/health` is public. Read/write policies apply independently of path shape.

| Route family | Write authorization and significant fields |
|---|---|
| `/api/workspaces`, W | Authenticated create; owner-only update/delete. Name required on create ≤255; description nullable; visibility private/public; generated unique slug and owner membership |
| `W/members`, `W/members/{user}` | GET workspace members; owner-only POST existing user email and role manager/member/viewer; PATCH role; DELETE existing member, never owner |
| `W/projects`, P | Owner/manager mutation; name ≤255, optional description, status active/completed/archived, nullable dates; due date validation after or equal to start date in request |
| `P/boards`, B | Owner/manager mutation; name ≤255, nullable description, visibility workspace/private. Position prohibited in generic update, PATCH `B/move` requires integer ≥1 |
| `B/columns`, C | Board update/delete policy; name ≤255, nullable WIP limit positive integer. Position prohibited in generic update, PATCH `C/move` requires integer ≥1 |
| `C/tasks`, T | Board update/delete policy; title ≤255; priority low/medium/high/urgent; nullable description, assigned_to, due_date, completed_at. Assignee must belong to workspace; position prohibited in generic PATCH |
| `T/move` | Board update policy; required destination column_id exists and belongs to same board; position integer ≥1; WIP and stale source checks |
| `T/comments`, `T/comments/{comment}` | Board view on all actions; body required string ≤5000; author-only update, author/owner deletion |
| `W/activities` | Workspace view; users without manageProjects see task-subject activity only for visible tasks; optional limit 1–100, action and subject_type ≤100 validated |
| `W/analytics` | Workspace view; optional upcoming_limit/assigned_limit integers 1–50; aggregation on visible data |
| `/api/notifications` | Current-user notification list and metadata, limit and unread_only parameters; GET unread-count; PATCH read-all and /{notification}/read; DELETE /{notification}; ownership lookup, never arbitrary user ID |

Successful create responses generally return 201 and a message/data envelope; reads return data plus any documented metadata. `GET /api/user` returns the user directly, and auth responses use message/user. `GET /api/health` returns status and application name; it is not a database or production readiness probe. Absent authentication →401; denied policy →403; missing or inconsistent ancestry →404; CSRF mismatch may return 419; invalid fields/WIP/assignee or illegal destination →422; stale task location inside a transaction →409. Do not retry mutations blindly. An error must preserve or reload the last authoritative result, never leave an optimistic card as confirmed.

![Task field update sequence](Diagrams/resume-update-sequence-diagram.png)

*Current KanbanFlow task-field update, not a resume feature; retained historical filename does not determine model meaning.* [Editable PlantUML source](Diagrams/resume-update-sequence-diagram.puml).

## Physical data model and relational invariants

The following inventories the implemented migrations. All business entities use auto-increment IDs except UUID notification keys; timestamps are generated by Laravel. The workspace_user pivot has its own ID and a unique workspace/user pair. FK actions listed are migration definitions, not an assurance of a production database applying them.

| Table | Persisted columns (business subset) | Relationships and constraints |
|---|---|---|
| users | name, unique email, nullable email_verified_at, password hash, remember_token | Primary identity; `password` is server-handled and hidden from user serialization |
| workspaces | owner_id, name, slug, description, logo_path, visibility default private, deleted_at | FK owner →users cascade; unique slug; owner, visibility indexes |
| workspace_user | workspace_id, user_id, role default member | Both FK cascade; unique(workspace_id,user_id), role index |
| projects | workspace_id, created_by, name, slug, description, status default active, start_date, due_date, deleted_at | FK workspace/user cascade; unique(workspace_id,slug); index(workspace_id,status) |
| boards | project_id, created_by, name, slug, description, visibility default workspace, position, deleted_at | FK project/user cascade; unique(project_id,slug); index(project_id,position) |
| columns | board_id, name, position, nullable wip_limit, deleted_at | FK board cascade; index(board_id,position) |
| tasks | column_id, created_by, nullable assigned_to, title, description, priority default medium, position, due_date, nullable completed_at, deleted_at | FK column/creator cascade; assignee FK null-on-delete; index(column_id,position), index(assigned_to,due_date) |
| task_comments | task_id, user_id, body, deleted_at | FK task/user cascade; index(task_id,created_at) |
| activity_logs | workspace_id, nullable user_id, action, subject_type, nullable subject_id, subject_name, nullable JSON properties | FK workspace cascade, actor null-on-delete; indexes(workspace_id,created_at), (subject_type,subject_id) |
| notifications | UUID id, type, notifiable_type/notifiable_id, serialized data, nullable read_at | Polymorphic recipient reference (not an actual users FK); morph index |
| personal_access_tokens | tokenable_type/id, name, unique token, abilities, last_used_at, expires_at | Sanctum migration support, polymorphic tokenable reference; SPA does not use a stored bearer token |

The framework migrations also include password_reset_tokens, sessions, cache, cache_locks, jobs, job_batches and failed_jobs. Their presence does not establish a password-reset UI, asynchronous external notification service, or running queue. Business records with `deleted_at` use soft deletion; a cascade instruction is relevant to physical FK deletion, not a promise that a soft-deleted parent physically deletes descendants or an administrative restore interface exists. The ERD must distinguish nullable actor/assignee references and polymorphic identifiers from FK constraints. Positions are indexed, not uniquely constrained by the schema; application ordering transactions maintain their consistency.

![Migration-backed selected core physical ERD](Diagrams/data-model-and-erd.png)

*Actual application tables, selected PK/FK/unique constraints and logical notification association; full key and field details are in the surrounding schema inventory.* [Editable PlantUML source](Diagrams/data-model-and-erd.puml).

## Ordering and WIP transaction design

Board creation/move/deletion serializes against the project row. Column creation/move/update/deletion locks the board row (and affected row/siblings as implemented). Dedicated move operations sort siblings by existing position then ID, remove the moving record, clamp a requested position to the allowable range, insert it and persist contiguous 1-based positions. Creation uses the current maximum position +1 under a lock. Generic update prohibits a position field. This separates reorder from metadata editing.

Task moves verify source ancestry, destination in the same board, and board update permission before mutating. The following steps summarize `TaskController::move`:

1. Validate destination and position; reject cross-board columns.
2. Begin a database transaction, lock both source/destination column rows ordered by ID, then lock the task.
3. Recheck task.column_id against requested source; if it changed after initial validation, respond 409 and roll back.
4. For a same-column move, reorder within that column. For a cross-column move, enforce destination WIP for an active task, update column_id and reorder both affected lists.
5. Refresh task, record the before/after movement in workspace activity within the transaction, commit and return current task with creator/assignee.
6. On validation/conflict failure, leave persistence unchanged; the browser restores previous query cache and invalidates affected queries.

An active task has `completed_at = null`. A nullable WIP limit means unlimited; otherwise creation of an active task, movement into another column and reopening a completed task are checked under the relevant row lock. Completed tasks bypass WIP occupancy. Same-column reorder does not increase active count. A configured limit is an acceptance rule for new active occupancy; it is not a schema-level uniqueness or total task cap. Historical isolated MySQL contention checks directly cover competing requests; SQLite unit/feature tests alone cannot establish database lock behavior.

![Formal UML task move transaction sequence](Diagrams/uml-sequence.svg)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Diagrams/uml-sequence.puml).

## Collaboration, analytics and consistency boundaries

The task controller checks assignment membership, emits task activity and notifies a changed assignee where applicable. Activity is scoped to the workspace and action filters; all viewers must be members, and task-subject activity is filtered for users without manageProjects to visible task IDs (including soft-deleted history). It is not a global administrator audit system. Comment controller verifies the board and comment ancestry; comment body remains user-entered text, updated only by its author and deleted by author or owner. Notifications are queried only via the authenticated user's relation; read state and delete cannot target a different user. Workspace analytics aggregate workspace projects and visible boards/tasks; completion is timestamp-based and upcoming/assigned lists are bounded. Tests must verify private boards do not leak through aggregates, activities or counts.

## Source and verification references

- [API routes](../../../backend/routes/api.php) · [Web routes](../../../backend/routes/web.php) · [TaskController](../../../backend/app/Http/Controllers/Api/TaskController.php) · [Board model](../../../backend/app/Models/Board.php)
- [Physical migrations](../../../backend/database/migrations/) · [Workspace policy](../../../backend/app/Policies/WorkspacePolicy.php) · [Board policy](../../../backend/app/Policies/BoardPolicy.php)
- [API and data design](Reference/Evidence-Summaries/02-Data/API-DATA-DESIGN.md) · [ERD reference](Reference/data-model-and-erd.md) · [Business rules](../03-System-Analysis/Reference/business-rules-catalog.md)
- [Isolated MySQL verification](../06-Testing/Reference/isolated-mysql-verification.md) · [Exact historical candidate evidence](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** source-derived contract. Historical diagram model semantics remain available as evidence; the source migrations determine the physical KanbanFlow schema.

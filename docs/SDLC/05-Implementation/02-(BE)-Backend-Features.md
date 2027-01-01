# Backend Features (BE)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** `b1e53e6374622572c3009f4534f10ee61318c069`. The current controller and policy implementation defines behavior; tests here are mapped to source, not a new local execution.

## Feature implementation inventory

| Feature | Actual implementation | Persistence and verification boundary |
|---|---|---|
| Sign-up, login, logout | RegisteredUserController, AuthenticatedSessionController, stateful middleware, rate limiter | User password hash and database session; SpaAuthenticationTest |
| Workspace CRUD | WorkspaceController and WorkspacePolicy | Generated slug, owner membership and metadata; WorkspaceApiTest |
| Member administration | WorkspaceMemberController and owner-only policy rules | workspace_user pivot with unique pair and protected owner role; WorkspaceMemberApiTest |
| Project CRUD | ProjectController and ProjectPolicy | Scoped slug, status and dates; ProjectApiTest |
| Board CRUD and move | BoardController, BoardPolicy, Board::visibleTo | Workspace/private visibility, parent lock and contiguous sibling ordering; BoardApiTest |
| Column CRUD and move | ColumnController, board policy | WIP configuration, ordered board columns, transactional parent/sibling locks; ColumnApiTest |
| Task CRUD, assignment, move, completion | TaskController, BoardPolicy, Task model, ActivityLogger, task assignment notification | Authorized assignee; active-task WIP; transactional ordering and status; TaskApiTest |
| Task comments | TaskCommentController and TaskCommentPolicy | Task/author relation, body limits and author/owner action boundaries; TaskCommentApiTest |
| Workspace activity | ActivityLogController and ActivityLogger | Workspace view, restricted task-subject visibility for non-managers, scoped data shape; ActivityLogApiTest |
| Workspace analytics | WorkspaceAnalyticsController | Visible projects/boards/task counts and user-relevant lists; WorkspaceAnalyticsApiTest |
| Notifications | NotificationController and assignment notification | Authenticated user's database notification relation; NotificationApiTest |
| Cross-feature regressions | ReviewRegressionTest | Denied direct requests and corrected behavior; independent of UI control visibility |

The application is a collaboration system with a nested hierarchy. It does not implement email invitation delivery, public collaboration links, arbitrary third-party Kanban integrations, real-time distributed collaboration or a universal administrator interface merely because Laravel provides related framework capabilities. Workspace visibility metadata does not grant anonymous access to protected routes. The separate static preview is synthetic and cannot prove backend capabilities.

## Authentication and access-control implementation

Register validates name, lowercase unique email and confirmed password then creates a hashed-password User, logs in, regenerates session and returns 201. Login validates credentials, attempts web authentication and regenerates session; invalid credentials become validation error. Rate limits use both email/IP and IP-only buckets. Logout calls web guard and invalidates session. API health/user remain distinct endpoints: health is public status JSON, current user requires Sanctum.

Workspace create uses a transaction to create the owner and attach owner membership. Workspace metadata update/delete is owner-only. Managers can manage projects/appropriate boards and their child resources. Membership add/update/delete has stricter owner-only authorization, and attempts to remove/change owner are rejected. Add resolves an existing registered user's email and prevents duplicate membership. Board::visibleTo scopes records to workspace membership before applying workspace/private board visibility. Policies prevent private board access through either collections or direct endpoints.

Nested controllers compare each parent foreign key against its route ID (workspace→project→board→column→task→comment). A mismatched ancestor or nonexistent model yields 404 instead of treating a globally valid ID as permission. A user with a valid session but insufficient role receives denial. Feature test cases must include forged IDs, private board filtering, viewer/member unauthorized writes, and manager attempts to mutate membership, not only happy-path UI.

![Resource authorization decision flow](../04-System-Design/Diagrams/authorization-decision-flow.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](../04-System-Design/Diagrams/authorization-decision-flow.puml).

## Task write, ordering and concurrency implementation

Creation, metadata updates, reorder, cross-column move and deletion are separate operations. TaskController validates title, priority, optional dates and assignment; membership check applies to assignee (nullable to unassign). Server sets creator from request user. The normal metadata update prohibits direct position edits.

- **Create:** lock target column, check available capacity for active task, assign max position +1, create task, log activity and notify assignee in transaction.
- **Update:** lock column and task, recheck task's current location; validate reopening against WIP if completed_at changes from non-null to null; update fields, capture before/after state and notify changed assignee where applicable.
- **Move:** reject a destination in another board; deterministic source/destination locks and task lock, then same-column or cross-column ordering. Active cross-column moves check WIP; completed tasks bypass capacity. Persist both affected lists and activity as a single transaction.
- **Delete:** authorize, lock relevant rows, verify still belongs to source column, soft-delete and normalize remaining positions; record activity.

Board and column controllers likewise expose dedicated move endpoints and serialize their ordered children against parent rows. Creation appends behind the current maximum; deletion/reorder compacts positions. Database-level constraints do not guarantee gap-free position values by themselves. This invariant is implemented by application transactions and verified against persisted records. A stale concurrently moved task returns conflict instead of writing its previous location. A failed operation must not leave partial reorder, activity or notification state when the transaction rolls back.

## Comment, analytics, activity and notification implementation

Task comments are available only for visible board/task hierarchy; body is a validated text field up to 5,000 characters. The author may update; the author or workspace owner may delete subject to visibility enforcement and controller rules. Comment soft deletion is not a permanent erase contract.

Task changes emit workspace activity through ActivityLogger with actor, action, subject type/id/name and optional JSON details. Activity list requires workspace view, supports action/subject_type filters and a bounded limit, and filters task-subject records to visible task IDs for users without manageProjects. Owners/managers can view workspace-scoped records. This is not a tamper-proof, external regulatory audit trail. The analytics controller restricts calculations to visible boards and their tasks: summary, workspace projects by statuses, visible tasks by status/priority, upcoming and assigned task lists. A read-only view, private board or archived/completed task must not be counted contrary to the actual query policy. Treat metrics as query-domain counts, not productivity claims.

Notification endpoints find only the current authenticated user's notifications. List/read state, unread-count, mark one/all read and delete use database relations and validated limits. Notification data does not grant access to referenced board/task; opening a target must still pass resource authorization. No external email/push delivery service is established.

## Verification and change handoff

| Risk to regression | Required verification |
|---|---|
| Owner-only membership bypass | Direct API attempts to add/remove/reassign as manager/member/viewer; owner cannot be removed or changed |
| Nested resource spoofing | Use genuine existing descendant under unrelated ancestors; deny and prevent database write |
| Private-board leak | Collection plus direct GET, analytics and activity filters; test another member and unrelated user |
| Invalid WIP or destination | Active create/move/reopen into full lane rejected; completed task not counted; cross-board move rejected |
| Concurrent ordering loss | Competing same/different-column requests on MySQL; inspect persisted order, no duplicate/drop, no partial write |
| Stale mutation | Change source before competing request executes, confirm conflict and no unintended edit |
| Unauthorized comment/notice | Another user cannot edit comment or operate on a notification; owner deletion rule preserved |
| Session handling | Guest API denied, successful registration/login, failed logins/throttle, logout |
| Dependency or contract drift | Update paired frontend type/API, regression tests and relevant SDLC docs; exact candidate CI |

The candidate evidence records successful SQLite tests and real MySQL contention/recovery at a particular SHA; re-execute exact-head verification before merging or releasing behavior changes. For implementation work, use scoped feature branches, minimal controlled diffs and tests for negative behaviors. Do not change production data while checking the implementation.

## Source and verification references

- [API controllers](../../../backend/app/Http/Controllers/Api/) · [Auth controllers](../../../backend/app/Http/Controllers/Auth/) · [Policies](../../../backend/app/Policies/)
- [TaskController](../../../backend/app/Http/Controllers/Api/TaskController.php) · [ActivityLogger](../../../backend/app/Services/ActivityLogger.php) · [Feature tests](../../../backend/tests/Feature/)
- [Implementation status](Reference/implementation-status.md) · [Implementation summary](Reference/Evidence-Summaries/01-Implementation/IMPLEMENTATION-SUMMARY.md)
- [Low-level design](../04-System-Design/02-%28LLD%29-Low-Level-Design.md) · [Exact candidate evidence](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** current source-derived feature implementation. Proposed enhancements require separate requirements and verification.

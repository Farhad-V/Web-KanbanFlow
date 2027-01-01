# Frontend Features (FE)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** committed source `b1e53e6374622572c3009f4534f10ee61318c069`. Feature descriptions refer to real React pages, typed API functions and mutation handling. The offline prototype is not a backend simulation or production service.

## Page and feature work products

| Route / surface | Implemented files | Feature interactions |
|---|---|---|
| Public `/` | HomePage, BoardPreview, AppShell | Product entry, illustrative board preview, login/register navigation |
| `/login`, `/register` | LoginPage, RegisterPage, AuthLayout, PasswordField, auth schemas/API | Validated input, password visibility, pending/error feedback, session transition |
| `/dashboard` | DashboardPage, WorkspaceList, CreateWorkspaceForm | Current user and workspace listing, search and creation, navigation |
| `/workspaces/:workspaceId` | WorkspacePage, ProjectList, CreateProjectForm, WorkspaceMembers, WorkspaceAnalyticsDashboard, WorkspaceActivityFeed | Permitted workspace/project data, project CRUD, owner-only member operations, analytics/activity |
| `.../projects/:projectId` | ProjectPage, BoardList, CreateBoardForm | Visible board metadata, board creation/edit/delete/reordering where authorized |
| `.../boards/:boardId` | BoardPage, ColumnList, CreateColumnForm, TaskList, CreateTaskForm, DraggableTask, TaskComments | Ordered lanes, WIP, task creation/assignment/edit/move/completion/comments, permission-aware controls |
| Protected shell | AppShell and NotificationPanel | Current-user notification indicator, list/read actions, navigation/logout |
| Error/other | GuestRoute, ProtectedRoute, ErrorBoundary, NotFoundPage | Loading session, genuine 401 redirect, connection retry, missing routes |

Actual API data populates workspace/project/board/task information. Scope all resource IDs from the current route; reject invalid route parameters where queries require integers. A user can only act if server policy permits. `useWorkspacePermissions` derives isOwner and canManage from the current user, workspace owner_id and member pivot role; this enables/disables relevant UI but cannot confer permissions. All writes still call Laravel.

## Resource interaction and cache design

Feature-level `api.ts` constructs endpoint URLs in the actual nested hierarchy; e.g. task APIs encode workspace/project/board/column/task IDs. Each feature has typed request inputs and response entities. Forms validate user input, show local and server errors, use pending state and invalidate current collection/detail queries as needed. When a workspace/project/board is edited, stale navigation labels and lists should refresh. Member operations refresh member/workspace state, not just the changed row. Board and column lists use dedicated server move methods rather than editing the position property.

The workspace page presents aggregated summary, upcoming tasks and current-user assigned tasks from the analytics API, alongside visible projects and collaboration views. Activity endpoints require workspace membership and filter task-subject records for users without management authority; member controls and presence of analytics do not imply shared private-board data. Current-user notifications use their dedicated endpoint, unread-count and read/delete operations. Notification target navigation still goes through ordinary protected routes.

## Optimistic task movement and recovery

ColumnList configures dnd-kit PointerSensor and KeyboardSensor with sortable keyboard coordinates. The task move operation accepts source/destination column IDs, task ID and 1-based position. Position is a requested insertion location, not a client authority over persisted state. The operation must correspond to the same board. Relevant lane/task interaction is disabled while necessary mutations are pending to avoid contradictory edits.

1. User initiates drag/keyboard change and drops the task in its intended destination. Client computes desired order and calls typed `moveTask` with the source path, destination column and position.
2. Before network mutation, cancel affected task queries and capture snapshots under `['tasks', workspaceId, projectId, boardId]`.
3. If both collections and the task are available, remove from source, insert into destination or reorder within source, update cached column_id/position using contiguous 1-based positions for immediate presentation.
4. Server independently verifies role, ancestry and active WIP and applies the atomic move, or rejects.
5. On rejection restore every captured snapshot; handle policy 403, session 401, validation and response-specific errors. Rejected moves must not remain as success.
6. On settlement invalidate task collections, workspace analytics and activity to reconcile with server-authoritative state.

Column mutation shares a similar optimistic update/rollback path. Task list editing supports changing permitted metadata including assignee, due date, priority and completion. Reopening an existing completed task is a server-checked capacity transition. Do not assume a lane name (“Done”) automatically completes a task; completion derives from `completed_at`. An active task is one with no completion timestamp. Task comments use separate create/update/delete API calls and invalidate their scoped list. Notifications and activity are server records rather than client-generated success messages.

[Detailed related diagram](../04-System-Design/Diagrams/uml-sequence.svg) · [Canonical inline context](../04-System-Design/02-%28LLD%29-Low-Level-Design.md).

## UX/error acceptance matrix

| Scenario | Expected client result | Evidence route |
|---|---|---|
| Auth pending / 401 / non-401 failure | Loading, login redirect only for 401, retry error for other failures | Protected and guest guard tests, protected browser journeys |
| Member/viewer opens visible board | View allowed; unauthorized manager controls unavailable; server denies direct write | Permission hook and API tests |
| Direct private-board link | Safe denied/not-found state; no hidden task leak | Browser/API negative checks |
| Task priority/assignment/edit/complete | Correct values persisted and reflected on fresh query | Task features and feature API tests |
| Valid reorder / cross-column movement | Immediate visual response followed by persisted order from refetch | ColumnList mutation and MySQL contention evidence |
| Full WIP lane / cross-board or stale move | Human-readable error, snapshot restored and refreshed; no false success | API rejection cases and browser workflow |
| Keyboard/no pointer interaction | Focusable drag controls and alternative editing; dialog Escape/cancel/restoration | dnd-kit sensors, shared Modal and browser QA |
| Collection query failure/empty result | Distinct readable error or empty state with allowed retry/create action | Page/component query states |
| Mobile and theme | Contained horizontal lanes, responsive controls, legible labels, keyboard focus and reduced motion | CSS source, targeted browser checks |
| Logout | Server session invalidated; protected data no longer displayed | Auth API and session regressions |

![Error classification and recovery](../04-System-Design/Diagrams/error-handling-design.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](../04-System-Design/Diagrams/error-handling-design.puml).

## Application versus synthetic prototype

The live [Interactive Prototype](https://farhad-v.github.io/Web-KanbanFlow/) demonstrates the product journey using fictional/sample accounts and records. The actual React pages call the backend; the prototype does not authenticate, access private user records or persist work to MySQL. Do not infer implemented server features from an animated prototype control. The prototype screenshots are illustrative and can be found in its [guide](../../prototype/README.md).

The recorded December 31 exact candidate demonstrates 13 frontend session regression tests, ESLint and TypeScript/Vite production build, and separate isolated browser journeys. Backend tests and MySQL contention checks cover server invariants that client tests cannot. A frontend feature change requires relevant regression of actual frontend/backend interaction plus targeted responsive/accessibility inspection. User research outcomes, production load and all accessibility criteria remain unverified unless separately measured.

## Source and verification references

- [App routes](../../../frontend/src/App.tsx) · [Page inventory](../../../frontend/src/pages/) · [Feature inventory](../../../frontend/src/features/)
- [ColumnList](../../../frontend/src/features/columns/components/ColumnList.tsx) · [Task API](../../../frontend/src/features/tasks/api.ts) · [TaskList](../../../frontend/src/features/tasks/components/TaskList.tsx)
- [NotificationPanel](../../../frontend/src/features/notifications/components/NotificationPanel.tsx) · [Workspace permissions](../../../frontend/src/features/workspaces/useWorkspacePermissions.ts)
- [Implementation status](Reference/implementation-status.md) · [Build and verification](Reference/Evidence-Summaries/02-Verification/BUILD-AND-VERIFICATION.md)
- [Frontend tests](../../../frontend/tests/) · [Browser acceptance suite](../../../frontend/browser-qa/) · [Exact historical candidate evidence](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** current implemented feature inventory with scoped verification evidence; no product changes or unverified deployment claims.

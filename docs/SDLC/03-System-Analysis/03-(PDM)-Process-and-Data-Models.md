# Process and Data Models (PDM)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Logical data flow and hierarchy

A user establishes a session and requests permitted workspace data through the browser. The Laravel API resolves user membership and nested ownership before querying records. Workspace has projects, each project boards, each board ordered columns, each column ordered tasks. Membership links users to a workspace; board visibility narrows eligible data further. Task comments, activity, database assignment notifications and scoped analytics depend on those underlying relations; browser-local appearance stays separate from shared records.

| Flow | Data boundary | Rejection/integrity |
| --- | --- | --- |
| User → session | Credentials and browser session/CSRF | Invalid/expired/unavailable states differ; no unauthorized protected content. |
| Browser → hierarchy API | Resource identifiers and authorized field mutations | Current membership/role + complete route ancestry; no cross-workspace substitution. |
| Task movement → ordered store | Source/destination and position, active/completed | Transaction and locked recheck; reject capacity/stale/invalid state, preserve positions. |
| Task/comments → activity and notifications | Persisted fields, authorship, recipient/resource info | Visibility and current membership retained; removed-author denied. |
| Store → analytics/lists | Scoped records/aggregate results | Restricted board/task data excluded; invalidation after accepted changes; empty vs error distinguished. |
| User → browser preferences | Light/Dark/System | Local preference and cross-tab sync, not shared user database state. |

![Conceptual request and data flow grounded in current application boundaries](Diagrams/data-flow-diagram.png)

*Logical source-backed request, authorization, persistence, cache and rejection boundaries, not a network topology.* [Editable PlantUML source](Diagrams/data-flow-diagram.puml).

## Current domain model and state constraints

User is related to workspace by ownership/membership; project belongs to workspace, board to project, column to board, task to column. Task contains completion timestamp, assignee, priority, due date and position; comments depend on task, while scoped activities and recipient notifications report relevant events. Exact physical schema and keys belong to LLD and migrations. An activity, comment or notification must never weaken authorization of the underlying resource.

![Conceptual domain relationships](Diagrams/domain-model.png)

*Conceptual domain model; the physical migration-backed ERD is in low-level design.* [Editable PlantUML source](Diagrams/domain-model.puml).

## Workflow and task movement process

An eligible actor moves/reorders a task or changes completion. The API validates target ancestry, current access and state; locks relevant records and rechecks ordering/capacity; WIP counts only active tasks (completed_at null), with null limit disabling that check. Reject invalid or stale request, preserve stored state and surface clear rollback; otherwise commit coherent order, return updated state and refresh affected view. Reload proves persisted result. A completed task is not counted toward active limit; reopening or moving an active task into a full destination needs rejection checks. Actual source and tests determine operation-specific fields and conditions.

![Persisted task lifecycle and WIP invariant](Diagrams/current-task-state-dark.svg)

*Controller-backed completion and soft-deletion states; column movement and completion are independent.* [Editable PlantUML source](Diagrams/current-task-state-dark.puml).

[Detailed related diagram](../04-System-Design/Diagrams/uml-sequence.svg) · [Canonical inline context](../04-System-Design/02-%28LLD%29-Low-Level-Design.md).

## Full existing business rule catalog

| ID | Rule | Source/context | Relevant edge case |
| --- | --- | --- | --- |
| BR-01 | Workspace viewing checks current membership | [WorkspacePolicy](../../../backend/app/Policies/WorkspacePolicy.php) | Removed membership and direct resource requests |
| BR-02 | Workspace update/delete policy checks ownership | WorkspacePolicy | Ownership differs from merely having a manager role |
| BR-03 | Member additions/removals and role changes are owner-only | WorkspacePolicy and [member controller](../../../backend/app/Http/Controllers/Api/WorkspaceMemberController.php) | Manager add/remove rejected under DEC-003 |
| BR-04 | Project viewing checks membership; update/delete policy allows owner/manager | [ProjectPolicy](../../../backend/app/Policies/ProjectPolicy.php) | Cross-workspace ancestry and surrounding guards |
| BR-05 | Board access uses current membership and visibility; private access adds creator/owner/manager conditions | [Board model](../../../backend/app/Models/Board.php) and [BoardPolicy](../../../backend/app/Policies/BoardPolicy.php) | Former creator membership revoked; ordinary private-board access rejected |
| BR-06 | Board update/delete policy first requires visibility, then owner/manager authorization | BoardPolicy | A role does not override missing view access |
| BR-07 | Nested task operations validate resource context and applicable board authorization | [TaskController](../../../backend/app/Http/Controllers/Api/TaskController.php) | Mismatched ancestry and stale resource state |
| BR-08 | WIP enforcement concerns active tasks where `completed_at` is null | TaskController acceptance helper | Null limit disables this helper's limit check; completed task bypasses its active-task acceptance check |
| BR-09 | Ordered task allocation/movement uses relevant parent/task locks and rechecks state | TaskController | Stale movement/update/delete and competing requests |
| BR-10 | Ordered columns and deletion normalization need scoped integrity | [ColumnController](../../../backend/app/Http/Controllers/Api/ColumnController.php) | Interior deletion and concurrent allocation |
| BR-11 | Comment actions require combined ancestry, board access, and action rules | [CommentController](../../../backend/app/Http/Controllers/Api/TaskCommentController.php) and [comment policy](../../../backend/app/Policies/TaskCommentPolicy.php) | Authorship does not bypass revoked endpoint access |
| BR-12 | Analytics must respect permitted resources; affected project mutations refresh cached summaries | [AnalyticsController](../../../backend/app/Http/Controllers/Api/WorkspaceAnalyticsController.php) and documented frontend behavior | Restricted data and stale visible totals |

## Data classification and lifecycle

Account/session values and secret configuration are sensitive; do not publish credentials or session material. Workspace/project/board/task information, comments, activity and notification data require current permitted access; scope also applies to aggregates and direct URLs. Theme preference is browser-local. Evidence uses synthetic accounts and records, redacted errors, exact candidate/check metadata; no live user export. Retention and deletion/cascade behavior must be tied to source and approved policy, not inferred beyond actual migrations.

## Source and verification references

- [domain model](Reference/domain-model.md)
- [data flow diagram](Reference/data-flow-diagram.md)
- [DATA FLOWS](Reference/Evidence-Summaries/02-Workflows/DATA-FLOWS.md)
- [resume state diagram](Reference/resume-state-diagram.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

# API and data design

**Evidence status:** Source-based interface and schema digest; not an applied database dump or universal route permission matrix.

## Interface and data model
| Concern | Existing design |
| --- | --- |
| Authentication | GET /sanctum/csrf-cookie; POST /register, /login, /logout; authenticated GET /api/user. |
| Resources | Nested /api/workspaces/{workspace}/projects/{project}/boards/{board}/columns/{column}/tasks/{task}/comments/{comment}; dedicated move operations. |
| Relational entities | users; workspaces; workspace_user; projects; boards; columns; tasks; task_comments; activity_logs; notifications. |
| Integrity | Workspace membership unique by workspace/user; project slug scoped to workspace, board slug scoped to project; indexed parent positions, nullable WIP and completed_at. |
| Authorization | Current membership/visibility and action-specific nested constraints; owner-only membership writes; direct requests denied independently of UI. |

Soft deletion does not establish universal restore or physical erasure. API contracts distinguish frontend routes from server resource paths.

Source: [Route and request contracts](../../route-and-request-contracts.md) · [ERD](../../data-model-and-erd.md) · [Schema reference](../../schema-reference.md) · [Auth design](../../authentication-and-authorization.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

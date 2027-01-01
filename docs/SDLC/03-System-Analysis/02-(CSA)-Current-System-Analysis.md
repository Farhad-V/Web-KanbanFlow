# Current System Analysis (CSA)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Current system context and actors

Account user → browser SPA → Laravel application/API → relational store. Guests can register/login; protected APIs use Sanctum and current workspace membership. A current workspace owner controls membership administration. Managers, members and viewers act only within resource visibility and action policy. Operator access to infrastructure does not imply any workspace membership. No external message provider is required for internal database notification records.

| Current subsystem | Source-backed behavior | Constraint or gap |
| --- | --- | --- |
| Authentication | Register/login with throttle, logout, protected user lookup; session handling. | Environment domain/CORS/session/CSRF must be correct; production target unverified. |
| Workspace | Membership determines access; owner-only membership changes (DEC-003). | Browser cached role is not authority; direct denied operations tested. |
| Project / board | Nested hierarchy, workspace/private visibility; owner/manager and creator rules as applicable. | Private downstream data and cross-resource identifiers need denial checks. |
| Columns / tasks | Ordered operations, active WIP, task completion, assignments and movement enforced server-side. | Concurrent paths rely on transaction/locks; relevant MySQL evidence required. |
| Collaboration | Comments with authorship+board/ancestry guard, activities and recipient notifications. | Removed user cannot mutate previously authored comment. |
| Analytics / discovery | Scoped permitted summary and nested lists, client search and refresh. | Not a global organization-wide report; avoid stale or restricted aggregate exposure. |
| UX | Keyboard and narrow layout, Light/Dark/System, session and optimistic error recovery. | Bounded prior browser scenario only; no full accessibility/device matrix. |
| Operation | Local/CI and historical isolated recovery proof. | Production operation, measured SLA, capacity and target restoration not established. |

![Current system context and external boundaries](../01-Project-Planning/Reference/Project-Definition/diagrams/project-context-diagram.png)

*Current logical application and external actors; engineering/operations are not proof of an automatic deployment.* [Editable PlantUML source](../01-Project-Planning/Reference/Project-Definition/diagrams/project-context-diagram.puml).

## As-is access and mutation analysis

For authenticated request, validate matching nested workspace/project/board/column/task, current membership, board visibility and action authority. Resolve target/current state under relevant locks, reject wrong ancestry or full active WIP; accept and persist if valid. Client may optimistically update and then must invalidate or roll back on rejection. Reload verifies actual stored state independently of immediate card display. Analytics/activity/comment data is downstream of the same access boundary, not an exemption.

## Threat and improvement gaps

Current critical risks include origin/cookie misconfiguration, role revocation/stale client UI, direct cross-workspace requests, private-data inference through summaries, concurrent position/WIP conflicts and visible rejected mutation state. Source and historical tests support specific defenses; broad operation remains conditional. Require target configuration, workload and restore review before deployment. Review a new requirement/decision before opening anonymous sharing, password recovery, file/PDF attachments or external integrations; these are not part of current implemented scope.

## Current baseline versus next decision

The current architecture is sufficient for recorded portfolio scope; production target, resources, observability and retention policy require approvals. Keep the distinction between current application and static interactive prototype: fixture data and actions illustrate UI but cannot establish server permission or persistent state.

## Source and verification references

- [analysis](Reference/analysis.md)
- [business rules catalog](Reference/business-rules-catalog.md)
- [security threat model and risk analysis](Reference/security-threat-model-and-risk-analysis.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

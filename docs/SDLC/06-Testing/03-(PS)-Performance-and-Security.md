# Performance and Security (PS)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Performance and concurrency test strategy

The core invariants are not merely latency. An active WIP budget cannot be exceeded by concurrent requests, reordering must maintain contiguous unique positions, denied mutations must not leave partial writes/phantom activity and source/destination ancestry must hold. SQLite feature tests verify logic but do not exercise MySQL row-lock schedules. The isolated MySQL job uses independent Laravel HTTP-kernel request processes with real bearer authentication and holds a column lock until the engine's lock-wait instrumentation confirms both requests are waiting; no contention observed by deadline is a failure, not a pass.

| Engine schedule from actual harness | Acceptance invariant | Baseline result |
| --- | --- | --- |
| Two active creates with one free slot | One 201 and one 422; one active task and one creation activity | Pass |
| Two moves into one free slot from separate source columns | One 200 and one 422; rejected task stays at source; one move activity | Pass |
| Move and create into one free slot | Exactly one accepted, other rejected; no WIP overrun/phantom activity | Pass |
| Two creates without WIP limit | Both accepted; previously existing task first; unique contiguous positions | Pass |
| Two reorders in full column | Both 200; no within-column WIP denial; final order one serial schedule | Pass |
| Reorder against append to last WIP slot | Both accepted; three active tasks, expected order and unique positions | Pass |

Evidence: [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470), job 164309642798, [harness](../../../backend/tests/Integration/mysql-contention.php), exact baseline. Acceptance does not cover every schedule, engine, retry/deadlock policy or load level.

## Proposed performance and resiliency measurements

| Workload / metric | Method (not executed as a load test) | Decision gate |
| --- | --- | --- |
| Protected workspace/dashboard and task lists | Seed representative synthetic workspace sizes; capture p50/p95/p99 latency, status distribution, DB query duration, CPU and memory | Define target baseline and acceptable thresholds before testing; compare same workload after change |
| Task mutation and simultaneous reorder | Vary users/columns on isolated MySQL, monitor lock waits/deadlocks, WIP and final persisted order | No invariant violation; characterize contention, timeouts and retry behavior for intended environment |
| Private board analytics/activity and notification list | Compare visible data and scoped counts across roles; measure query counts/size with larger fixtures | No disclosure; assess response time and query plan before release |
| Database backup and recovery | Measure dump/restore elapsed time, integrity checksum, complete row counts/digests and restore application reads/writes | Agreed retention/RPO/RTO and restore target; current tiny synthetic observations are not production SLA |
| Availability and resource limits | Observe target health + authenticated query under controlled load; log errors, memory/CPU/disk and worker status | Thresholds, target, capacity plan and operational owner unresolved |

Do not invent numeric targets; use expected usage, budget and observed workload, then agree acceptable limits before production approval. Preserve failed loads and allow safe termination without destructive recovery.

## Security scope and regression case catalogue

Owner-only membership mutations are the current DEC-003/PB-001 decision. Board read visibility is not mutation authority; private-board applicability reaches activities and analytics. Treat hidden buttons as presentation only. All tests must pair positive control with denied action, response exposure and persisted state. The original security check identifiers remain scoped planned checks. The final column summarizes applicable executed baseline mechanism, not a claim every manual variant was executed.

| Case | Action | Evidence and acceptance property | Baseline coverage / remaining risk |
| --- | --- | --- | --- |
| SEC-001 | Request protected endpoints as guest and after logout using the real SPA session path. | Authentication boundary holds; record actual response and absence of protected data or mutation. | Backend auth and browser guest/logout covered; recheck target sessions. |
| SEC-002 | Exercise relevant SPA mutations with missing/invalid CSRF and unrelated-origin context. | Record actual middleware/browser behavior; framework authenticated fixtures alone do not prove real cookie/origin behavior. | Trusted-origin backend tests and scoped real browser cookie/CSRF path; adversarial origin/CSRF combinations separately unverified. |
| SEC-003 | Read another workspace's data and update/delete workspace as a non-owner. | Membership/ownership boundaries hold and rejected requests leave records unchanged. | Backend workspace scope/owner cases; target role tests remain. |
| SEC-004 | Change roles as manager/member and attempt owner-role removal/change. | Direct owner/current-role protections hold; verify state as well as response. | Backend membership restrictions and browser role change; all role combinations not claimed. |
| SEC-005 | Remove and re-add a member with a different role as manager. | Both requests return 403 for managers and preserve existing membership/role; owners retain permitted operations. Recheck DEC-003 against the candidate. | Backend direct/indirect owner-only regression, browser manager denial. |
| SEC-006 | Substitute a valid project/board/column/task/comment ID into another parent path. | Nested ancestry is enforced, no cross-resource mutation occurs, and response content does not expose hidden data. | Nested API feature suites; expanded wrong-parent resource combinations when affected. |
| SEC-007 | Inspect private-board detail, list, tasks, analytics, and activity as regular member/viewer/outsider. | Affected visibility paths do not leak private titles, descriptions, counts, or activity content outside applicable access. | Backend selected private visibility/activity/analytics, browser hidden board/direct 403. |
| SEC-008 | Read a private board as creator and separately attempt mutation as an otherwise non-privileged actor. | Read visibility is assessed separately from mutation authority; current board mutation endpoints invoke project update authority. | Backend selected private visibility and board authority; all actor/visibility combinations pending. |
| SEC-009 | Call board/column/task mutations directly as denied actors. | Server authority holds independently of client controls; no accepted-looking side effects occur on rejection. | Backend role-based route cases and browser direct denial. |
| SEC-010 | Assign a task to a non-member or move it to a column on another board. | Domain validation and destination ancestry reject invalid changes; inspect persisted assignment/source/destination. | Backend non-member assignment/foreign destination validation; direct persisted checks in affected tests. |
| SEC-011 | Exceed active-task WIP by create/move/reopen; assess stale source and competing operations. | Relevant integrity/rejection rules hold; engine-specific concurrency needs separate MySQL evidence. | Backend WIP + six engine schedules + actual browser rollback; broader interleavings not proven. |
| SEC-012 | Edit/delete comments as other author, moderator, and removed author; substitute wrong task ancestry. | Current access, operation-specific authorship/moderation, and ancestry are enforced. | Backend comment tests and removed-author regression; full browser moderator workflows pending. |
| SEC-013 | List/read/delete another user's notification or run read-all as a different user. | Response and stored notification state remain isolated to the authorized user. | Backend own-user notifications, browser read-state; full UI delete/read-all permutations pending. |
| SEC-014 | Inspect private task activity after relevant deletion or visibility/membership changes. | Changed data/access state does not unintentionally reveal previously hidden content. | Backend private/deleted activity regression; wider state transitions when affected. |
| SEC-015 | Repeat controlled failed login attempts with isolated account/IP context. | Observe configured throttling and recovery without disrupting shared users; record actual limit responses. | Backend controlled throttling cases; production policy/edge rate limits and availability separate. |

![Security regression evidence assessment](Diagrams/security-regression-matrix.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](Diagrams/security-regression-matrix.puml).

## Recovery rehearsal and security boundaries

Baseline MySQL recovery run captures canonical row counts and digests for **19** tables, creates a consistent dump, verifies checksum and empty destination, restores separately, compares all table contents and then exercises authenticated task/comment/activity/notification reads, private-access denial, WIP rejection without overflow, and an accepted edit. A later source mutation is not in the restored recovery point. See [recovery harness](../../../backend/tests/Integration/mysql-backup-recovery.php), [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470). This is database-only disposable recovery; keys, external files, cache and worker states, encryption, offsite storage and target retention/rotation have not been independently demonstrated.

## Findings, residual risks and security gate

Review changes for authentication, CORS/stateful domains, CSRF, session cookies, wrong ancestry, role shifts, private board disclosure, output/error logs, secret handling, dependencies and target TLS. Use the actual effective target settings, not the environment example. Open severe integrity/confidentiality failure blocks deployment; verify negative and allowed controls on corrected exact candidate. Keep artifacts sanitized and never commit real-user payloads, dumps, credentials or session tokens. Scope currently excludes anonymous sharing, public attachment delivery, PDF exports and password recovery; do not claim these are security-tested. This document and existing regression suites are not penetration tests, formal accessibility/security certification or production capacity measurement.

## Source and verification references

- [isolated mysql verification](Reference/isolated-mysql-verification.md)
- [security regression matrix](Reference/security-regression-matrix.md)
- [469791aa9689](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

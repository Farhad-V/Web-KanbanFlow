# Acceptance criteria

**Evidence status:** Representative existing FR/SC expected outcomes; this document specifies checks, not fresh execution.

| Existing criteria | Given / when / then | Evidence boundary |
| --- | --- | --- |
| FR-01 / SC-01, SC-06 | Given a guest, valid login establishes a session; confirmed 401 redirects, unavailable service shows retry without protected content. | API/session regression plus real browser configuration. |
| FR-03 / SC-03 | Given a manager, direct change or remove/re-add is rejected and membership remains unchanged; permitted owner operations succeed. | Dated DEC-003/PB-001 correction and candidate suite. |
| FR-05 / SC-03 | Given a non-permitted actor, private board and downstream task/comment/aggregate content remain inaccessible. | Backend denied and permitted paths. |
| FR-06–FR-08 / SC-02, SC-04 | Given an active full destination, reject a move/reopen; completed tasks do not consume WIP. Accepted moves preserve valid ordering after reload. | SQLite tests, fixture behavior; MySQL contention separate. |
| FR-09–FR-12 / SC-05 | Given current eligible membership, permitted collaboration/notifications and analytics are scoped to actor and resource. | Backend and refresh scenarios. |
| FR-14 / SC-07 | Given supported themes and narrow viewports, controls remain usable with meaningful focus and feedback. | Application browser acceptance required; prototype is separate. |

Authority: [Acceptance guide](../../validation-and-acceptance-criteria.md) · [SC criteria](../../../../01-Project-Planning/Reference/Project-Definition/risks-and-success-criteria.md) · [QA correction](../../../../06-Testing/Reference/qa-corrections-2026-10-10.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

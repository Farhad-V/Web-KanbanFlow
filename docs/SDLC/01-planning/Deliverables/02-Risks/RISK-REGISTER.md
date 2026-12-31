# Risk register

**Evidence status:** Selected material risks from the existing register; no likelihood scores, SLAs or assignment invented.

| ID | Risk | Response / outstanding evidence |
| --- | --- | --- |
| R-01, R-05 | Role escalation or private-resource exposure | Owner-only membership mutations and current membership/ancestry checks; retain direct and indirect denial regressions. |
| R-02 | Origin/cookie/CSRF mismatch | Validate actual host configuration and real session journeys. |
| R-03 | Competing ordering/WIP changes | Test stored state and engine-specific MySQL contention; SQLite alone is insufficient. |
| R-04 | Rejected optimistic move appears saved | Verify visible rollback, refreshed cache and persisted reload state. |
| R-06 | Keyboard/narrow/theme usability | Observe affected application journeys; fixture checks are separate. |
| R-07, R-09 | Recovery or operational assumptions | Agree targets and rehearse isolated restore; no production readiness claimed. |
| R-08 | Documentation/source drift | Review links, source/preview consistency and exact evidence identity. |

Authority: [Risk and SC catalog](../../../../Project-Definition/risks-and-success-criteria.md) · [Quality and risk plan](../../../../Project-Management/quality-and-risk-plan.md) · [DEC-003](../../../../Project-Management/decision-register.md).

[Phase guide](../../README.md) · [Deliverables index](../../../DELIVERABLES.md)

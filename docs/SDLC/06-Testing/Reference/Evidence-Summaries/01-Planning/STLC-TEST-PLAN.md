# STLC test plan

**Evidence status:** Risk-based test scope and execution approach; not a new executed acceptance claim.

| STLC stage | Planned / existing method |
| --- | --- |
| Requirement analysis | Map FR-01–FR-14 and SC criteria to changed actor/resource flows; prioritize R-01/R-03/R-05. |
| Planning and design | Authorized/denied requests, private/nested access, valid/rejected WIP and ordering, recovery, keyboard/theme and navigation cases. |
| Environment preparation | Backend PHPUnit SQLite isolated database; Node.js frontend regression/lint/build; separate browser fixture and MySQL contention environment when relevant. |
| Execution | Current CI: php artisan test, npm test, lint, build; use browser smoke verification with actual environment bounds. |
| Defect and re-test | Reproduce failing boundary, trace impact, correct scoped behavior, rerun affected tests and retain candidate-specific results. |
| Closure | Record exact SHA, observations, limits and remaining checks; do not certify release from unrelated evidence. |

The 2026-10-10 [QA correction](../../qa-corrections-2026-10-10.md) extends historical strategy text with actual 10 frontend session regressions.

Authority: [Test strategy](../../test-strategy.md) · [Automated inventory](../../automated-test-inventory.md) · [Manual acceptance](../../manual-acceptance-checklist.md) · [Security regression matrix](../../security-regression-matrix.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

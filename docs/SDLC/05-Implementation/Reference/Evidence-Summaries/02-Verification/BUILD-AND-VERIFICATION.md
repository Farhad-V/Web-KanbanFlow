# Build and verification handoff

**Evidence status:** Reproducible configured workflow plus dated observed check evidence; not release approval.

| Stage | Command or evidence |
| --- | --- |
| Backend install | From backend: composer install; compatible locked PHP/extensions required. |
| Backend regression | php artisan test; CI uses PHP 8.4 with SQLite. |
| Frontend install | From frontend: npm ci under Node.js 24 CI. |
| Frontend checks | npm run lint; npm test (session regressions); npm run build (TypeScript/Vite). |
| Prototype check | python docs/prototype/verify.py (with Playwright/Chromium installed); isolated local fixture. |

Baseline CI: [run 52901307176](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/52901307176) at commit `89709b15d786bd11df1273d646358ccccea8912f` (31 Dec 2026 UTC): backend 164 passed/473 assertions, frontend 10 passed, lint and build passed.
Do not infer production security audit, backup recovery, MySQL contention or complete accessibility from those runs.

Source: [CI workflow](../../../../../../.github/workflows/ci.yml) · [Local setup](../../../../07-Deployment-Release/Reference/local-setup.md) · [Dependency baseline](../../dependency-baseline.md) · [Test report](../../../../06-Testing/Reference/Evidence-Summaries/02-Results/TEST-REPORT.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

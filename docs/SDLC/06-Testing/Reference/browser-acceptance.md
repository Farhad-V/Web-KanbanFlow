# Isolated browser acceptance — protected Kanban journeys

[Testing index](../README.md) · [Manual acceptance checklist](manual-acceptance-checklist.md) · [User guide](../../04-System-Design/Reference/User-Guide/core-journeys.md)

This reproducible test is the scoped evidence mechanism for Issues #128 and #125.
It complements, rather than replaces, backend PHPUnit tests, frontend unit
checks and manual acceptance. It is not a production or release exercise.

## Runner

The [isolated browser workflow](../../../../.github/workflows/browser-acceptance.yml)
provisions a fresh runner-only MySQL 8.4 service, installs locked backend/frontend
dependencies, migrates the empty database, starts Laravel/PHP 8.4 and serves the
built Vite frontend on loopback. The pinned Chromium Playwright suite uses two
separate browser contexts with randomly named synthetic accounts registered via
the actual SPA and real Sanctum session/CSRF cookies. The QA runner uses disposable
database credentials and reduced password hashing work for fixture setup; no
production credentials or environment files are used. The workflow retains an
HTML report, selected screenshots and local service logs for seven days, including
failure evidence.

**Local replay:** follow [local setup](../../07-Deployment-Release/Reference/local-setup.md) with a fresh disposable
MySQL database and synthetic account only. Configure the API and frontend
origins consistently as `http://127.0.0.1:8000` and
`http://127.0.0.1:5173`, including Sanctum stateful domains. Build and serve the
frontend. Do not run these mutation scenarios against any shared or existing
user database, even if the URLs are loopback. Then from the repository root:

```bash
cd frontend/browser-qa
npm ci
npx playwright install chromium
KANBAN_QA_DISPOSABLE=1 npm test
```

The runner refuses to start without the explicit disposable-data flag.
The test logs do not establish production runtime performance, retention,
deployment, recovery, or MySQL concurrency behavior.

## Scenario-to-evidence mapping

| Scope | Executable case and assertion |
| --- | --- |
| MA-001, MA-002, MA-013, UI-004 | Initial guest redirect and API 401, invalid registration/login form feedback, password visibility, two successful registrations, authorized API user IDs, induced connection outage and real retry, logout and login. |
| MA-003, MA-004, UI-002, UI-003 | Focus and Escape on workspace dialog, focus restoration, actual workspace/project/board/column creation through SPA and exact persisted resource IDs. |
| MA-005, MA-006, MA-007, MA-008 | Assign a task, reject active task creation at real WIP limit, keyboard reorder, delayed actual move with visible optimistic state followed by real backend 422, verify rollback and refresh, complete the blocker and move successfully. |
| MA-010, MA-011, MA-014 | Ordinary member's hidden private board and actual 403 on direct access/mutation, disabled controls, assignment notification/read state, owner changes role to manager, manager still denied membership mutation, owner removal revokes access. |
| UI-001, UI-005 | Dark/light and system themes, preference after reload, measured reduced transition/animation CSS, desktop 1440 × 1100 and narrow 390 × 844 board layout, intended in-board scrolling and reachable controls. |

The browser test uses a gate to delay a real move request without fabricating a
response. The server actually accepts/rejects that operation. For session failure,
only the explicitly controlled connection failure is simulated by aborting the
session request; the recovery uses the real API. Loading and error states use
status/alert semantics at the covered session, task creation and movement surfaces.

## Execution evidence

The source and this mapping are not substitute for the result of the
[MySQL and Chromium protected journeys job](https://github.com/Farhad-V/Web-KanbanFlow/actions/workflows/browser-acceptance.yml).
Record the exact test SHA, run URL, result, failed or blocked scenario and
limitations separately for each run. See the [verification record template](verification-record-template.md).
A PR test uses GitHub's tested PR merge revision; the job explicitly prints
`git rev-parse HEAD`. A post-merge check must use the final main revision.

Excluded from this scenario: full manual/assistive-technology audit, contrast
measurement, browser zoom, all keyboard movement directions and drag
cancellations, every role/endpoint combination, all notification mutations,
comments, account recovery, release/deployment and database contention. The
existing manual acceptance and security regression matrix retain those broader
obligations. No accessibility-conformance claim follows from a passing job.

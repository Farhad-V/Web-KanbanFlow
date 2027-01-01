# Planning and Integration (PI)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Test planning and STLC gates

KanbanFlow is a protected Laravel/React SPA with workspace, membership, project, board, column and task ancestry. The primary quality risks are unauthorized access, stale session state, cross-parent mutations, private-board disclosure, invalid assignees and inconsistent ordering or active-task WIP. Plan validation at each layer without assuming that SQLite or UI success demonstrates production MySQL behavior.

| STLC activity | Entry criteria | Output / exit criterion |
| --- | --- | --- |
| Requirements analysis | Source requirements, role rules and acceptance criteria identified | Trace impacted FR/NFR, role and case IDs; unresolved policy and excluded operations explicitly listed |
| Planning | Candidate SHA and change scope known | Tests allocated to SQLite feature, client, real browser and engine-specific layers; responsible reviewer/operator identified before execution |
| Case design | API paths, ancestry, actor role and expected data state understood | Positive allowed control, negative request, reason and expected persisted state for each affected behavior |
| Environment setup | Locked packages, disposable fixtures, test services and isolated origins | Effective DB/host/key/session settings checked; no shared or production data |
| Execution | Candidate revision and relevant checks selected | Test logs record test result, assertions, UI state, actual responses and persisted side effects; no false pass for skips |
| Defect and closure | Failures triaged, remediation evidence available | Corrected candidate rerun, traceability updated, residual risks explicit; release decision remains separate |

![Verification layers and claim boundaries](Diagrams/verification-layers.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](Diagrams/verification-layers.puml).

## Integration matrix

| Boundary | Fixtures and representative assertions | Executable source |
| --- | --- | --- |
| SPA session | Guest / signed-in / logout; trusted origins and login throttling; distinguish API outage from expired login | [SpaAuthenticationTest](../../../backend/tests/Feature/SpaAuthenticationTest.php), [ReviewRegressionTest](../../../backend/tests/Feature/ReviewRegressionTest.php), [session-route client tests](../../../frontend/tests/session-route.test.cjs) |
| Workspace and membership | Owner, manager, member, viewer, outsider; owner-only membership updates including indirect remove/re-add denial, unchanged role | [WorkspaceApiTest](../../../backend/tests/Feature/WorkspaceApiTest.php), [WorkspaceMemberApiTest](../../../backend/tests/Feature/WorkspaceMemberApiTest.php) |
| Project, board, column | Create/read/update/delete authorized resources, wrong-parent ancestry, visibility and ordering | [ProjectApiTest](../../../backend/tests/Feature/ProjectApiTest.php), [BoardApiTest](../../../backend/tests/Feature/BoardApiTest.php), [ColumnApiTest](../../../backend/tests/Feature/ColumnApiTest.php) |
| Task and WIP | Valid assignment, reject non-member, reorder/move, full active WIP create/move/reopen rejection, completed task behavior | [TaskApiTest](../../../backend/tests/Feature/TaskApiTest.php), [MySQL harness](../../../backend/tests/Integration/mysql-contention.php) |
| Collaboration | Comment authorship/moderation, removed-author denial, assignment notification and own-user isolation | [TaskCommentApiTest](../../../backend/tests/Feature/TaskCommentApiTest.php), [NotificationApiTest](../../../backend/tests/Feature/NotificationApiTest.php) |
| Visibility / summaries | Private board detail and downstream activity/analytics exclusion, filters and scoped counts | [ActivityLogApiTest](../../../backend/tests/Feature/ActivityLogApiTest.php), [WorkspaceAnalyticsApiTest](../../../backend/tests/Feature/WorkspaceAnalyticsApiTest.php), [workspace-analytics client tests](../../../frontend/tests/workspace-analytics.test.cjs) |
| Recovery | Separate empty MySQL destination; compare actual pre-dump row digest and after-restore application reads/denials/write | [Recovery harness](../../../backend/tests/Integration/mysql-backup-recovery.php) |

## Test environment and responsibilities

Backend PHPUnit configuration uses in-memory SQLite, array sessions/cache/mail and synchronous queues; this is deliberately not the documented MySQL-backed runtime. Test author creates synthetic owner plus other role accounts, two resource trees, both visible and private boards and a full active-task WIP column. Reviewers verify authorization directly through HTTP rather than inferring it from disabled buttons. Use separate disposable MySQL schemas for competing requests and recovery. Browser checks use actual SPA cookies/CSRF and separate contexts; never execute mutation suites against real shared data. Keep test artifacts sanitized and preserve failing records, including timeouts and blocked prerequisites.

Run from repository root in an isolated checkout of the intended revision, after checking PHP 8.4 with required extensions, Composer and Node 24, and creating disposable test environments:

~~~bash
cd backend
composer install
php artisan test
# Selected case while debugging; full relevant suite still required.
php artisan test --filter=TaskApiTest
cd ../frontend
npm ci
npm run lint
npm test
npm run build
~~~

Do not initialize new credentials or schema in a live checkout. For MySQL use the controlled [isolated workflow](../../../.github/workflows/mysql-isolated-verification.yml) rather than adapting the guard or running it on an existing database; browser uses [the disposable runner](../../../.github/workflows/browser-acceptance.yml). Keep exact SHA and actual job logs.

## Exact baseline automated execution evidence

| Check | Exact observation on main | Run/job |
| --- | --- | --- |
| Backend PHP tests | 164 passed; 473 assertions | [Continuous Integration](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533), job 164309642920 |
| Frontend lint, Node tests, TypeScript/Vite | Both lint/build success; 13 Node tests passed | [Continuous Integration](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533), job 164309643226 |
| Engine integration and recovery | Six genuine competing-request schedules; restored 19 tables exact row count/digest; restored app reads/denials/WIP and persisted edit | [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470), job 164309642798 |
| Browser | One sequential Chromium/MySQL protected journey passed in 33.2 s, not separate test counts per scenario | [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536), job 164309642793 |
| Documentation | Checker self-tests, links/preview source and published-release references passed | [Documentation checks](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198502), job 164309642392 |

These runs were completed successful from the same exact main SHA printed in job logs. They do not prove complete coverage, all browsers, actual production configuration, live availability, or all possible transaction schedules. Re-run applicable checks on every revised candidate (PR merge test and final main revision separately).

![Automated coverage inventory and evidence](Diagrams/automated-test-inventory.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](Diagrams/automated-test-inventory.puml).

## Closure and evidence record

Record requirement/case, candidate SHA, effective DB/runtime and browser, actor and fixture ancestry, initial state, expected response/state, observed result and activity/notification effects, exact run/log link, defects/residual risk, reviewer and next action. Use Pass, Fail, Blocked, Not run or justified Not applicable; never treat a missing test result as pass. A green local pipeline is not independent release or production authorization.

## Source and verification references

- [STLC TEST PLAN](Reference/Evidence-Summaries/01-Planning/STLC-TEST-PLAN.md)
- [test strategy](Reference/test-strategy.md)
- [automated test inventory](Reference/automated-test-inventory.md)
- [469791aa9689](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

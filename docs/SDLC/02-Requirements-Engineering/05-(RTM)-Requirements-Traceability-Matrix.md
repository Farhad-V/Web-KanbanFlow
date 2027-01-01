# Requirements Traceability Matrix (RTM)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Traceability mechanics and evidence codes

Trace links a documented need to implemented files, expected behavior, actual candidate checks and remaining gaps. **S** = current source inspected; **H** = historical exact candidate execution available; **P** = target/scope acceptance or separate test pending. Test presence does not itself mean Pass. Existing IDs are preserved and each FR maps to requirement/SC/BR or relevant SP. Exact prior candidate 469791aa968950b371beab483c5943efded566a6 was checked in source main CI 52973803762, MySQL 52973803756, browser 52973803769 and docs 52973803788. The [candidate record](../07-Deployment-Release/Release-History/candidates/469791aa9689.md) records successful runs and limitations; this revision's new CI must be checked separately.

![Feature traceability](../01-Project-Planning/Reference/Project-Management/diagrams/traceability.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](../01-Project-Planning/Reference/Project-Management/diagrams/traceability.puml).

## Requirement-level implementation and verification matrix

| FR | Acceptance / rule IDs | Current source | Existing check and gap | State |
| --- | --- | --- | --- | --- |
| FR-01 | SC-01/06; SP-01/02/07 | [Web routes](../../../backend/routes/web.php), [auth UI](../../../frontend/src/features/auth) | [SPA auth](../../../backend/tests/Feature/SpaAuthenticationTest.php); browser session; target cookie/origin separate. | S/H/P |
| FR-02 | SC-01/03; BR-01/02 | [Workspace policy](../../../backend/app/Policies/WorkspacePolicy.php) | [Workspace API](../../../backend/tests/Feature/WorkspaceApiTest.php); direct unauthorized access. | S/H |
| FR-03 | SC-03; BR-03; DEC-003/PB-001 | [Member controller](../../../backend/app/Http/Controllers/Api/WorkspaceMemberController.php) | [Membership API](../../../backend/tests/Feature/WorkspaceMemberApiTest.php); owner-only add/remove/change and indirect denial. | S/H |
| FR-04 | SC-01/02/03; BR-04 | [Project policy](../../../backend/app/Policies/ProjectPolicy.php) | [Project tests](../../../backend/tests/Feature/ProjectApiTest.php); ancestry, persistence. | S/H |
| FR-05 | SC-03; BR-05/06; SP-05 | [Board policy](../../../backend/app/Policies/BoardPolicy.php), [Board model](../../../backend/app/Models/Board.php) | [Board tests](../../../backend/tests/Feature/BoardApiTest.php), [review regressions](../../../backend/tests/Feature/ReviewRegressionTest.php); private/nested exclusion. | S/H |
| FR-06 | SC-02/04; BR-08/10 | [Column controller](../../../backend/app/Http/Controllers/Api/ColumnController.php) | [Column API](../../../backend/tests/Feature/ColumnApiTest.php), isolated MySQL. | S/H |
| FR-07 | SC-02/03; BR-07/08 | [Task controller](../../../backend/app/Http/Controllers/Api/TaskController.php) | [Task API](../../../backend/tests/Feature/TaskApiTest.php); field/assignment/completion acceptance. | S/H |
| FR-08 | SC-02/04/06; BR-07–10 | [Task controller](../../../backend/app/Http/Controllers/Api/TaskController.php) | [Task API](../../../backend/tests/Feature/TaskApiTest.php), six MySQL competing schedules and bounded browser keyboard/WIP rollback. | S/H |
| FR-09 | SC-03/05; BR-11 | [Comment controller](../../../backend/app/Http/Controllers/Api/TaskCommentController.php) | [Comment API](../../../backend/tests/Feature/TaskCommentApiTest.php); revoked-author denial. | S/H |
| FR-10 | SC-03/05; SP-05 | [Activity controller](../../../backend/app/Http/Controllers/Api/ActivityLogController.php) | [Activity API](../../../backend/tests/Feature/ActivityLogApiTest.php), restricted task information. | S/H |
| FR-11 | SC-05; SP-05 | [Notification controller](../../../backend/app/Http/Controllers/Api/NotificationController.php) | [Notification API](../../../backend/tests/Feature/NotificationApiTest.php); actual recipient, read/unread. | S/H |
| FR-12 | SC-02/05; BR-12 | [Analytics controller](../../../backend/app/Http/Controllers/Api/WorkspaceAnalyticsController.php) | [Analytics API](../../../backend/tests/Feature/WorkspaceAnalyticsApiTest.php); scope and refresh. | S/H |
| FR-13 | SC-01/06 | [Project UI](../../../frontend/src/features/projects), [board UI](../../../frontend/src/features/boards) | Source list/filter semantics, manual acceptance; broader filter/browser matrix pending. | S/P |
| FR-14 | SC-07; DEC-002 | [Theme provider](../../../frontend/src/components/theme/ThemeProvider.tsx), [App routes](../../../frontend/src/App.tsx) | Bounded real browser keyboard, narrow and theme paths at prior SHA; broader accessibility/browser matrix pending. | S/H/P |

## Quality and security trace matrix

| IDs | Current evidence | Gap / required future verification |
| --- | --- | --- |
| NFR-01/02/03; SC-06/07 | Prior real Chromium protected-journeys scenario included keyboard, focus, theme, narrow layout, state feedback. | Full browser matrix and accessibility conformance not established. |
| NFR-04/05/06; SP-03–06 | Prior 164 SQLite tests, 473 assertions; six MySQL competing request schedules; browser rollback and scope paths. | New relevant candidate and production environment checks separate; no exhaustive concurrency proof. |
| NFR-07/08 | No accepted performance/availability threshold. | Define workload/metric/target; measure deployed runtime only with approval. |
| NFR-09; SP-10 | 19 tables matched rows/digests with authenticated restored journeys at isolated prior SHA. | Target keys, retention, off-site protection and RPO/RTO approval pending. |
| NFR-10/11/12 | Prior PHP/Node lock-based CI, doc link/preview checks and source reviews. | No universal compatibility declaration; current evidence belongs to current candidate. |
| SP-01/02/07; SC-03/06 | Auth-protected routes, login throttle, CI and browser session checks. | Actual production origins/cookies/TLS/rate controls not tested. |
| SP-08/09 | Evidence redaction practice and implemented selected data lifecycle. | Target retention/export/deletion/privacy policy not fully agreed; no over-broad disclosure. |

## Trace change control

Retain previous results, record current exact revision, changed scope and affected tests; mark missing/blocked scenarios explicitly. No FR is declared production accepted merely because a related historical test passed. The [risk catalog](../01-Project-Planning/04-%28RQCP%29-Risk-Quality-and-Communication-Plan.md), [RTM source extract](Reference/Evidence-Summaries/02-Traceability/RTM.md), [acceptance source extract](Reference/Evidence-Summaries/03-Acceptance/ACCEPTANCE-CRITERIA.md) and candidate records provide authority. Decision changes must be traceable to new requirements and corresponding regression evidence.

## Source and verification references

- [RTM](Reference/Evidence-Summaries/02-Traceability/RTM.md)
- [traceability](../01-Project-Planning/Reference/Project-Management/traceability.md)
- [469791aa9689](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

# Requirements traceability matrix (RTM)

**Evidence status:** Representative FR-to-source/test trace using existing identifiers; test presence does not itself establish a pass.

| Existing FR IDs | Implementation evidence | Verification evidence / gap |
| --- | --- | --- |
| FR-01 | [Auth API](../../../../../../frontend/src/features/auth/api.ts) / [web routes](../../../../../../backend/routes/web.php) | [SPA auth tests](../../../../../../backend/tests/Feature/SpaAuthenticationTest.php); deployed cookie/origin check separate. |
| FR-02, FR-03 | [Workspace policy](../../../../../../backend/app/Policies/WorkspacePolicy.php) / [member controller](../../../../../../backend/app/Http/Controllers/Api/WorkspaceMemberController.php) | [Membership tests](../../../../../../backend/tests/Feature/WorkspaceMemberApiTest.php); DEC-003/PB-001. |
| FR-04, FR-05 | [API routes](../../../../../../backend/routes/api.php) / [board policy](../../../../../../backend/app/Policies/BoardPolicy.php) | [Project tests](../../../../../../backend/tests/Feature/ProjectApiTest.php) and [Board tests](../../../../../../backend/tests/Feature/BoardApiTest.php); private context. |
| FR-06–FR-08 | [Column controller](../../../../../../backend/app/Http/Controllers/Api/ColumnController.php) / [Task controller](../../../../../../backend/app/Http/Controllers/Api/TaskController.php) | [Column tests](../../../../../../backend/tests/Feature/ColumnApiTest.php) and [Task tests](../../../../../../backend/tests/Feature/TaskApiTest.php); MySQL contention gap. |
| FR-09–FR-12 | [Nested/comment/activity/notification/analytics routes](../../../../../../backend/routes/api.php) | [Automated test inventory](../../../../06-Testing/Reference/automated-test-inventory.md); direct/nested/aggregate access and refresh. |
| FR-13, FR-14 | [App routes](../../../../../../frontend/src/App.tsx) / [Theme provider](../../../../../../frontend/src/components/theme/ThemeProvider.tsx) | [Manual acceptance](../../../../06-Testing/Reference/manual-acceptance-checklist.md); complete application browser acceptance pending. |

Complete owning trace: [Traceability](../../../../01-Project-Planning/Reference/Project-Management/traceability.md) · [FR catalog](../../functional-requirements.md) · [Test report](../../../../06-Testing/Reference/Evidence-Summaries/02-Results/TEST-REPORT.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

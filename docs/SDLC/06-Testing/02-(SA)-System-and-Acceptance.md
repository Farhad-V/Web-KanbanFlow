# System and Acceptance (SA)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## System acceptance scope and prerequisites

The acceptance subject is the same API and SPA runtime built from a selected revision, not the public static portfolio preview. Prepare synthetic owner, manager, member, viewer and outsider; at least two workspaces with independent resource trees; private and workspace-visible boards; columns with active/completed tasks, and a positive WIP limit. Capture initial owner/membership, positions, counts and assignments. Confirm matching frontend/API origins, actual MySQL database and isolated cookies, then verify every accepted/rejected mutation through authoritative API/refresh and relevant activity or notification state.

## Acceptance case catalogue and coverage distinction

The original MA identifiers and expectations below remain unchanged. The last column indicates **scoped baseline observations**, not an exhaustive manual pass. The [full checklist](Reference/manual-acceptance-checklist.md) is authoritative for broader scenarios.

| Case | Procedure | Expected outcome / observation | Exact baseline coverage and remaining work |
| --- | --- | --- | --- |
| MA-001 | Register valid data, then submit invalid/duplicate data in isolated accounts. | Accepted session/user behavior and useful rejection feedback; invalid attempts do not create unintended records. | Browser partial: invalid form and successful registrations; full duplicate negative assessment remains open. |
| MA-002 | Sign in, open a protected route, sign out, then request protected data again. | Real session access works and logout revokes protected access; record actual API and client behavior. | Browser scoped: guest, API 401, registration, logout/login; backend session regressions. |
| MA-003 | Navigate from workspace to project to board and use breadcrumbs/back links. | Intended resource and context remain clear; refresh/deep links resolve with applicable authority. | Browser scoped: fixture hierarchy/navigation; full refresh/deep links across all pages pending. |
| MA-004 | Create/edit a resource with a permitted actor; submit invalid fields and repeat as a denied actor. | Accepted values persist after refresh; invalid/denied operations leave state unchanged with understandable feedback. | Browser creation and some validation/denial; backend route families. All edit combinations pending. |
| MA-005 | Assign, reassign, and unassign a task; try a non-member assignee through an authorized direct-request test if needed. | Valid assignment persists, invalid assignment is rejected, and relevant assignment notifications/activity match accepted changes. | Browser assignment and notification; backend assignment validation; full reassign/unassign combinations not inferred. |
| MA-006 | Fill the WIP column with active tasks; try creation, movement, and reopening beyond its limit. | Relevant active-task operations reject overflow without unintended persistence; assess completed-task behavior separately. | Real browser create/move WIP rejection; backend and six engine schedules; broader reopen scenarios separate. |
| MA-007 | Reorder items and move a task to another allowed column; refresh. | Authoritative source/destination and ordering match accepted operations; boundary positions follow the contract. | Browser keyboard reorder and persisted move; engine reorder/append schedules; other boundaries remain manual. |
| MA-008 | Interrupt/reject a movement request in a controlled environment. | User sees failure and optimistic state recovers to authoritative data; refresh does not reveal a hidden unintended move. | Browser genuine delayed 422 and rollback/refresh, accepted follow-up move. |
| MA-009 | Create/edit/delete comments as author, another member, moderator, and removed author. | Current-access and operation-specific authorship/moderation rules hold; rejected attempts leave state unchanged. | Backend comment suite, restored comment read; full browser comment authorship/moderation journeys not run. |
| MA-010 | Inspect private-board content and related analytics/activity using allowed and denied actors. | Visibility applies to affected detail/list/related views; no hidden content leaks through summaries or activity. | Browser private board hidden + real direct 403; backend selected downstream analytics/activity cases. |
| MA-011 | List/read/delete notifications with two different users. | Own-user state changes correctly and another user's data cannot be accessed or modified. | Browser assignment notification/read; backend own-user list/read/delete/read-all, broader browser UI pending. |
| MA-012 | Cancel a destructive action, then confirm one with a permitted actor; refresh affected views. | Cancel preserves state; confirmed operation follows actual soft-delete/ordering behavior without claiming restoration or erasure. | Backend deletion/ordering cases; full cancel/confirm browser suite not run. |
| MA-013 | Observe empty, slow/loading, denied, validation, and unavailable-API states. | Feedback and recovery are understandable; pending actions do not imply success before acceptance. | Browser validation/session outage retry and movement feedback; broad empty/slow/validation cases not exhaustively assessed. |
| MA-014 | Remove membership or change relevant visibility in another session, then revisit affected views/actions. | Current authority is respected; stale client UI does not authorize rejected server actions. | Browser owner role update, manager denied membership mutation and removal revokes access; other access transitions need coverage. |

## Observed browser scenario (source-backed)

On exact baseline the [workflow](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536) printed the tested revision and passed the single protected journey. It ran with actual fresh MySQL 8.4, pinned Chromium and two separate contexts; synthetic accounts are created through actual SPA registration. Session outage is deliberately simulated by aborting one request; retry is actual API. The move scenario delays a genuine request, then the backend responds with a real WIP rejection (422), and verifies optimistic rollback plus refresh. Once the blocker completes, the accepted move persists. Direct access to a private board is denied and owner-only membership remains effective after owner changes/removes a member. Theme and responsive checks form part of that same scenario. No separate eight browser tests are claimed.

## Proposed acceptance protocol for a release target

1. Confirm approved exact SHA, matching built assets and separately authorized environment. Create isolated fixtures without copying real-user content.
2. Run selected allowed and denied journeys above with browser and API evidence. Test actor-role and resource ancestry, reject cross-workspace/board access, test membership revocation after session change.
3. Exercise network recovery, WIP and ordering, confirm persisted state and relevant activity or notifications. Verify selected analytics/counts against accessible tasks.
4. Execute affected MySQL integration/restore, UI review, security and manual checks for changes not covered by automated suite.
5. Record each case result and exclusions (e.g. broader accessibility, all role permutations, notifications, comments, account recovery); unresolved confidentiality, integrity or severe regressions block approval.
6. Obtain actual target operator and acceptance decision; do not infer live release from verified source CI.

Local replay uses a disposable MySQL database, consistent URLs and the locked Playwright dependencies: from repository root `cd frontend/browser-qa`, `npm ci`, `npx playwright install chromium`, then `KANBAN_QA_DISPOSABLE=1 npm test` with the local API and built frontend started according to [browser acceptance](Reference/browser-acceptance.md). Never use a shared database even if endpoints are loopback.

![Manual acceptance and observed result workflow](Diagrams/manual-acceptance-checklist.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](Diagrams/manual-acceptance-checklist.puml).

## Acceptance evidence format

| Candidate, browser/DB and actor | Procedure / case ID | Expected | Observed | State and evidence |
| --- | --- | --- | --- | --- |
| Baseline above, disposable Chromium/MySQL | Protected sequential journey | Actual acceptance/rejection and authoritative recovery | One journey passed in 33.2 seconds | Scoped Pass; [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536) |
| Proposed target, not selected | All target-dependent and remaining affected cases | To be approved | Not observed | Not run / blocked until target and scope authorized |

Keep historical and proposed records separate; no accessibility certification, service performance guarantee or production UAT approval follows from this evidence.

## Source and verification references

- [browser acceptance](Reference/browser-acceptance.md)
- [manual acceptance checklist](Reference/manual-acceptance-checklist.md)
- [TEST REPORT](Reference/Evidence-Summaries/02-Results/TEST-REPORT.md)
- [469791aa9689](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

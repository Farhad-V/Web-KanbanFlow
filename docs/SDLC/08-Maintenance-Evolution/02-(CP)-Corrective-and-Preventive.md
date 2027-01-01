# Corrective and Preventive (CP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Corrective maintenance and defect lifecycle

Current behavior is defined by source routes/policies and persisted data, not an optimistic UI state or old release notes. The historical October 10 owner-only membership amendment fixed manager remove/re-add escalation (DEC-003/PB-001). Keep old evidence; do not reopen earlier policy implicitly. Separate corrective code changes, new candidate verification and actual target rollout.

| Activity | Input / concrete action | Exit evidence |
| --- | --- | --- |
| Report and scope | Sanitized reproduction with exact revision, actual actor, workspace ancestry, browser/DB configuration, expected vs actual, initial state | Reproducible failing case or explicitly blocked; no invented production incident |
| Analyze | Trace invoked middleware/controller/policy, parent/owner membership, constraints, transaction/WIP and client state; preserve original failing evidence | Root cause, related consumers and affected invariants identified |
| Correct | Focused source change with reviewed authority, data handling and UI contract; avoid broad rewrites | Reviewable diff and explicit change scope |
| Regression | Add failing-before/passing-after assertion, positive and negative controls and persisted state; include engine/browser conditions if affected | Exact candidate relevant tests, independent CI and correct failure/commit effects |
| Release | Assess target config/migration/data impact and recovery; version approval separate | Target-specific authorized release decision, no implication from merge alone |
| Close | Record verified outcome, remaining limitations, owner and follow-up | Actual evidence linked to corrected source and, if deployed, target result |

![Maintenance correction and scoped closure](diagrams/maintenance.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/maintenance.puml).

## Preventive maintenance plan (check frequency to be approved)

| Area | Candidate action | Required verification / change boundary |
| --- | --- | --- |
| Dependency/runtime updates | Review locked Composer/npm packages and actual target PHP/Node/MySQL compatibility, advisory applicability and dependency diff | Rebuild and rerun affected tests, CI and browser; do not claim clean dependency audit without dated results |
| Authorization and membership | Keep DEC-003 owner-only, validate nested parent IDs, private board downstream summaries and removed actors | Positive and denied controls; actual data/exposure inspection |
| Ordering/transaction integrity | Review task/column moves/reorders, WIP and deletion effects; preserve existing MySQL harness | Scoped contention schedules and final persisted ordering/WIP/activity states |
| Session and SPA resilience | Verify actual trusted origins/cookies, network error vs auth expiry, optimistic update rollback | Client and real browser tests, current target configuration separately |
| Database and recovery | Review migration impacts and scoped credentials; keep protected backups and separately restore candidate-compatible fixtures | Restore integrity and approved operational recovery/retention; no live overwrite by default |
| Documentation and preview | Check actual source/diagram/link claims; distinguish static demo fixture from live app | Documentation validation and manual visual check; no backend behavior inferred from demo |

The current source CI provides scoped evidence: [Continuous Integration](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533), [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470), [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536), [Documentation checks](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198502). These are tests of a historical exact candidate, not operational maintenance commitments. Frequency, operator, service window and retention require approval; no recurring production process is asserted.

## Preventive issue tracking and closure

Classify corrective versus preventive tasks separately. High integrity/confidentiality defects get immediate appropriate escalation; known gaps such as broader role permutations, accessibility and target-specific backups remain tracked. Use a risk register and backlog criteria with reproducible symptoms, expected behavior, test, severity, dependency, candidate and corrective verification. A PR merge closes source work only; target deployment or incident resolution has independent proof.

## Source and verification references

- [maintenance](Reference/maintenance.md)
- [dependency and change management](Reference/dependency-and-change-management.md)
- [qa corrections 2026 10 10](../06-Testing/Reference/qa-corrections-2026-10-10.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

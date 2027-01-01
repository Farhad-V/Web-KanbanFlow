# Adaptive and Improvements (AI)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Adaptive change triggers and assessment

Engineering evolution responds to a verified user need, platform/dependency change, operational evidence, security issue or measured maintainability limitation rather than complexity for appearance. Preserve current Laravel modular monolith, SPA/API contracts, relational ownership, owner-only membership, board visibility, WIP/ordering, accessibility preferences and scoped notifications unless a reviewed requirement authorizes a change.

| Trigger | Assessment / proposed response | Acceptance evidence |
| --- | --- | --- |
| New platform/runtime version or dependency advisory | Determine real dependency and target applicability; inspect compatibility, migration risk and lockfile | Candidate lock alignment, impacted tests/browser/build and actual target upgrade assessment |
| New requested feature | Refine requirement ID/role/acceptance, decide explicit exclusions; assess privacy, data lifecycle and UX states | Updated requirements/backlog/traceability, source-specific tests and actual accepted behavior |
| Observed performance/reliability issue | Measure source/target workload, query or transaction contention and resource usage; prefer evidence-backed incremental improvements | Reproducible benchmark with controlled baseline, no integrity/exposure regressions |
| Security/authorization change | Clarify roles and direct/indirect authority; preserve original DEC-003/PB-001 evidence and evaluate API/downstream reads | Positive/negative stateful tests with post-revocation and persisted-state checks |
| User experience gap | Record actual affected screen/viewport/theme/input, reproduce and improve interaction/accessibility without diverging approved UI | Representative browser and manual accessibility checks; actual result instead of generic compliance |
| Operations/change control gap | Identify actual deployment target, backup recovery and handover requirements; rehearse isolated procedures | Approved target/operator and recovery/verification evidence, not assumed deployment |

![Dependency and maintenance change gates](diagrams/dependency-and-change-management.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/dependency-and-change-management.puml).

## Improvement backlog and prioritization method

| Existing ID / item | Current factual status | Recommended next concrete action |
| --- | --- | --- |
| PB-001 / DEC-003 | Owner-only membership correction implemented and retained in regressions | Preserve manager remove/re-add denials and valid owner controls at changed boundary |
| PB-002 | Core-journey guidance and scoped browser evidence exist; not every manual/assistive/browser case exercised | Prioritize uncovered role, comment, notification and accessibility scenarios against actual app |
| PB-003 | Database-only recovery rehearsal passes on exact candidate; target-specific backup/restore unestablished | Select approved target, protect key/backup and retention, exercise recovery with compatible scope |
| PB-004 | Source/diagram/link/claim consistency ongoing; documentation checker passes at baseline | Maintain one relevant figure placement, trace actual IDs, validate links and render/source metadata on each change |
| Existing scope exclusions | Anonymous sharing, file/PDF/export and password recovery not established product routes | Add only after requirements, risk/authority/data decisions and full acceptance plan |
| Operational gaps | No established live deployment/monitoring/SLA or capacity thresholds | Create target-specific readiness record, independent operational approval and measured baseline before assigning service targets |

Use [product backlog](../01-Project-Planning/Reference/Project-Management/product-backlog.md) and original decision/requirement sources as authoritative, not this table as a new completed sprint. Score candidate items qualitatively by confidentiality/integrity risk, user benefit, dependency, implementation effort, testability and recovery impact, then agree priority/owner rather than inventing budget/schedule or stakeholder sign-off.

## Maintenance feedback and technical debt review

1. Capture evidence and current behavior; record missing information explicitly.
2. Map backlog item to requirement, design decision, source and verification gaps; confirm ownership/scope.
3. Choose focused improvement and define expected state plus negative criteria; prefer preserving approved workflow.
4. Implement through reviewed change with tests and candidate-specific CI. Where relevant add real browser and engine verification.
5. Evaluate actual outcome against baseline; update traceability, known limitations and operational/rollback documentation. Separate code merge from target operation.
6. Retain original historical evidence; communicate actual status, residual risks, measurement limitations and next action.

Exact source coverage at this baseline is [Continuous Integration](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533), [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470), [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536), [Documentation checks](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198502). No future feature, dependency update, target deployment or production monitoring is executed by this plan.

## Source and verification references

- [dependency and change management](Reference/dependency-and-change-management.md)
- [KNOWN LIMITATIONS](Reference/Evidence-Summaries/02-Risks/KNOWN-LIMITATIONS.md)
- [product backlog](../01-Project-Planning/Reference/Project-Management/product-backlog.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

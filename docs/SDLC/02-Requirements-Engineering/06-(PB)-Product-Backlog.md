# Product Backlog (PB)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Existing product backlog and item state

The following IDs, dependencies and states come from the owning backlog. They are neither new sprint assignments nor blanket readiness claims. Historical PB-001 state is retained as recorded, with DEC-003 applied in current source.

| ID | Outcome | Dependency | State |
| --- | --- | --- | --- |
| PB-001 | Close the manager remove/re-add role-change loophole. | DEC-003 membership policy agreement. | Implemented locally; owner-only membership enforcement. |
| PB-002 | Provide verified user guidance for core journeys. | Agreed journeys and behavior; final membership guidance depends on PB-001. | Proposed. |
| PB-003 | Provide environment-specific, verified backup and recovery guidance. | Target environment, recovery decisions, and isolated test setup. | Proposed. |
| PB-004 | Keep documentation claims, links, sources, and previews consistent. | Changes to source, policy, paths, and releases. | Ongoing maintenance practice; no permanent completion claim. |

![Product backlog dependencies](../01-Project-Planning/Reference/Project-Management/diagrams/product-backlog.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](../01-Project-Planning/Reference/Project-Management/diagrams/product-backlog.puml).

## Refinement and prioritization gates

| Item | Acceptance / evidence expectation | Priority and dependency rationale |
| --- | --- | --- |
| PB-001 | Owner-only membership add/update/remove and manager bypass denial, persisted state unchanged; current membership loss rejects nested access. | Security-critical closed historical correction; reverify affected changes. |
| PB-002 | User guidance aligned with actual source, validated representative protected journey, explicit limitations. | Proposed; dependent on completed policy and observed UI behavior, not a scheduled sprint or acceptance. |
| PB-003 | Instructions for actual target, encrypted secret/key handling, data compatibility, documented backup restore and target RPO/RTO as agreed. | Proposed; historical isolated 19-table restore is useful but target operational policy/hosting pending. |
| PB-004 | Owning docs, diagrams, source/preview consistency, historical/current status and exact candidate evidence. | Ongoing maintenance; verify relevant change and preserve source records. |

An item is ready only when actor, access rules, observable outcome, negative path, prerequisites, method and evidence boundary are clear. A role-policy ambiguity blocks affected authorization work, WIP integrity requires engine-appropriate test, and target recovery waits for operational approval. No numeric ranking, effort estimate, sprint dates or staffing assignment was supplied.

## Backlog refinement workflow

1. Record observed problem and affected requirement/actor; exclude unrelated scope.
2. Identify access/integrity and user impact, dependencies, explicit accepted/rejected result and rollback.
3. Review feasibility, choose bounded item with actual decision authority; postpone unknown prerequisite rather than assume it.
4. Implement exact source change and record checks/gaps. Separate historical implementation, candidate verification, merge and release.
5. Update trace and documentation; retain superseded criteria and explicit pending items.

A roadmap direction, issue label or completed documentation is not proof of deployed behavior. Required failed/not-run checks remain gaps and prevent claiming affected acceptance. Proposed production rollout remains a separate decision.

## Source and verification references

- [product backlog](../01-Project-Planning/Reference/Project-Management/product-backlog.md)
- [backlog refinement](../01-Project-Planning/Reference/Project-Management/backlog-refinement.md)
- [definition of ready](../05-Implementation/Reference/Sprints/definition-of-ready.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

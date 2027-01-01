# Scope Statement and Work Breakdown Structure (SS-WBS)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Scope baseline

| Included | Explicit boundary |
| --- | --- |
| Registration, session login/logout and protected routes | Stateful SPA cookies/CSRF; no password reset or anonymous work access. |
| Workspaces, projects, boards and owner-only membership | Permission and ancestry checks; private board access adds creator/owner/manager condition while current membership is required. |
| Columns and tasks | Ordered resources, editing, movement, assignment, completion and active WIP capacity; rejected writes preserve valid state. |
| Comments/activity/notifications/analytics | Recipient and visible-resource scope; no external delivery guarantee. |
| Search, navigation and appearance | Accessible client discovery, filters, keyboard controls, responsive Light/Dark/System; no cross-device preference promise. |
| Engineering outputs | Architecture, migration-backed design, tests, exact candidate evidence, demo and documentation. |
| Excluded | File/PDF export or attachments, anonymous link sharing, password recovery, production infrastructure, measured SLA, commercial rollout. |

![Product scope boundary](Reference/Project-Definition/diagrams/scope-boundary-diagram.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Reference/Project-Definition/diagrams/scope-boundary-diagram.puml).

## Work-breakdown structure

The WBS codes organize outcomes; they are not historical issue IDs or assigned work estimates. Dependencies constrain sequencing even if changes are implemented incrementally.

| WBS | Work package / deliverable | Predecessor | Exit condition |
| --- | --- | --- | --- |
| 1.1 | Requirement/role baseline and DEC-003 | Charter | FR/UC/BR and denied operations traced. |
| 1.2 | Account/session foundation | 1.1 | Valid login/logout and expired/unavailable session checked separately. |
| 2.1 | Workspace model and membership | 1.2 | Owner-specific mutation, current-member view and manager bypass rejection. |
| 2.2 | Projects and public-within-workspace/private boards | 2.1 | Ancestry and visibility checked across direct/nested reads. |
| 3.1 | Ordered columns and WIP | 2.2 | Create/delete/move order and active capacity tested. |
| 3.2 | Task details, assignment and movement | 3.1 | Validation, allowed write, rejection, reload and contention checked. |
| 4.1 | Collaboration: comments and activity | 3.2 | Author permissions subject to current board/workspace scope. |
| 4.2 | Notification and analytics surfaces | 3.2, 4.1 | Current recipient/resource scope and refresh. |
| 5.1 | Navigation, theme/readability and interaction | 2–4 | Real application keyboard, narrow layout, session and rollback scenarios; demo distinct. |
| 6.1 | Candidate quality evidence | 1–5 | Exact backend/frontend/MySQL/browser/doc checks, residual risks identified. |
| 7.1 | Target release and recovery planning | 6.1 + operational approval | Environment and production gate reviewed; no assumed deployment. |
| 8.1 | Maintenance/change governance | 6.1 | Risk and issue evidence updated; operational owners/thresholds pending where unagreed. |

## Work-package completion criteria and dependencies

Each package links implementation and tests to baseline FR and SC; a source file alone is not a verified outcome. Membership/ancestry rules precede feature acceptance, because a positive task journey without negative authorization paths does not establish restricted-data protection. Workflow capacity requires both sequential tests and appropriate MySQL interleavings. User-facing work distinguishes actual authenticated application from offline prototype fixtures.

## Scope change control

Record requested change, affected actor and ownership boundary, excluded cases, dependencies, expected persisted result, failures, tests, and explicit agreement. Do not silently add commercial/public features or assume an operational decision from a roadmap. Any change to owner-only membership requires a new policy decision and direct/indirect denial regressions. Use PB-002 and PB-003 as proposed work, not scheduled or completed commitments.

## Source and verification references

- [scope and stakeholders](Reference/Project-Definition/scope-and-stakeholders.md)
- [product backlog](Reference/Project-Management/product-backlog.md)
- [PROJECT PLAN](Reference/Evidence-Summaries/01-Scope/PROJECT-PLAN.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

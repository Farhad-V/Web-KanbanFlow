# Stakeholder Requirements Specification (StRS)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Stakeholder actors and access boundaries

| Actor | Need and permission boundary | Key requirements |
| --- | --- | --- |
| Guest | Register/sign in; protected resources remain unavailable. | FR-01, SP-01 |
| Workspace owner | Workspace administration and owner-only membership add/remove/role change. | FR-02/03, BR-01–03 |
| Manager | Coordinate projects/boards under policy and visibility; cannot mutate membership even through indirect add/remove. | FR-04/05, BR-04–06 |
| Member | Contribute to permitted task/comment actions; cannot assume access to another person's private board. | FR-07–09, SP-03–05 |
| Viewer | Inspect permitted progress; mutation depends on action prohibition/rules. | FR-05/10/12 |
| Maintainer / operator | Review configuration, tests and recovery guidance; does not automatically acquire any application workspace role. | NFR-09/11/12, SP-10 |

![Current actor and authorization use cases](Diagrams/current-role-use-cases-dark.svg)

*Representative source-backed access scenarios; current membership, visibility, ancestry and operation-specific rules apply.* [Editable PlantUML source](Diagrams/current-role-use-cases-dark.puml).

## Existing story catalog

| Example | Actor need and benefit | Use-case/acceptance focus |
| --- | --- | --- |
| ST-01 | As an account user, I want to sign in so I can access permitted work | Session establishment, validation, protected access, expired-session feedback |
| ST-02 | As a workspace owner, I want controlled membership administration so access reflects agreed policy | Role/membership transitions, direct and indirect paths, revocation |
| ST-03 | As a permitted contributor, I want to move tasks so their workflow state reflects progress | Authorization, ordering, WIP rejection, rollback, reload persistence |
| ST-04 | As a permitted collaborator, I want comments and activity context so I can understand work | Visibility, authorship boundaries, removed-member access |
| ST-05 | As a permitted viewer, I want readable summaries so I can inspect available progress | Scoped aggregates, empty/error states, refreshed affected totals |
| ST-06 | As an interface user, I want readable appearance and keyboard controls so I can work in the chosen context | Light/dark/system behavior, focus, keyboard interaction, browser-local preference |

## Use-case catalog and role alternatives

| ID | Use case | Actor/access context | Relevant alternate path |
| --- | --- | --- | --- |
| UC-01 | Establish/end a session | Guest or authenticated account, as applicable | Invalid input, throttling, expired session |
| UC-02 | Inspect a workspace/project | Current workspace member | Removed membership or cross-workspace resource |
| UC-03 | Manage workspace settings | Owner, with applicable request guards | Unauthorized direct mutation |
| UC-04 | Manage membership | Workspace owner | Manager/member requests rejected; owner and current-member protections apply |
| UC-05 | Change a member role directly | Owner under the role-change policy | Manager update/add/remove rejected; persisted membership remains unchanged |
| UC-06 | Inspect permitted boards | Current member plus board visibility | Another user's private board unavailable to ordinary members |
| UC-07 | Manage permitted project/board | Applicable owner/manager rules and resource guards | Invisible board, invalid ancestry, rejected mutation |
| UC-08 | Contribute to tasks/comments | Action-specific role, authorship, and visibility checks | Validation, removal, stale state, and WIP rejection |
| UC-09 | Inspect summaries/activity | Permitted resource context | Restricted data excluded from nested/aggregate responses |

## Stakeholder interaction, conflict and resolution

Current membership is a prerequisite across ordinary work viewing; for private boards creator/owner/manager conditions do not override removal. Authorship is insufficient after loss of board/workspace access. Owner authority for membership is a selected policy (DEC-003), not delegation to managers. The prior manager remove/re-add path is closed in source by PB-001. Changes to that authority need explicit decision and direct/indirect tests. A user-facing hidden action or narrow navigation is not a permission barrier.

An example journey from ST-03/UC-08: actor with valid session and permitted board selects existing task, requests another position or column, server verifies hierarchy/current state and WIP, then returns accepted persisted change. Alternatives: full active destination rejects and visible state rolls back; stale or wrong-context requests reject; session failure provides recovery rather than showing protected data. The expected outcome must be tested separately using API, keyboard and reload.

## Elicitation and validation

The catalog reflects repository product requirements, not fictitious interview results. Refine proposed work from observed failure or user request with actual stakeholder approval; record role, data boundary, before/after state and negative path. Current scope is captured in FR catalog; exact candidate evidence in RTM/STLC. Viewer/operator rights should not be inferred beyond implemented endpoint rules.

## Source and verification references

- [roles and use cases](Reference/roles-and-use-cases.md)
- [user stories and use cases](Reference/user-stories-and-use-cases.md)
- [scope and stakeholders](../01-Project-Planning/Reference/Project-Definition/scope-and-stakeholders.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

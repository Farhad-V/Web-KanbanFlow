# System Proposal (SP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Proposed direction and design constraints

Keep the current modular Laravel API, Sanctum SPA sessions, React/TypeScript UI and relational database. Authority for permission, nested resource context, WIP and ordered records remains server-side. Existing app functionality is demonstrated within bounded source/CI evidence; current proposed improvement is strengthening acceptance and deployment readiness, not introducing an unapproved new framework or provider.

| Decision or concern | Recorded state | Recommendation / next acceptance boundary |
| --- | --- | --- |
| DEC-001 naming | KanbanFlow product / Web-KanbanFlow repo implemented. | Retain naming and consistent references. |
| DEC-002 themes | Browser-local Light/Dark/System implemented. | Retain local preference and keyboard/readable states; no shared/account-wide sync claim. |
| DEC-003 membership | Owner-only mutations selected 2026-10-10; direct + indirect manager bypass closed PB-001. | Reverify denied direct/add/remove paths and persisted role when affected. |
| Data integrity | Current transaction/locking source plus isolated MySQL six competing schedules at prior SHA. | Preserve source rules and rerun affected contention and browser rollback; no general workload guarantee. |
| PB-002 user guidance | Proposed. | Verify actual protected user journeys; distinct static demo and fixtures. |
| PB-003 operational recovery | Proposed target-specific guidance. | Target config/backup/key/retention/recovery policy and approved rehearsal. |
| PB-004 docs | Ongoing. | Maintain source, diagram, link and exact evidence consistency. |

## Target proposal and alternatives

A proposed production target would require a compatible runtime, secure same-site/stateful origin configuration, application secrets and database access controls, protected backups, explicit load and recoverability criteria, observability and authorized deployment process. Alternatives include retaining a development/portfolio-only instance or deferring operational rollout until criteria are agreed. No selected host, operational SLA, staff, retention schedule or budget is recorded; do not infer them from a static GitHub Pages demo or stable source release.

![Proposed system evolution and decision boundaries](Diagrams/proposed-system-evolution-dark.svg)

*Proposed target and decision boundaries; not approved or deployed.* [Editable PlantUML source](Diagrams/proposed-system-evolution-dark.puml).

## Open decisions and expected evidence

Define actual target, cookie/TLS/origins, data retention and deletion policy, RPO/RTO, workload metric and threshold, support responsibility, and release version/approval. Clarify future UX/security behavior from observed issue and current source. Explicitly exclude file/PDF/export, anonymous sharing, password recovery and other unsupported scope unless new requirements are approved. Do not treat analysis recommendation, investigation, passed CI or publication as production acceptance.

## Validation sequence

Trace proposed changes to affected FR/NFR/SP, role and BR, define accepted/rejected result, assess compatibility and data migration, implement bounded source change, check exact candidate and residual risks. Before target deployment require specific operational approval and evidence. Keep historical evidence tied to its exact SHA; reproduce when conditions or source change.

## Source and verification references

- [analysis decisions and open questions](Reference/analysis-decisions-and-open-questions.md)
- [design decisions and tradeoffs](../04-System-Design/Reference/design-decisions-and-tradeoffs.md)
- [decision register](../01-Project-Planning/Reference/Project-Management/decision-register.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

# Schedule and Budget Plan (SBP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Dependency-based schedule

Planning is outcome-driven; no approved dates, person-day allocations, or budget appear in the baseline. Use the actual historical [milestone records](Reference/Project-Management/milestones.md) for prior delivery, not reconstructed timesheets.

| Increment | Prerequisite | Checkpoint / done criteria |
| --- | --- | --- |
| Requirement and ownership baseline | Charter | FR/UC/BR and permission alternatives resolved where needed. |
| Authentication and resource hierarchy | Requirement baseline | Session flow and access rules verified before nested features. |
| Board workflow and ordered columns/tasks | Resource hierarchy | Position, WIP and persisted acceptance and denial checked. |
| Collaboration and summary views | Protected workflow | Scoped comments, activity, assignment notification and analytics. |
| Interface and quality hardening | Affected behavior ready | Browser keyboard/session/theme and exact CI evidence. |
| Release readiness | Complete required evidence | Candidate identity, residual risks, target config and recovery gate. |
| Operational rollout | Explicit approval and environment | Target smoke/recovery measurements; not scheduled in current baseline. |

## Historical milestone gates

| Milestone | Recorded outcome | Evidence |
| --- | --- | --- |
| 5 | Collaboration and activity | Historical PRs #26–#29; commit cc326c6. |
| 6 | Notifications | Historical PRs #30–#31; commit b02b0b5. |
| 7 | Analytics and task assignment | Historical PRs #33–#35; commit 1e85e85. |
| 8 | CI and release readiness | Historical PR #37; commit a09155d. |

The milestone record documents earlier source changes, not verified dates of production use. Published versions v1.0.0, v1.0.1, v1.0.2, v1.1.0, v1.1.1 and v1.2.0 represent recorded source/publication baselines; an untagged commit remains a candidate.

![Milestone and release evidence boundaries](Reference/Project-Management/diagrams/milestones.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Reference/Project-Management/diagrams/milestones.puml).

## Budget and resource planning

| Cost category | Estimate basis | Status |
| --- | --- | --- |
| Implementation | Accepted work packages × measured effort/rate | Unset; no recorded contracted hours/rate. |
| QA | CI runner use, disposable MySQL, browser run and review time | Existing historical runs; no agreed cost cap. |
| Infrastructure | Target CPU/RAM/storage, database, TLS/domain/backup, support | Unapproved target; no selected provider or capacity guarantee in this plan. |
| Recovery | Retention, isolated restore, operator availability | Target RPO/RTO and restore cost pending. |
| Maintenance | Defect response, upgrades and periodic review | No staffed SLA or staffing allocation recorded. |

Before target rollout, document actual cost ceiling, chosen hosting, storage/backup need, maintenance responsibilities and recovery objective. Preserve the difference between development tooling and recurring operational spend.

## Replanning triggers

Block dependent work if membership policy or scope is unclear, candidate evidence fails, database interleaving reveals inconsistency, browser usability breaks, or target environment is unapproved. Split work by observable outcome, reassess prerequisites, and explicitly record revised expectation before a commitment.

## Source and verification references

- [roadmap](Reference/Project-Management/roadmap.md)
- [sprint planning](../05-Implementation/Reference/Sprints/sprint-planning.md)
- [milestones](Reference/Project-Management/milestones.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

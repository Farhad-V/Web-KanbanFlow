# Risk Quality and Communication Plan (RQCP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Risk register and response

Existing identifiers and control expectations are preserved from the source catalog. Likelihood scores, owners and SLA are not invented.

| ID | Risk and trigger | Potential impact | Response and verification | Current position |
| --- | --- | --- | --- | --- |
| R-01 | Regression allowing a manager to remove/re-add a member with a different role | Could bypass owner-only role changes if mutation authority regresses. | Preserve owner-only backend mutations and direct/indirect regression checks. | Mitigated locally by DEC-003/PB-001; candidate checks remain required. |
| R-02 | Frontend/backend hosts, cookies, or stateful origins disagree | Sign-in or authenticated actions fail. | Review environment configuration; verify registration, login, logout, expired sessions, and existing-session redirects. | Configuration-sensitive boundary; earlier defaults were corrected in v1.0.2. |
| R-03 | Concurrent task or column changes contend for positions or WIP capacity | Invalid ordering, stale updates, or excess active work. | Preserve transactional enforcement and stale-state checks; run relevant regression and isolated MySQL contention scenarios. | Requires targeted checks when affected; SQLite alone is insufficient. |
| R-04 | A mutation fails after an optimistic UI update | User sees a rejected change as accepted. | Verify clear feedback, rollback, cache refresh, and persisted state after reload. | Verify affected mutation paths. |
| R-05 | Access checks are missing on nested resources or visibility-sensitive feeds | Unauthorized information disclosure or modification. | Verify workspace membership, private-board visibility, and task/comment access through backend requests. | Security-critical regression boundary. |
| R-06 | Keyboard, mobile, focus, or theme regressions occur | Users cannot complete core interactions reliably. | Exercise keyboard dialogs and movement, focus restoration, narrow layouts, and theme persistence. | Browser checks required when affected. |
| R-07 | Data is lost or configuration becomes incompatible during operation | Work cannot be recovered or services become unavailable. | Preserve configuration and data, assess upgrade compatibility, and verify backup/restore procedures in isolation. | Production recovery objectives and demonstrated restore evidence are not established here. |
| R-08 | Documents, diagram previews, and release claims drift from source | Users or operators follow misleading guidance. | Check links, source/preview consistency, release identity, and historical versus fresh evidence. | Ongoing maintenance responsibility. |
| R-09 | Capacity or availability is assumed without measurement | Deployment expectations exceed demonstrated behavior. | Agree targets and measure in the intended environment before commitments. | No numerical guarantees established. |

## Quality gates and communication plan

| Gate | Relevant evidence | Action if not satisfied |
| --- | --- | --- |
| Requirements/authorization | FR-03/05, SC-03, DEC-003, policy and direct/nested denial tests | Block affected work; resolve role/ancestry and verify unchanged persisted membership/state. |
| Integrity | SC-02/04, transaction/locking tests and isolated MySQL interleavings | Reproduce using actual DB engine; avoid claiming SQLite verifies lock behavior. |
| Interface recovery | SC-06/07, failed mutation, keyboard, viewport/theme/session tests | Preserve visible rollback and reload proof; do not rely on static snapshots alone. |
| Engineering | SC-08, exact SHA, CI run/job and result | Failed, skipped or missing required criteria block acceptance. |
| Documentation | SC-09, links, PlantUML, current source trace | Repair broken links, reconcile historical vs current claims, retain evidence. |
| Operational | SC-10, target, secure configuration, recovery rehearsal, smoke | Deployment is blocked without separate approval and target evidence. |

The prior exact candidate 469791aa9689 passed six competing MySQL schedules, restored 19 tables with row counts/digests, and ran one protected browser scenario containing eight awaited steps. This narrows particular risks at that candidate only; it is not proof of operational readiness, all interleavings, browser coverage, or production recovery.

![Risk-based quality review](Reference/Project-Management/diagrams/quality-and-risk-plan.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](Reference/Project-Management/diagrams/quality-and-risk-plan.puml).

## Communication and decision cadence

| Trigger | Recipient / responsible role | Required content |
| --- | --- | --- |
| Scope or policy ambiguity | Repository owner / affected engineer | Decision question, affected scope, valid alternatives, rationale and impact; no assumed approval. |
| Failed regression or exposure | Maintainer and owner | Exact candidate, redacted repro, expected/observed, affected actors/data, containment proposal. |
| Merge candidate | Reviewer/owner | Changes, checks and limitations; no automatic release claim. |
| Target release proposal | Owner/operator roles (actual assignments pending) | Environment, recovery and migration details, go/no-go and explicit approval. |
| Documentation maintenance | Maintainer | Source/diagram/link review and corrected inaccurate evidence references. |

Do not send real secrets, raw customer data, or session credentials in commits and screenshots. Proposed escalation contacts and operational response times require explicit approval; no staffed support function is claimed. Preserve superseded decisions and failed checks as historical evidence.

## Source and verification references

- [RISK REGISTER](Reference/Evidence-Summaries/02-Risks/RISK-REGISTER.md)
- [quality and risk plan](Reference/Project-Management/quality-and-risk-plan.md)
- [decision register](Reference/Project-Management/decision-register.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

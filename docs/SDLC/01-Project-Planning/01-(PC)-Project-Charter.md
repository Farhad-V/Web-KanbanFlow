# Project Charter (PC)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Product need, outcome and scope

KanbanFlow addresses fragmented task ownership and progress by placing work inside a workspace → project → board → column → task hierarchy. It is an independently developed portfolio application, not a contracted customer rollout. Work visibility and movement need to be reliable even when access is restricted or another operation changes ordering.

| Outcome | Observable result | Boundary |
| --- | --- | --- |
| Organize shared work | Authorized users create or open a workspace, project and board, save work and find it later. | Current membership and visibility, not public internet sharing. |
| Make progress visible | Ordered columns, task details, assignees and completion status support visual work tracking. | Active-only WIP limits enforce capacity; no predictive delivery promise. |
| Support collaboration | Permitted comments, activities, assignment notifications and summaries support coordination. | Private boards and downstream data stay unavailable to unauthorized actors. |
| Demonstrate quality | Candidate-specific automated checks, browser and database evidence substantiate meaningful paths. | Neither prototype nor passing CI is operational acceptance. |

![Product problem and response](Reference/Project-Definition/diagrams/project-problem-statement.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Reference/Project-Definition/diagrams/project-problem-statement.puml).

## Accountability and constraints

Repository owner controls scope changes, merge/release acceptance and target deployment approval. Implementation and verification responsibilities are roles, not an asserted staffing arrangement. Workspace owner, manager, member and viewer are application actors; their role does not imply engineering or infrastructure responsibility. Deployment access and live user data require separate authority.

Scope excludes anonymous sharing, PDF/file export, password-recovery workflows and production service commitments. Browser-local appearance preference is not an account-wide collaboration feature. No customer availability target, budget, committed schedule or production hosting capacity has been established.

## Success and acceptance criteria

These are source-defined identifiers and observable criteria, not invented new objectives. SC-10 remains an operational decision boundary, not a completed stage.

| ID | Criterion | Passing observation | Required evidence |
| --- | --- | --- | --- |
| SC-01 | Workspace-to-task journey | An authorized user can create or open the permitted hierarchy and save a task. | Browser journey and relevant backend checks. |
| SC-02 | Persistent state | Accepted edits, assignments, and moves remain correct after refresh. | Saved-record assertions and refresh observations. |
| SC-03 | Authorization | Resource access follows the agreed membership and visibility policy, including rejected direct requests. | Backend authorization regression checks; R-01 must be closed before claiming the owner-only rule is complete. |
| SC-04 | WIP and ordering | Applicable limits reject invalid moves; ordered records remain valid under relevant competing operations. | Backend tests, browser rollback, and isolated MySQL contention evidence. |
| SC-05 | Collaboration | Permitted users can inspect saved comments, activity, and relevant notifications; denied users cannot. | Collaboration journeys and access checks. |
| SC-06 | Failure recovery | Validation, session, connection, and server failures produce understandable feedback without false saved state. | Affected error and retry scenarios. |
| SC-07 | Usability and accessibility | Core affected journeys work with a keyboard and narrow layouts; themes remain readable and preferences persist. | Browser evidence tied to the changed views. |
| SC-08 | Engineering checks | Relevant backend tests, frontend lint, type checks, and build pass for the candidate. | Exact commands, CI result, tested commit, and environment. |
| SC-09 | Documentation correctness | Referenced files exist and diagrams and claims match their sources. | Link checks, PlantUML rendering, and scoped review. |
| SC-10 | Operational readiness | Deployment and recovery requirements are defined and demonstrated for the target environment before operational claims. | Authorized deployment checks and isolated recovery evidence. |

## Change and exit decision

Before a change, identify affected FR/BR, policy decision, dependency, intended outcome, and acceptance evidence. If behavior changes, revise the owning requirement with decision history. A candidate is eligible for review after relevant direct and negative paths are checked; a failed/blocked required criterion prevents an acceptance claim. Source publication or merge is separate from target release approval and smoke verification.

## Deliverables and ownership

The eight numbered phases organize requirements, decisions, design and verification evidence. Reference directories preserve historical material; canonical documents consolidate current project intent. The [scope/WBS](02-%28SS-WBS%29-Scope-Statement-and-Work-Breakdown-Structure.md) gives work-package boundaries; [risk plan](04-%28RQCP%29-Risk-Quality-and-Communication-Plan.md) gives risk controls and escalation; the [RTM](../02-Requirements-Engineering/05-%28RTM%29-Requirements-Traceability-Matrix.md) connects actual requirement IDs to source and checks.

## Source and verification references

- [overview and goals](Reference/Project-Definition/overview-and-goals.md)
- [project problem statement](Reference/Project-Definition/project-problem-statement.md)
- [decision register](Reference/Project-Management/decision-register.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

# KanbanFlow Backlog Refinement

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose

Refinement turns a candidate improvement or defect into work with a clear user outcome, scope, dependencies, and verification criteria. It reduces uncertainty before implementation without inventing estimates, approval, or delivery commitments.

This is a working process. No mandatory meeting cadence, named product owner, capacity baseline, or scheduling authority is established here. Actual decisions and assignments must be recorded when agreed.

## Inputs

- User feedback, reproducible defects, or a proposed capability.
- The [product backlog](product-backlog.md) and [roadmap](roadmap.md).
- Current source behavior, relevant tests, and published release evidence.
- [Product scope](../Project-Definition/scope-and-stakeholders.md), constraints, and known risks.
- Open policy questions in the [decision register](decision-register.md).

A suggestion is a candidate, not proof that the problem is validated or the change approved.

## Item record

| Field | What to capture |
| --- | --- |
| Identifier and title | Stable reference and concrete outcome. |
| Problem and evidence | User need or reproducible failing behavior; distinguish hypotheses from observations. |
| Affected users | Roles and permitted journeys affected. |
| Current and desired behavior | Before/after behavior without prescribing unnecessary implementation detail. |
| Scope and exclusions | Resources, interfaces, and changes included or excluded. |
| Acceptance criteria | Observable results, including relevant failures and denied actions. |
| Dependencies and decisions | Missing policy, environment, interface, or prerequisite work. |
| Risks and checks | Data, permission, concurrency, usability, and compatibility boundaries. |
| State and next action | Proposed, needs clarification, blocked, or ready with an explicit next step. |
| Owner and estimate | Actual agreed values, or unassigned/not estimated. |

## Refinement steps

### 1. Establish the problem

For a defect, record the trigger, expected result, actual result, and authorized reproduction environment. For a feature, state who needs the outcome and what evidence supports it. Do not treat a preferred implementation as the user problem.

### 2. Confirm scope

Identify affected workspace, project, board, task, or membership behavior. Check whether the change fits the current scope or requires an explicit scope decision. State exclusions so adjacent improvements do not silently enlarge the item.

### 3. Inspect dependencies and policy

Trace relevant source, API, data, and tests. Resolve ambiguous role rules before implementing enforcement. Record operational dependencies such as consistent session origins or an isolated database for contention checks.

### 4. Split into coherent outcomes

Prefer changes that can be reviewed and verified independently. Preserve dependencies between policy, backend enforcement, interface feedback, and documentation. Avoid splitting an item into pieces that leave the accepted user outcome incomplete.

### 5. Define acceptance criteria

Describe observable behavior for normal actions and the relevant invalid, denied, stale, or failed requests. Include persistence after refresh, ordering/WIP integrity, keyboard behavior, and rollback when affected.

### 6. Select verification

Choose the smallest checks that demonstrate the criteria, then broaden according to risk. Backend SQLite tests do not prove MySQL contention. Frontend lint/build do not prove user journeys or accessibility. Record any required check that cannot yet run.

### 7. Review priority and readiness

Consider user impact, security, integrity, dependencies, and uncertainty. Record the agreed priority without presenting it as a statistical risk score. Mark the item ready only when readiness criteria are met; scheduling remains a separate decision.

## Ready, blocked, and deferred states

| State | Meaning | Next action |
| --- | --- | --- |
| Needs clarification | Outcome or scope is ambiguous. | Obtain the missing requirement or evidence. |
| Blocked | A required policy, prerequisite, or environment is missing. | Record the blocker and decision/action needed. |
| Ready | Scope, acceptance, dependencies, and verification are understood. | Consider selection against an agreed goal and capacity. |
| Deferred | The item is intentionally not selected now. | Record the reason and revisit trigger. |

Readiness is not completion, release authorization, or a promised delivery date. Use the [definition of ready](../../../05-Implementation/Reference/Sprints/definition-of-ready.md) and [definition of done](../../../05-Implementation/Reference/Sprints/definition-of-done.md) consistently.

## KanbanFlow example: manager membership loophole

The original problem was that managers could remove and re-add members with another role to bypass owner-only direct role changes. It is recorded as PB-001 and DEC-003 in the existing backlog and decision register.

### Recorded membership decision

DEC-003 selected owner-only additions, removals, and role updates on 2026-10-10. Managers retain project/board management; any future membership delegation requires an explicit safe policy.

### Regression criteria for the selected policy

- Only owners can update roles or add/remove members; managers are denied.
- Removal and re-addition cannot bypass those same rules.
- Requests are checked in the backend even when sent without frontend controls.
- Current membership, denied users, and applicable owner protections are covered.
- Rejected operations leave persisted membership unchanged and produce clear feedback.

The 2026-10-10 QA correction records implementation and regression evidence for PB-001. Recheck these criteria when membership authority changes; historical results do not verify a new candidate.

## Priority and estimation boundaries

Use observed impact and dependencies to prioritize. Estimate only when the team chooses a method and records actual estimates. No story points, velocity, dates, or staffing are inferred from repository history.

Security and data-integrity issues deserve explicit review, but this document does not silently approve new scope or impose a release decision.

## Outputs and traceability

A refined item has a clear outcome, acceptance criteria, dependencies, state, and planned evidence. Link decisions and later implementation/check records through [traceability](traceability.md).

Update affected documentation when behavior changes, using [documentation traceability](documentation-traceability.md). Record new follow-up items rather than hiding unfinished criteria.

## Review checklist

- Is the problem supported by evidence or clearly marked hypothetical?
- Are affected roles, scope, and exclusions explicit?
- Are policy and data dependencies resolved or visibly blocked?
- Can acceptance criteria be demonstrated in an authorized environment?
- Are failure and permission boundaries covered where relevant?
- Are priority, owner, estimate, and scheduling claims actually agreed?
- Does the item support a coherent user outcome?

## PlantUML diagram

![KanbanFlow backlog refinement](diagrams/backlog-refinement.png)

[Editable source](diagrams/backlog-refinement.puml)

```plantuml
@startuml
skinparam backgroundColor #0B1422
skinparam defaultFontName SansSerif
skinparam defaultFontColor #E8F3FF
skinparam defaultFontSize 14
skinparam shadowing false
skinparam ArrowColor #7DD3FC
skinparam ArrowFontColor #DCEBFA
skinparam lineColor #7DD3FC
skinparam stereotypeFontColor #E8F3FF
skinparam TitleFontColor #67E8F9
skinparam CaptionFontColor #A5C3DF
skinparam noteBackgroundColor #24384F
skinparam noteBorderColor #FBBF24
skinparam noteFontColor #F1F7FF
skinparam packageBackgroundColor #122237
skinparam packageBorderColor #60A5FA
skinparam packageFontColor #93C5FD
skinparam actorBorderColor #67E8F9
skinparam actorFontColor #E7F5FF
skinparam usecaseBackgroundColor #163C4A
skinparam usecaseBorderColor #67E8F9
skinparam usecaseFontColor #F3FAFF
skinparam classBackgroundColor #18364F
skinparam classBorderColor #60A5FA
skinparam classFontColor #F1F7FF
skinparam classAttributeFontColor #D9EAFE
skinparam classStereotypeFontColor #93C5FD
skinparam classFontStyle bold
skinparam componentBackgroundColor #173E4A
skinparam componentBorderColor #67E8F9
skinparam componentFontColor #F2F9FF
skinparam rectangleBackgroundColor #1A344D
skinparam rectangleBorderColor #60A5FA
skinparam rectangleFontColor #EAF6FF
skinparam databaseBackgroundColor #40304D
skinparam databaseBorderColor #C084FC
skinparam databaseFontColor #F6EAFE
skinparam nodeBackgroundColor #18364F
skinparam nodeBorderColor #60A5FA
skinparam nodeFontColor #EAF6FF
skinparam artifactBackgroundColor #174A43
skinparam artifactBorderColor #5EEAD4
skinparam artifactFontColor #F0FDFA
skinparam activityBackgroundColor #163C4A
skinparam activityBorderColor #67E8F9
skinparam activityFontColor #F0FAFF
skinparam activityDiamondBackgroundColor #4B3651
skinparam activityDiamondBorderColor #C084FC
skinparam activityDiamondFontColor #FAF0FF
skinparam activityStartColor #5EEAD4
skinparam activityEndColor #5EEAD4
skinparam stateBackgroundColor #1B3C52
skinparam stateBorderColor #7DD3FC
skinparam stateFontColor #EAF6FF
skinparam stateStartColor #5EEAD4
skinparam stateEndColor #5EEAD4
skinparam sequenceParticipantBorderColor #7DD3FC
skinparam sequenceParticipantBackgroundColor #163C4A
skinparam sequenceParticipantFontColor #F3FAFF
skinparam sequenceLifeLineBorderColor #5D85AA
skinparam sequenceArrowColor #7DD3FC
skinparam sequenceArrowFontColor #E8F3FF
skinparam sequenceGroupBorderColor #A78BFA
skinparam sequenceGroupHeaderFontColor #E9D5FF
skinparam sequenceGroupBackgroundColor #20324B
skinparam sequenceDividerBackgroundColor #24384F
skinparam sequenceDividerFontColor #E8F3FF
skinparam responseMessageBelowArrow true
skinparam entityBackgroundColor #18364F
skinparam entityBorderColor #60A5FA
skinparam entityFontColor #EAF6FF
skinparam interfaceBackgroundColor #174A43
skinparam interfaceBorderColor #5EEAD4
skinparam interfaceFontColor #E8F3FF
skinparam legendBackgroundColor #20324B
skinparam legendBorderColor #A78BFA
skinparam legendFontColor #F1F7FF

title KanbanFlow Backlog Refinement
start
:Capture user problem and evidence; <<#1D4060>>
:Clarify scope, data, and permissions; <<#40345C>>
if (Policy or dependency unresolved?) then (yes)
 :Record decision and blocker; <<#174A43>>
 :Keep item out of implementation selection; <<#1D4060>>
else (no)
 :Split into verifiable outcomes; <<#1D4060>>
 :Define acceptance and checks; <<#1D4060>>
 :Review risks and priority; <<#51402C>>
 :Mark ready when criteria are met; <<#1D4060>>
endif
stop
@enduml
```
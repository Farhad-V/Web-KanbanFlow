# KanbanFlow Definition of Ready

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

An item is Ready for sprint selection when its user problem, intended outcome, scope, acceptance criteria, dependencies, and verification approach are sufficiently clear to begin the agreed work. Readiness reduces avoidable uncertainty; it does not require every implementation detail to be designed in advance.

This is a planning gate, not a claim that current backlog candidates already meet it. Ready does not mean selected, implemented, verified, released, or deployed. Use the [Definition of Done](definition-of-done.md) to assess completion after work occurs.

## Readiness criteria

| Criterion | What to establish | Record |
| --- | --- | --- |
| User need | Who is affected and what problem should change | Problem and intended outcome |
| Scope | Included behavior and explicit exclusions | Bounded item description |
| Acceptance | Observable success and relevant rejection/failure behavior | Criteria that can be checked |
| Permissions | Relevant roles, access boundaries, and policy decisions | Rules or linked unresolved decisions |
| Data | Persistence, integrity, sensitive data, and migration effects | Applicable constraints and risks |
| Compatibility | Affected clients, configuration, dependencies, or upgrades | Known impact and assumptions |
| Dependencies | Required decisions, access, services, and preceding work | Owner, condition, and status |
| Verification | Feasible checks in an authorized environment | Scenarios, evidence plan, and limitations |
| Capacity | Work can reasonably fit the agreed planning context | Estimate or sizing rationale if used |

Apply the criteria proportionately. For a documentation item, identify the owning document, factual sources, link checks, and any diagram update. For an authorization change, identify roles, direct requests, and data visibility boundaries. Do not invent estimates, staffing, or available environments to make an item appear ready.

## Write observable acceptance criteria

State a trigger, relevant conditions, and expected result. Include failure behavior when it affects correctness or user trust. Separate the requested outcome from a suggested implementation.

For example, a proposed task-movement item could require that a rejected move restores the visible source/destination lists and that reload confirms the original persisted state. This is an example criterion, not a new scheduled item or fresh evidence of current behavior.

Avoid vague criteria such as “works well” or “improve security.” Specify what a reviewer can observe, which roles or states apply, and what remains outside scope. Link related requirements through [traceability](../../../01-Project-Planning/Reference/Project-Management/traceability.md).

## Dependencies and unresolved questions

| Condition | Readiness treatment |
| --- | --- |
| A required policy decision is missing | Keep dependent enforcement work Blocked until the rule is agreed. |
| Required test access or environment is unavailable | Record the limitation and next action; do not assume verification can occur. |
| Implementation detail can be resolved within bounded work | Record the assumption or investigation step and its effect on acceptance. |
| Scope is too large or mixes independent outcomes | Split during refinement and retain dependency links. |
| Required preceding work has a clear completion condition | Record the dependency and assess whether it prevents starting the selected scope. |

DEC-003/PB-001 records implemented owner-only membership enforcement in the [decision register](../../../01-Project-Planning/Reference/Project-Management/decision-register.md) and [product backlog](../../../01-Project-Planning/Reference/Project-Management/product-backlog.md). Future delegation requires an explicit safe policy before dependent enforcement work is ready.

A bounded investigation can be ready even when the implementation it informs is not. Define its question, scope, expected decision/evidence output, and stopping point. Completing investigation does not automatically resolve policy or implement the resulting feature.

Assign dependency follow-up to an agreed person. If responsibility is unknown, record it as unassigned and make ownership agreement a next action. Elapsed time or a planning entry does not constitute approval.

## Verification feasibility

Choose checks according to the [quality and risk plan](../../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) and the affected behavior. Identify whether evidence needs automated tests, browser observations, database experiments, or documentation review.

- Backend checks should identify relevant validation, authorization, and persistence behavior.
- Frontend checks should include affected interaction and failure feedback where applicable.
- Locking changes may require isolated MySQL contention checks; SQLite results do not establish that behavior.
- Documentation checks should include source accuracy, relative links, and readable diagram previews.
- Configuration or upgrade work should identify actual environment assumptions without including secrets.

Record what the environment can and cannot demonstrate. Use the [verification template](../../../07-Deployment-Release/Release-History/verification-template.md) for eventual results, while keeping this readiness assessment a plan. Existing historical release test counts do not verify a proposed candidate.

## Copyable readiness record

Replace placeholders with agreed facts; this template is not evidence of an actual readiness decision.

```text
Item and user problem:
Intended outcome:
Scope and exclusions:
Acceptance criteria:
Relevant permissions and policy references:
Data and compatibility implications:
Dependencies, conditions, and agreed owners:
Assumptions and unresolved questions:
Verification scenarios and authorized environment:
Capacity or sizing rationale, if used:
Readiness decision, date, and responsible person:
Next action if not ready:
```

For a detailed review, record criterion states:

| Criterion | Assessment | Evidence or decision reference | Gap and next action |
| --- | --- | --- | --- |
| Actual criterion | Satisfied / unresolved / justified not applicable | Actual source or pending | Explicit action or none identified |

Use an actual decision date. Do not infer sign-off from repository commits or fill missing fields with invented reviewers or outcomes.

## Selection and state transitions

Refine Proposed items using the [backlog refinement guide](../../../01-Project-Planning/Reference/Project-Management/backlog-refinement.md). Mark an item Ready when its applicable readiness criteria are met. Use Blocked when an identified dependency prevents required progress, and record it through [daily progress and blockers](daily-progress.md).

Selection during [sprint planning](sprint-planning.md) also considers the goal, priorities, and actual capacity. Readiness does not guarantee selection or a delivery date. Record selected work in the [sprint backlog](sprint-backlog.md) and preserve exclusions and dependencies.

If scope, policy, or dependencies change, reassess readiness rather than relying on the original label. Keep material decisions and their impact visible. Avoid adding unrelated work silently to a selected item.

## Readiness review checklist

- The outcome and user problem are concrete.
- Scope is bounded and exclusions are explicit.
- Acceptance criteria are observable, including relevant failures.
- Permission, data, and compatibility implications are assessed.
- Blocking decisions and dependencies are resolved or clearly prevent selection.
- Verification is feasible and authorized; limitations are recorded.
- The proposed work fits the agreed planning context without invented capacity.
- The decision and next action are recorded with real ownership where agreed.

Readiness does not authorize release publication, deployment, or data operations. Those require their own decisions and checks, described in the [release index](../../../07-Deployment-Release/Release-History/README.md).

## Maintenance and related guidance

Review criteria when recurring ambiguity or verification gaps reveal a planning weakness. Record material changes in the decision register and apply them openly to future assessments. Preserve historical readiness records and label later corrections.

See the [sprint index](README.md), [management sprint workflow](../../../01-Project-Planning/Reference/Project-Management/sprint-workflow.md), and [Definition of Done](definition-of-done.md). Maintain diagram source, embedded block, and preview together using the [diagram guide](../../../../diagram-guide.md).

## Readiness decision diagram

![KanbanFlow readiness assessment and handling of blocking questions](diagrams/definition-of-ready.png)

[PlantUML source](diagrams/definition-of-ready.puml)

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

title KanbanFlow Definition of Ready
start
:Describe need, outcome, and boundaries; <<#1D4060>>
:Define observable acceptance criteria; <<#1D4060>>
:Assess permissions, data, and compatibility; <<#40345C>>
:Identify dependencies and verification environment; <<#1D4060>>
if (Blocking questions resolved?) then (yes)
 :Record readiness decision and evidence; <<#174A43>>
 :Mark item Ready for selection; <<#1D4060>>
else (no)
 :Keep item Proposed or Blocked as appropriate; <<#51402C>>
 :Assign next action or define bounded investigation; <<#1D4060>>
endif
:Reassess when scope or dependencies change; <<#1D4060>>
stop
@enduml
```

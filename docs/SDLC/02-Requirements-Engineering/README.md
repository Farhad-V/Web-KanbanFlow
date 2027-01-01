# KanbanFlow SDLC — 02 Requirements

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Requirements translate a user need and agreed planning scope into observable behavior and constraints. Include relevant role permissions, validation, failure feedback, persistence, and accessibility. Keep delivered behavior, proposed changes, and unresolved decisions distinct.

This guide defines a working process and reusable record. It does not establish that every requirement is agreed, implemented, tested, or deployed. Iterate when analysis or new evidence reveals ambiguity.

## Numbered phase deliverables

- [01 (BRS) Business Requirements Specification](01-(BRS)-Business-Requirements-Specification.md)
- [02 (StRS) Stakeholder Requirements Specification](02-(StRS)-Stakeholder-Requirements-Specification.md)
- [03 (SyRS) System Requirements Specification](03-(SyRS)-System-Requirements-Specification.md)
- [04 (SRS) Software Requirements Specification](04-(SRS)-Software-Requirements-Specification.md)
- [05 (RTM) Requirements Traceability Matrix](05-(RTM)-Requirements-Traceability-Matrix.md)
- [06 (PB) Product Backlog](06-(PB)-Product-Backlog.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [Software Requirements Specification (SRS)](Reference/Evidence-Summaries/01-Specification/SRS.md)
- [Requirements traceability matrix (RTM)](Reference/Evidence-Summaries/02-Traceability/RTM.md)
- [Acceptance criteria](Reference/Evidence-Summaries/03-Acceptance/ACCEPTANCE-CRITERIA.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Guides in this folder

- [KanbanFlow Requirements Specification Guide](Reference/requirements.md)
- [KanbanFlow Functional Requirements](Reference/functional-requirements.md)
- [KanbanFlow Non-functional Requirements](Reference/non-functional-requirements.md)
- [KanbanFlow Roles and Use Cases](Reference/roles-and-use-cases.md)
- [KanbanFlow Security and Privacy Requirements](Reference/security-and-privacy-requirements.md)
- [KanbanFlow User Stories and Use Cases](Reference/user-stories-and-use-cases.md)
- [KanbanFlow Validation and Acceptance Criteria](Reference/validation-and-acceptance-criteria.md)

## Inputs

| Input | Contribution |
| --- | --- |
| [Planning](../01-Project-Planning/README.md) | Problem, intended outcome, scope, exclusions, and dependencies |
| [Scope and stakeholders](../01-Project-Planning/Reference/Project-Definition/scope-and-stakeholders.md) | Affected actors and product boundaries |
| [Assumptions and constraints](../01-Project-Planning/Reference/Project-Definition/assumptions-and-constraints.md) | Conditions to validate and known limits |
| [Decision register](../01-Project-Planning/Reference/Project-Management/decision-register.md) | Agreed policy and unresolved choices |
| [Product backlog](../01-Project-Planning/Reference/Project-Management/product-backlog.md) | Candidate references and priorities |
| [Quality and risk plan](../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) | Evidence requirements and material risks |

Check actual implementation when describing current behavior; a proposed requirement is not proof of an existing feature. Historical release evidence supports its recorded revision, not every later candidate.

## Requirement categories

| Category | Questions to answer |
| --- | --- |
| Functional outcome | What does the actor trigger, under which conditions, and what should happen? |
| Authorization | Which current roles/memberships can act, and which requests must be rejected? |
| Validation and errors | What input or state is invalid, and what feedback is expected? |
| Persistence and integrity | What must remain correct after reload, failure, or a stale operation? |
| Interaction and accessibility | Which keyboard, focus, responsive, and readable-state outcomes matter? |
| Compatibility and configuration | Which hosts, dependencies, data formats, or upgrades constrain the outcome? |
| Operational quality | What measurable capacity or recovery expectation is actually agreed, if any? |

Do not invent numerical performance targets, service guarantees, or browser-support commitments. If an operational requirement needs a measurement target or environment that is not agreed, record the question and dependency.

## Write testable criteria

State the actor, preconditions, trigger, expected result, and relevant rejection behavior. Keep the user outcome separate from a suggested implementation so analysis can assess viable approaches.

For example, a proposed rejected-task-move criterion could require restoration of both visible lists and confirmation of original persisted state after reload. This is an illustrative criterion, not a new scheduled item or fresh check result.

Avoid vague statements such as “secure” or “easy to use” without an observable boundary. Include direct requests and aggregate responses where private data or permissions are affected; hiding a control alone does not enforce server authorization.

## Copyable requirement record

Replace placeholders with agreed facts. Identifiers are assigned in the actual record, not automatically GitHub issue numbers.

```text
Requirement identifier and user-need reference:
Status: proposed / agreed / blocked / superseded, based on actual decisions:
Affected actors and preconditions:
Intended outcome:
Included scope and exclusions:
Trigger and success behavior:
Failure/rejection behavior:
Permission and policy references:
Persistence, data, and compatibility constraints:
Accessibility or operational criteria, where relevant:
Dependencies and unresolved questions:
Verification method and required environment:
Actual agreement date and responsible person, or pending:
Related backlog, analysis, and evidence references:
```

### Acceptance table

| Criterion | Conditions/trigger | Expected observation | Verification approach | Dependency or gap |
| --- | --- | --- | --- | --- |
| Actual criterion | Specific actor and state | Observable outcome | Planned check, not claimed result | Explicit condition or none identified |

Leave missing ownership, dates, policy, and evidence pending. Record actual agreement rather than inferring sign-off from a document edit or elapsed time.

## Permission decisions and blockers

Resolve essential permission ambiguity before dependent enforcement implementation. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

Differentiate a bounded policy investigation from implementing a chosen rule. The investigation can define its question and output while dependent work remains blocked. Record the next action, affected requirement, and agreed owner or missing ownership.

## Traceability and evidence planning

Connect need → requirement → decision/backlog item → implementation → check → delivery record using the [traceability guide](../01-Project-Planning/Reference/Project-Management/traceability.md). Use links to owning records instead of copying conflicting rules.

Plan checks through the quality and risk guidance. Use the [verification template](../07-Deployment-Release/Release-History/verification-template.md) for actual results later. SQLite regressions do not establish MySQL contention behavior, and build success does not establish browser usability. Required unavailable environments remain explicit dependencies.

Requirement status and check results are separate: agreement does not mean Pass, and a passing unrelated check does not demonstrate the requirement. Identify exact tested revisions when evidence becomes available.

## Review and analysis handoff

Before handing bounded work to [03 Analysis](../03-System-Analysis/README.md), confirm:

- The user need, scope, actors, and preconditions are clear.
- Success and relevant failure criteria are observable.
- Essential permission decisions are agreed or block dependent work.
- Data, compatibility, and relevant interaction constraints are recorded.
- Verification is feasible or its environment dependency is visible.
- Backlog and decision references preserve traceability.
- Proposals, current behavior, and evidence claims are distinguished.

Analysis may reveal new questions or trade-offs. Return them to requirements with their effect on scope and criteria instead of silently changing the requested outcome.

## Change control and completion boundaries

Record material additions, removals, and changed criteria with their reason, impact, and actual decision. Mark superseded requirements and preserve their references. Do not lower criteria silently to fit a failed check.

An agreed requirements record completes its agreed documentation task; it does not establish implemented behavior or product completion. Use the [Definition of Ready](../05-Implementation/Reference/Sprints/definition-of-ready.md) for selection and [Definition of Done](../05-Implementation/Reference/Sprints/definition-of-done.md) for completed work. Publication and deployment follow separate [release guidance](../07-Deployment-Release/Release-History/README.md).

## Maintenance and related guidance

Keep unknown values explicit, exclude credentials and unnecessary personal data, and repair links when records move. Preserve historical decisions and label later corrections. Maintain diagram source, embedded block, and preview together using the [diagram guide](../../diagram-guide.md).

See the [SDLC index](../README.md), [documentation index](../../README.md), [backlog refinement](../01-Project-Planning/Reference/Project-Management/backlog-refinement.md), and [documentation traceability](../01-Project-Planning/Reference/Project-Management/documentation-traceability.md).

## Requirements workflow diagram

![KanbanFlow requirement specification, ambiguity handling, and analysis handoff](Diagrams/workflow.png)

[PlantUML source](Diagrams/workflow.puml)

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

title KanbanFlow Requirements Review and Handoff
start
:Identify user need, actors, and agreed scope; <<#1D4060>>
:Specify observable success and failure behavior; <<#51402C>>
:Link policy, constraints, and verification approach; <<#40345C>>
if (Essential ambiguity resolved?) then (yes)
 :Record actual requirements agreement; <<#174A43>>
 :Hand bounded requirements to analysis; <<#1D4060>>
else (no)
 :Record unresolved question and next action; <<#51402C>>
 :Keep dependent implementation blocked; <<#51402C>>
endif
:Reassess changes with traceability intact; <<#1D4060>>
stop
@enduml
```

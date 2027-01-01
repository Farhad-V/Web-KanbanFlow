# KanbanFlow Requirements Specification Guide

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Use this document to organize requirements for a bounded change. It is a specification framework, not a completed approval or verification record. The [requirements index](../README.md) defines the phase and its analysis handoff.

## Specification contents

| Section | Required detail |
| --- | --- |
| Need | Affected actors, problem, and intended benefit |
| Scope | Included behavior, exclusions, and dependencies |
| Functional behavior | Triggers, preconditions, successful results, and failures |
| Quality constraints | Observable interaction, integrity, and operational constraints |
| Access and privacy | Applicable roles, membership, visibility, and sensitive data |
| Acceptance | Checkable criteria and feasible evidence plan |

## Requirement record

```text
Identifier and owning need:
Status: proposed / agreed / blocked / superseded:
Actors and preconditions:
Trigger and expected outcome:
Failure and rejection behavior:
Scope and exclusions:
Constraints and policy references:
Dependencies and unresolved questions:
Verification approach:
Actual decision reference or pending:
```

Identifiers are local record references unless linked to an actual issue. Preserve source decisions and label proposals separately from current behavior. Unknown values remain pending.

## Specialist documents

- [Functional requirements](functional-requirements.md)
- [Non-functional requirements](non-functional-requirements.md)
- [Roles and use cases](roles-and-use-cases.md)
- [Security and privacy](security-and-privacy-requirements.md)
- [User stories and use cases](user-stories-and-use-cases.md)
- [Validation and acceptance criteria](validation-and-acceptance-criteria.md)

## Establish the specification context

Identify the proposed change, owning user need, affected actors, and relevant current behavior. Record source references or the inspected revision when describing implementation. Distinguish observed behavior from desired behavior and unresolved policy.

Use the [planning record](../../01-Project-Planning/Reference/planning.md), [product scope](../../01-Project-Planning/Reference/Project-Definition/scope-and-stakeholders.md), and [product backlog](../../01-Project-Planning/Reference/Project-Management/product-backlog.md) as inputs. Do not infer a committed schedule, named reviewer, or verification result from a requirements document.

## Requirement register

| Identifier | Type | Need/reference | Bounded outcome | Status | Dependencies | Acceptance reference |
| --- | --- | --- | --- | --- | --- | --- |
| Actual local identifier | Functional / quality / access / constraint | Actual source | Observable intended behavior | Proposed | Explicit condition or none identified | Criteria link or pending |

Use stable identifiers and link related FR/NFR catalog references where applicable. Catalog identifiers organize documentation; they do not automatically create issues or imply implementation. Keep shared rules in their owning documents and link them from change-specific records.

## Status and agreement

| Status | Meaning | Required context |
| --- | --- | --- |
| Proposed | Requirement is under clarification | Need, assumptions, and unanswered questions |
| Agreed | Actual decision establishes the bounded requirement | Decision reference, date, and responsible person |
| Blocked | A condition prevents a required next step | Impact, next action, and agreed owner or unassigned |
| Superseded | A later decision replaces the requirement | Replacement link and reason; preserve history |

Requirement status is separate from backlog state and verification result. Agreed does not mean Ready, Done, or Pass. Use the [Definition of Ready](../../05-Implementation/Reference/Sprints/definition-of-ready.md) for selection and [Definition of Done](../../05-Implementation/Reference/Sprints/definition-of-done.md) for completed work.

An agreed requirement can still have a blocked implementation dependency. Record both facts rather than losing the agreement or concealing the blocker.

## Specify boundaries and failure paths

For each behavior, identify actor, membership, resource ancestry, preconditions, trigger, accepted visible/persisted result, and relevant rejection path. Include missing or stale resources, validation errors, changed membership, and conflicting state when they affect the outcome.

The workspace → project → board → column → task hierarchy constrains access context. Related comments, activity, notifications, and analytics must not leak restricted data. UI controls cannot replace backend authorization.

Avoid prescribing every implementation detail unless it is a real constraint. Analysis may compare approaches, but it must not silently change the requested user outcome. Operational targets, input limits, or browser commitments remain pending unless established by actual rules or agreement.

## Policy, assumptions, and dependencies

| Reference | Question/condition | Effect on requirement | Evidence or decision needed | Next action/owner |
| --- | --- | --- | --- | --- |
| Actual reference | Specific uncertainty | Affected scope or criterion | Actual source or pending | Concrete action and agreed person, or unassigned |

The manager remove/re-add role loophole remains tracked by DEC-003/PB-001. Resolve essential membership-policy ambiguity before dependent enforcement implementation. Do not treat direct owner-only role updates as proof that every indirect path is closed.

Use the [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md). A bounded investigation can specify its question and expected output while dependent implementation remains blocked. Elapsed time and document edits do not constitute another person's agreement.

## Traceability matrix

| Need | Requirement | Decision/backlog | Analysis or implementation | Acceptance/check | Evidence |
| --- | --- | --- | --- | --- | --- |
| Actual need | Stable requirement reference | Actual links | Pending or actual revision/reference | Observable criterion | Pending or actual result record |

Populate downstream references when they exist, without inventing commits or results. Use the [traceability guide](../../01-Project-Planning/Reference/Project-Management/traceability.md) and [documentation traceability](../../01-Project-Planning/Reference/Project-Management/documentation-traceability.md) to keep owning records discoverable.

## Acceptance and evidence planning

Map each criterion to a feasible check and required environment using the [quality and risk plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md). Include failure/recovery observations where material. Record unavailable environments as dependencies.

Detailed results belong in the [verification template](../../07-Deployment-Release/Release-History/verification-template.md), identifying exact revision, environment, result state, and limits. Planned checks are not executed evidence. Historical suite totals do not verify a new candidate; build success does not prove usability; SQLite tests do not prove MySQL contention behavior.

## Review checklist

- The need and intended outcome are explicit.
- Scope, exclusions, actors, and preconditions are bounded.
- Success and relevant failure criteria are observable.
- Functional and quality constraints do not contradict each other.
- Access, data, and compatibility implications are assessed.
- Essential policy decisions are agreed or block dependent work.
- Verification is feasible and limitations remain visible.
- Requirement state, agreement, and traceability are recorded honestly.

Hand bounded requirements to analysis with unresolved questions visible. Return new questions or material trade-offs to the owning requirement and decision record rather than silently assuming a rule.

## Change record and maintenance

| Change date | Requirement/reference | Earlier scope | New scope and reason | Impact | Actual decision |
| --- | --- | --- | --- | --- | --- |
| Actual date | Actual reference | Recorded baseline | Specific change | Criteria/dependency/evidence effect | Agreement or pending |

Preserve superseded references and explain corrections. Reassess affected tests and documentation when criteria change; do not lower criteria silently to fit a failed check. Keep secrets and unnecessary personal data out of records.

Requirement agreement, item completion, merge, publication, and deployment remain separate events. Follow [release guidance](../../07-Deployment-Release/Release-History/README.md) for delivery decisions; a specification establishes no production or recovery guarantee.

## Review and change control

Check completeness, conflicts, observable criteria, and dependencies before analysis. Record changed scope and actual agreement; preserve superseded references. Link needs, decisions, backlog items, and eventual evidence using [traceability](../../01-Project-Planning/Reference/Project-Management/traceability.md). Requirement agreement does not establish implementation or deployment.

## Related guidance

See the [requirements index](../README.md), [planning phase](../../01-Project-Planning/README.md), [analysis phase](../../03-System-Analysis/README.md), and [diagram guide](../../../diagram-guide.md). Keep proposed rules, actual decisions, and performed evidence distinct.

## PlantUML diagram

![KanbanFlow Requirements Specification Guide workflow](../Diagrams/requirements.png)

[PlantUML source](../Diagrams/requirements.puml)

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

title KanbanFlow Requirement Specification and Traceability
start
:Record need, scope, and current evidence; <<#174A43>>
:Specify behavior, constraints, and failure paths; <<#51402C>>
:Link policy, dependencies, and acceptance criteria; <<#40345C>>
if (Essential decisions available?) then (yes)
 :Record actual agreement and analysis handoff; <<#174A43>>
else (no)
 :Record unresolved questions and next actions; <<#51402C>>
 :Keep dependent implementation blocked; <<#51402C>>
endif
:Link implementation and checks when they exist; <<#1D4060>>
:Preserve decisions and reassess material changes; <<#1D4060>>
stop
@enduml
```

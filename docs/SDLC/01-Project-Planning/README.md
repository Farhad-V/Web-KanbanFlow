# KanbanFlow SDLC — 01 Planning

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Planning turns a product need into bounded work with explicit outcomes, scope, dependencies, risks, and evidence expectations. It prepares the requirements phase and management backlog without assuming committed delivery dates or staffing.

This folder contains working guidance, not proof that planning has been completed for every feature or that production delivery has occurred. Planning can be revisited as requirements, implementation evidence, or priorities change.

## Numbered phase deliverables

- [01 (PC) Project Charter](01-(PC)-Project-Charter.md)
- [02 (SS-WBS) Scope Statement and Work Breakdown Structure](02-(SS-WBS)-Scope-Statement-and-Work-Breakdown-Structure.md)
- [03 (SBP) Schedule and Budget Plan](03-(SBP)-Schedule-and-Budget-Plan.md)
- [04 (RQCP) Risk Quality and Communication Plan](04-(RQCP)-Risk-Quality-and-Communication-Plan.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [Project plan](Reference/Evidence-Summaries/01-Scope/PROJECT-PLAN.md)
- [Risk register](Reference/Evidence-Summaries/02-Risks/RISK-REGISTER.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Guides in this folder

| Document | Use it for |
| --- | --- |
| [Planning process and record](Reference/planning.md) | Step-by-step planning, dependencies, and a copyable decision record |
| [Project planning overview](Reference/project-planning-overview.md) | Understanding how product definition, management, lifecycle work, and sprints connect |

Start with the overview for context, then use the planning guide for a specific proposed change. This index describes phase boundaries and the handoff to requirements.

## Inputs

| Input | What it contributes |
| --- | --- |
| [Problem statement](Reference/Project-Definition/project-problem-statement.md) | User problem and intended benefit |
| [Overview and goals](Reference/Project-Definition/overview-and-goals.md) | Product direction and observable outcomes |
| [Scope and stakeholders](Reference/Project-Definition/scope-and-stakeholders.md) | Actors, responsibilities, and boundaries |
| [Assumptions and constraints](Reference/Project-Definition/assumptions-and-constraints.md) | Conditions to validate and known limitations |
| [Product backlog](Reference/Project-Management/product-backlog.md) | Candidate work and existing dependencies |
| [Decision register](Reference/Project-Management/decision-register.md) | Established policy and unresolved choices |
| [Quality and risk plan](Reference/Project-Management/quality-and-risk-plan.md) | Relevant risks and verification needs |

Use actual evidence and available resources. Historical milestones provide context, but their commits and test totals do not establish future capacity or candidate verification.

## Activities and responsibilities

1. Describe the affected user problem and intended outcome.
2. Define included scope, exclusions, and observable success criteria.
3. Assess permissions, data, compatibility, and relevant operational implications.
4. Identify dependencies, uncertainty, and decisions that prevent progress.
5. Plan feasible verification and proportionate follow-up work.
6. Record actual scope agreement and the next handoff or refinement action.

Record the actual people responsible for scope decisions, planning follow-up, and relevant review. Do not invent formal roles, estimates, or ownership. Missing ownership remains explicit until agreed.

## Outputs

| Output | Expected content |
| --- | --- |
| Bounded planning record | Problem, outcome, scope, exclusions, and decision context |
| Success criteria | Observable behavior and relevant failure boundaries |
| Dependency record | Required conditions, owners where agreed, and next actions |
| Risk and assumption references | Material uncertainty and its impact |
| Verification approach | Feasible checks, environment needs, and known limits |
| Backlog/requirements handoff | Linked proposed work and the next phase's inputs |

Keep planning outputs linked to their owning records rather than duplicating conflicting requirements. The [traceability guide](Reference/Project-Management/traceability.md) explains how needs, decisions, items, checks, and delivery evidence connect.

## Handoff criteria and unresolved work

Proceed with bounded requirements work when the problem, scope, intended outcome, essential decisions, and next actions are clear enough for that work. Record remaining assumptions explicitly. If a missing condition prevents the proposed next step, keep dependent work pending or blocked and identify the decision action.

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. Future membership delegation needs a new explicit safe policy before dependent enforcement is ready.

Planning completion means the agreed planning outputs exist. It does not establish that a feature meets the Definition of Done, that every lifecycle phase is complete, or that a release has been deployed.

## Next phase and execution planning

Hand scope and outcome criteria to [02 Requirements](../02-Requirements-Engineering/README.md), keeping unresolved dependencies visible. Iterate with [analysis](../03-System-Analysis/README.md) when further evidence is needed.

For actual sprint selection, use [sprint planning](../05-Implementation/Reference/Sprints/sprint-planning.md) and the [Definition of Ready](../05-Implementation/Reference/Sprints/definition-of-ready.md). Roadmap candidates and phase guidance do not assign sprint dates or capacity. Item completion later follows the [Definition of Done](../05-Implementation/Reference/Sprints/definition-of-done.md).

Release publication and deployment require their own checks and authorization through [release guidance](../07-Deployment-Release/Release-History/README.md). A planning record establishes no production capacity, recovery, or operational guarantee.

## Review and maintenance

- Check that the outcome, scope, criteria, and dependencies are understandable.
- Distinguish agreed decisions from proposals and unknown values.
- Record material scope changes and their impact.
- Keep future checks separate from actual verification results.
- Repair related links when records move or change.
- Preserve historical decisions and label later corrections.

Update the planning record when evidence or policy changes. Maintain the PlantUML source, embedded block, and preview together using the [diagram guide](../../diagram-guide.md). Keep credentials and unnecessary personal data out of planning records.

## Related indexes

- [SDLC index](../README.md)
- [Documentation index](../../README.md)
- [Project Management](Reference/Project-Management/README.md)
- [Roadmap](Reference/Project-Management/roadmap.md)
- [Sprints](../05-Implementation/Reference/Sprints/README.md)

## Planning phase diagram

![KanbanFlow planning inputs, decision handling, and requirements handoff](Diagrams/workflow.png)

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

title KanbanFlow Planning Phase Handoff
start
:Review product context, priorities, and constraints; <<#1D4060>>
:Define outcome, scope, and success criteria; <<#174A43>>
:Assess dependencies, risks, and verification needs; <<#51402C>>
if (Required planning decisions recorded?) then (yes)
 :Record agreed outputs and remaining assumptions; <<#174A43>>
 :Hand off bounded scope to requirements; <<#1D4060>>
else (no)
 :Keep dependent work pending or blocked; <<#51402C>>
 :Record decision action or bounded investigation; <<#174A43>>
endif
:Revisit planning when evidence or scope changes; <<#1D4060>>
stop
@enduml
```

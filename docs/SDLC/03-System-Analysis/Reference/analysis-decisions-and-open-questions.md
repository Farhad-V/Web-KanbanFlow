# KanbanFlow Analysis Decisions and Open Questions

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Record analysis findings, competing explanations, and decisions without turning an assumption into an established rule. This guide is a reusable register, not actual sign-off or completed investigation evidence.

## Decision and question register

| Reference | Question or finding | Evidence | Options/trade-offs | Status | Next action/owner |
| --- | --- | --- | --- | --- | --- |
| Local reference | Actual question | Source/revision or pending | Relevant alternatives | Open / investigated / decided / superseded | Agreed action and person, or unassigned |

Keep policy decisions in the [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md). Link analysis rather than maintaining a conflicting copy. Record actual decision dates and responsibility; elapsed time is not agreement.

## Known question

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Investigation method

Identify the requirement, source baseline, affected boundary, and evidence that would distinguish alternatives. Compare viable approaches using compatibility, risk, and verification cost. Record unsupported causal explanations as hypotheses.

## Classify the question

| Type | What needs resolution | Appropriate output |
| --- | --- | --- |
| Behavior ambiguity | Expected outcome or failure rule is unclear | Clarified requirement and actual agreement |
| Policy choice | Permission or lifecycle rule is undecided | Owning decision-register entry |
| Technical diagnosis | Cause of an observation is uncertain | Evidence-backed finding or remaining hypotheses |
| Compatibility question | Source, configuration, or data implications are unknown | Scoped impact assessment and dependencies |
| Verification gap | Required scenario/environment evidence is unavailable | Next check, condition, and explicit limitation |

Keep facts, hypotheses, recommendations, and actual decisions separate. A recommendation is not approval; an investigated question is not necessarily resolved.

## State conventions

| State | Meaning | Required context |
| --- | --- | --- |
| Open | Question is recorded but unresolved | Impact and next action |
| In investigation | Bounded evidence collection is underway | Baseline, discriminating checks, and ownership |
| Investigated | Findings are available | Evidence, limits, and whether a decision is still needed |
| Decided | Actual decision establishes a choice | Rationale, date, responsibility, and owning reference |
| Blocked | A condition prevents the next investigation/decision step | Dependency, impact, and next action |
| Superseded | Later findings or decisions replace this record | Replacement link and reason |

These states track analysis records, not implemented fixes or passing tests. Decided does not mean deployed or verified. Retain unanswered subquestions even when one part is decided.

## Detailed record template

```text
Local reference and owning requirement/backlog item:
Question type and affected boundary:
Observation or decision needed:
Exact source baseline and environment:
Known facts and evidence references:
Hypotheses and competing options:
Discriminating check or information needed:
Compatibility, data, and permission implications:
Blocking dependencies:
Agreed investigator/decision responsibility, or unassigned:
Current state and next action:
Actual decision date, rationale, and owning reference, or pending:
Remaining uncertainty and verification plan:
Follow-up implementation/evidence references when available:
```

Identifiers are local references unless linked to actual external issues. Do not invent reviewers, dates, estimates, or sign-off. Missing ownership remains explicit until agreed.

## Compare options with evidence

| Option | Outcome addressed | Supporting evidence | Compatibility/risk | Verification needs | Remaining uncertainty |
| --- | --- | --- | --- | --- | --- |
| Actual option | Bounded outcome | Actual source/check or pending | Explicit implications | Relevant method/environment | Unanswered question |

Include retaining current behavior or deferring the change when viable. Avoid unsupported numerical scoring. Record why the chosen approach fits the requirement and constraints, not simply which approach is easiest to implement.

For a diagnosis, identify what observation would distinguish competing explanations. Failed checks may narrow possibilities without proving a single cause. Mark the finding unresolved when evidence does not discriminate sufficiently.

## Membership-policy dependency example

DEC-003/PB-001 records the owner-only policy selected on 2026-10-10 and its implementation. Analysis should distinguish direct role updates from add/remove/re-add paths and preserve coverage for each.

Future membership delegation requires a new explicit safe policy, owner/member protections, rejected-path definitions, and regression evidence. Investigation completion alone does not authorize a permission change.

Use the [roles guide](../../02-Requirements-Engineering/Reference/roles-and-use-cases.md) and [security/privacy requirements](../../02-Requirements-Engineering/Reference/security-and-privacy-requirements.md) for relevant boundaries.

## Verification and decision evidence

Link actual checks using the [verification template](../../07-Deployment-Release/Release-History/verification-template.md). Identify exact revision, environment, observed result, and gaps. Historical release results are not fresh evidence; build success does not establish usability, and SQLite tests do not establish MySQL contention behavior.

If a required environment or policy is unavailable, keep the gap and its effect visible. Elapsed time is not agreement. A proposed mitigation is not an implemented control, and a successful unrelated scenario cannot close an untested failing boundary.

## Handoff and closure checklist

- The question and affected requirement are explicit.
- Facts, hypotheses, and recommendations are distinguished.
- Source/check evidence and its limitations are linked.
- Options and material trade-offs are understandable.
- Actual decisions have their owning reference and rationale.
- Remaining dependencies and subquestions have next actions.
- Implementation and verification follow-up are separate from decision closure.

Hand a scoped approach to [design](../../04-System-Design/README.md) when evidence supports the next step. If essential uncertainty prevents it, record a bounded investigation or blocker rather than claiming the phase complete.

## Corrections and change control

| Change date | Earlier reference | New evidence/decision | Impact | Replacement or next action |
| --- | --- | --- | --- | --- |
| Actual date | Actual record | Actual source or agreement | Scope, compatibility, or evidence effect | Linked follow-up |

Preserve historical context and mark superseded findings. Reassess affected requirements, source, and checks when evidence changes. Link needs, decisions, implementation, and checks through [traceability](../../01-Project-Planning/Reference/Project-Management/traceability.md).

Do not duplicate conflicting policy in this register. Exclude secrets and unnecessary personal data from evidence. Decision agreement, implementation completion, publication, and deployment remain separate events.

## Closure and maintenance

Close a question only with its actual decision or evidence-backed resolution. Preserve superseded decisions and explain changed assumptions. Link follow-up work to the [product backlog](../../01-Project-Planning/Reference/Project-Management/product-backlog.md). Analysis completion does not establish implementation or release readiness.

## Related guidance

See the [analysis index](../README.md), [requirements](../../02-Requirements-Engineering/README.md), [design](../../04-System-Design/README.md), and [diagram guide](../../../diagram-guide.md). Keep proposed behavior, inspected source, and actual check results distinct.

## PlantUML diagram

![KanbanFlow Analysis Decisions and Open Questions](../Diagrams/analysis-decisions-and-open-questions.png)

[PlantUML source](../Diagrams/analysis-decisions-and-open-questions.puml)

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

title KanbanFlow Analysis Question and Decision Lifecycle
start
:Classify question and record baseline evidence; <<#174A43>>
:Assess hypotheses, options, and dependencies; <<#1D4060>>
if (Required evidence and agreement available?) then (yes)
 :Record actual finding or owning decision; <<#174A43>>
 :Link bounded design and verification follow-up; <<#1D4060>>
else (no)
 :Keep unresolved or blocked state explicit; <<#51402C>>
 :Record next discriminating check or decision action; <<#174A43>>
endif
:Preserve remaining uncertainty and superseded context; <<#1D4060>>
:Reassess when new evidence changes the decision; <<#1D4060>>
stop
@enduml
```

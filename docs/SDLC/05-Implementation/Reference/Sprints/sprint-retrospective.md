# KanbanFlow Sprint Retrospective Template

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Use a retrospective to examine how work was planned, coordinated, verified, and reviewed, then agree practical process improvements. Discuss what helped delivery, what hindered it, and what should change next. Separate process observations from unsupported assumptions about people.

This guide is a reusable template. It does not establish a meeting, attendance, satisfaction score, or completed improvement. A retrospective complements the [sprint review](sprint-review.md): the review assesses demonstrated product outcomes, while the retrospective examines the working process.

## Prepare from actual records

| Input | Useful questions |
| --- | --- |
| [Sprint record](sprint-record-template.md) | What was agreed, what changed, and what actually happened? |
| [Sprint backlog](sprint-backlog.md) | Which items finished, remained incomplete, or changed scope? |
| [Daily progress](daily-progress.md) | Which dependencies or blockers repeatedly prevented progress? |
| [Verification evidence](../../../07-Deployment-Release/Release-History/verification-template.md) | Which checks failed, were unavailable, or exposed unclear criteria? |
| [Metrics](sprint-metrics.md), if available | What do defined observations support, and what remains unknown? |
| Previous improvement actions | What was attempted, what evidence exists, and what needs follow-up? |

Use actual dates, participants, and observations. If no previous action or reliable measurement exists, state that. Do not infer sprint history or causal explanations from repository commits alone.

## Discussion sequence

1. Confirm the period, purpose, and available evidence.
2. Review earlier actions and their actual progress before proposing new ones.
3. Identify practices that helped and specific events that hindered the goal.
4. Separate facts, interpretations, and unanswered questions.
5. Choose a small number of feasible improvements based on likely impact and available capacity.
6. Agree action owners, observable success signals, and a follow-up point.
7. Link material decisions and follow-up work to the appropriate records.

No mandatory meeting length, format, or cadence is imposed here. A small project can record an asynchronous or individual retrospective; identify the actual format rather than inventing a team ceremony.

## Prompts for useful observations

| Area | Discussion prompts |
| --- | --- |
| Planning | Were the goal, exclusions, and capacity assumptions clear? |
| Readiness | Which unresolved questions appeared only after implementation began? |
| Coordination | Were dependencies, ownership, and scope changes visible? |
| Verification | Were environments and checks available when needed? |
| Quality | Which defects or rework patterns suggest missing criteria or evidence? |
| Review | Was feedback understandable, timely, and linked to acceptance criteria? |
| Documentation | Did records help decisions, or create conflicting information? |
| Follow-up | Which previous improvements were actually tried and evaluated? |

For example, repeated verification delays could justify investigating environment preparation. That observation does not establish that a particular person caused the delay. Describe causal explanations as hypotheses unless evidence supports them.

DEC-003/PB-001 is a completed example of resolving a policy dependency through owner-only enforcement. Retrospectives may assess that outcome; future permission changes require a recorded decision and regression evidence in the [decision register](../../../01-Project-Planning/Reference/Project-Management/decision-register.md).

## Copyable retrospective record

Replace the placeholders with actual observations and agreements. This is not a completed meeting record.

```text
Sprint identifier and record link:
Retrospective date and actual format:
Actual participants, if any:
Evidence reviewed and limitations:
Previous action progress:
What helped delivery:
What hindered delivery:
Supported observations:
Causal hypotheses or questions requiring investigation:
Selected improvements and rationale:
Agreed owners, success signals, and follow-up:
Decisions and backlog references:
Next review point:
```

Record observations before selecting actions:

| Observation | Evidence | Effect on goal/process | Interpretation or hypothesis | Next question |
| --- | --- | --- | --- | --- |
| Actual event or recurring pattern | Actual record link or unavailable | Observed effect | Clearly labeled explanation | Specific unanswered question or none identified |

## Action register

| Action ID | Observation/reference | Concrete improvement | Agreed owner | Success signal | Follow-up point | State | Outcome evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| To be assigned | Actual observation | Bounded action | Agreed person or unassigned | Observable result | Agreed date/event or pending | Proposed | Pending |

Use Proposed, Agreed, In progress, Blocked, Completed, and Closed for improvement-action tracking. Completed means the action was performed; Closed means its outcome was assessed and the record explains the decision. An attempted improvement may be closed as ineffective or superseded without being described as successful.

An owner must agree to the responsibility. If ownership is missing, record it as unassigned and make agreeing ownership the next step. Blocked actions identify the condition, impact, and next action using the progress record.

## Choose feasible improvements

Prefer a small set of actions that can be evaluated. Specify what will change, where it applies, and how its effect will be observed. Avoid vague actions such as “communicate better” without a concrete practice or success signal.

An illustrative action might be to record the required verification environment before selecting an item and assess whether the next relevant item encounters the same setup blocker. This is an example, not an agreed KanbanFlow action or a promised improvement.

If an action requires implementation, add or link a bounded [product backlog](../../../01-Project-Planning/Reference/Project-Management/product-backlog.md) item. If it changes a policy, record the actual decision and update the owning guidance. Retrospective selection alone does not authorize unrelated scope, release publication, deployment, or data operations.

## Follow up and evaluate

Revisit actions at the agreed planning or review point. Record whether the action was attempted, what changed, and whether its success signal was observed. Keep unavailable evidence pending rather than assuming success because time passed.

Compare observations only when definitions and context are sufficiently comparable. Small samples or changing scope limit conclusions. Do not invent satisfaction ratings, productivity measurements, velocity, or forecasts.

If the action did not help, record that outcome and decide whether to adapt, stop, or investigate further. Preserve the original action and explain the change. Carry forward only actions that are actually agreed for follow-up, with ownership and context intact.

## Privacy and record quality

Discuss working practices respectfully and keep unsupported personal judgments out of the record. Include only information necessary to understand the process issue; exclude credentials, private user data, and sensitive raw logs.

- Observations link to actual evidence or state its absence.
- Facts and causal hypotheses are distinguished.
- Helpful practices as well as problems are considered.
- Selected actions are concrete, feasible, and owned by agreement.
- Success signals and follow-up points are observable.
- Completion of an action is distinguished from demonstrated effectiveness.
- Unresolved decisions and blocked actions remain visible.

## Maintenance and related guidance

Preserve historical records and label later corrections with their reason and evidence. Link retrospective actions from the sprint record and future planning when actually selected.

See the [sprint index](README.md), [sprint planning](sprint-planning.md), [management sprint workflow](../../../01-Project-Planning/Reference/Project-Management/sprint-workflow.md), and [quality and risk plan](../../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md). Maintain the diagram source, embedded block, and preview using the [diagram guide](../../../../diagram-guide.md).

## Retrospective workflow diagram

![KanbanFlow retrospective observations, improvement actions, and evidence-based follow-up](diagrams/sprint-retrospective.png)

[PlantUML source](diagrams/sprint-retrospective.puml)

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

title KanbanFlow Sprint Retrospective
start
:Review actual outcomes and previous actions; <<#1D4060>>
:Collect helpful and hindering process observations; <<#1D4060>>
:Separate evidence from causal hypotheses; <<#1D4060>>
:Choose a small set of feasible improvements; <<#1D4060>>
:Agree owners, success signals, and follow-up; <<#174A43>>
:Record actual action progress; <<#174A43>>
if (Follow-up evidence available?) then (yes)
 :Evaluate, adapt, or close with reason; <<#1D4060>>
else (no)
 :Keep outcome pending and next action visible; <<#51402C>>
endif
stop
@enduml
```

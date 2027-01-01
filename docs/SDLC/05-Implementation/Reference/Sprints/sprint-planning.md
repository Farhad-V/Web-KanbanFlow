# KanbanFlow Sprint Planning

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Sprint planning agrees a coherent goal and a feasible set of work for actual participants and dates. It connects refined needs to observable acceptance criteria, dependencies, ownership, and verification. A planning record describes agreed intentions; it does not demonstrate implementation or completion.

This guide does not impose a fixed sprint duration or assert a scheduled sprint, team size, velocity, or capacity baseline. Use the [sprint index](README.md) to create records only when a sprint is agreed.

## Inputs

| Input | What to review |
| --- | --- |
| [Product backlog](../../../01-Project-Planning/Reference/Project-Management/product-backlog.md) | Candidate outcomes and current priorities |
| [Backlog refinement](../../../01-Project-Planning/Reference/Project-Management/backlog-refinement.md) | Scope, acceptance criteria, and unresolved questions |
| [Roadmap](../../../01-Project-Planning/Reference/Project-Management/roadmap.md) | Direction and dependencies, without assuming promised dates |
| [Decision register](../../../01-Project-Planning/Reference/Project-Management/decision-register.md) | Relevant policy and compatibility decisions |
| [Quality and risk plan](../../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) | Required evidence and material risks |
| Actual availability | Agreed participants, other obligations, and environment access |
| Previous records, if available | Unfinished work, review feedback, and retrospective actions |

When no earlier sprint record exists, state that instead of inventing historical throughput or lessons. Historical milestones and release test counts provide context but do not establish sprint capacity.

## Agree the goal

Describe one coherent user or operational outcome. Make it specific enough for the [sprint review](sprint-review.md) to assess. Connect selected items to that outcome and identify what would remain incomplete if essential work is not delivered.

A goal should express the desired change rather than merely list activities. For example, a proposed goal might concern reliable recovery from a rejected task move, with explicit interaction and persistence criteria. This is an illustrative planning example, not a scheduled KanbanFlow sprint.

Avoid declaring a goal achieved from item counts alone. A completed supporting task cannot substitute for an unmet essential outcome.

## Participants, ownership, and capacity

Agree actual dates, participants, responsibility for scope decisions, and item ownership. A small project may assign several responsibilities to one person; do not invent formal roles or reviewers.

Assess actual availability, maintenance obligations, dependencies, and verification access before selecting scope. Use an agreed sizing approach only if it helps planning, and record assumptions. Do not convert commits or story points automatically into hours or infer availability from repository activity.

If capacity is uncertain, keep selection conservative and document that uncertainty. Ready work is still optional for selection; readiness does not establish a delivery commitment or date.

## Assess candidate readiness

Apply the [Definition of Ready](definition-of-ready.md). Each selected item needs:

- A user problem, intended outcome, bounded scope, and exclusions.
- Observable acceptance criteria, including relevant rejection/failure behavior.
- Assessed permission, data, and compatibility implications.
- Visible dependencies and agreed next actions.
- A feasible verification approach in an authorized environment.
- Actual agreed ownership, or an explicit ownership gap that prevents selection where necessary.

DEC-003/PB-001 records the implemented owner-only membership correction. Any future delegation needs an explicit safe policy before scheduling dependent enforcement; a bounded investigation does not itself authorize that change.

## Select and sequence work

1. Review candidates that support the agreed goal.
2. Identify essential items, supporting work, and explicit exclusions.
3. Check dependencies, including decisions and environment access.
4. Split oversized or mixed-outcome items through refinement.
5. Assess combined implementation and verification effort against actual capacity.
6. Record selected items, acceptance criteria, owners, and next actions in the [sprint backlog](sprint-backlog.md).

Do not fill unused capacity with unrelated work merely to increase item counts. If the essential scope is infeasible, reduce or revise the goal, resolve blockers, or leave planning pending. Record the actual agreement rather than assuming approval from elapsed time.

## Plan verification and completion

Agree how each acceptance criterion will be demonstrated. Use the [Definition of Done](definition-of-done.md) and [verification template](../../../07-Deployment-Release/Release-History/verification-template.md) to identify expected checks and evidence, while keeping actual results pending until execution.

| Affected work | Planning question |
| --- | --- |
| Backend or permissions | Which roles, validation paths, and persisted outcomes need checking? |
| UI and interaction | Which browser, keyboard, responsive, and failure-feedback scenarios matter? |
| Ordering or locking | Which persistence and isolated database contention checks are needed? |
| Configuration or upgrade | Which environment assumptions and compatibility effects need verification? |
| Documentation | Which factual sources, relative links, and diagram assets need review? |

Build success does not demonstrate usability, and SQLite regressions do not demonstrate MySQL contention behavior. If required verification is unavailable, record the dependency and its effect on readiness rather than planning a false completion claim.

## Copyable planning record

Replace placeholders with actual agreements. This template is not an executed sprint or approval record.

```text
Sprint identifier:
Planning decision date:
Agreed sprint dates and participants:
Goal and observable goal criteria:
Baseline commit:
Capacity and sizing assumptions, if used:
Selected item references:
Essential work and dependency sequence:
Acceptance and completion criteria:
Verification environment and evidence plan:
Owners and scope-decision responsibility:
Exclusions and deferred candidates:
Risks, blockers, and unresolved decisions:
Actual planning agreement or pending decision:
Next action and review point:
```

For each selected item:

| Item | Contribution to goal | Readiness evidence | Owner | Dependency | Verification approach |
| --- | --- | --- | --- | --- | --- |
| Actual reference | Intended contribution | Assessment or pending | Agreed person | Condition or none identified | Planned checks, not claimed results |

Link the resulting [sprint record](sprint-record-template.md) and backlog. When copying templates into a sprint folder, repair relative links and diagram references for the new location.

## Planning outputs

The final record should establish the agreed goal, dates, participants, selected scope, dependencies, acceptance criteria, verification approach, and actual owners. Keep exclusions and unresolved questions visible. Mark planning pending when a required agreement is absent.

Create no completion claims, review attendance, test results, or user feedback during planning unless supported by actual prior evidence identified as such. Selected work remains planned work until observed progress is recorded.

## Adapt the plan visibly

Use [daily progress](daily-progress.md) for actual developments and blockers. Record material additions, removals, splits, and substitutions with their reason and impact on the goal and capacity. Obtain the relevant scope agreement and update the backlog; do not silently convert a new request into selected scope.

Reassess readiness when policy, dependencies, or criteria change. Unfinished work from an earlier sprint requires refinement and explicit selection; it is not automatically scheduled into this sprint.

## Review and delivery boundaries

At review, compare demonstrated outcomes with the goal and criteria. At the [retrospective](sprint-retrospective.md), identify process improvements with agreed owners and follow-up. Use [metrics](sprint-metrics.md) only when their definitions and observations are available.

Planning and sprint completion do not authorize release publication, deployment, or data operations. Link any separately agreed delivery decision and follow the [release checklist](../../../07-Deployment-Release/Release-History/release-checklist.md). No production readiness or recovery guarantee follows from a sprint plan.

## Planning quality checklist

- Goal and essential outcome criteria are clear.
- Selected items are bounded and sufficiently ready.
- Capacity, ownership, and dates reflect actual agreements.
- Dependencies and unresolved policy remain visible.
- Verification is feasible and proportionate to risk.
- Exclusions and material scope decisions are recorded.
- Planned actions and historical evidence are distinguished.

Maintain this guide and its diagram together using the [diagram guide](../../../../diagram-guide.md). See the [management sprint workflow](../../../01-Project-Planning/Reference/Project-Management/sprint-workflow.md) for the wider planning and delivery process.

## Planning decision diagram

![KanbanFlow sprint goal, readiness, capacity, and scope agreement workflow](diagrams/sprint-planning.png)

[PlantUML source](diagrams/sprint-planning.puml)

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

title KanbanFlow Sprint Planning
start
:Review refined backlog, risks, and prior evidence; <<#51402C>>
:Agree goal, participants, dates, and actual capacity; <<#1D4060>>
:Assess candidate readiness and dependencies; <<#1D4060>>
if (Selected scope feasible and ready?) then (yes)
 :Record criteria, owners, checks, and exclusions; <<#174A43>>
 :Record actual planning agreement; <<#174A43>>
 :Create linked sprint record and backlog; <<#174A43>>
else (no)
 :Reduce scope, refine, or define bounded investigation; <<#1D4060>>
 :Record blockers and next planning action; <<#174A43>>
endif
:Reassess material scope changes during execution; <<#1D4060>>
stop
@enduml
```

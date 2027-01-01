# KanbanFlow Sprint Workflow

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and planning boundary

This guide describes a working sprint process for delivering a coherent outcome with evidence. It connects refinement, planning, implementation, verification, review, and follow-up.

No mandatory sprint length, meeting cadence, named team, capacity baseline, or historical sprint schedule is established here. Record actual participants, dates, goals, and decisions when agreed. Repository commits and milestones do not automatically establish a sprint record.

## Inputs and outputs

| Stage | Inputs | Outputs |
| --- | --- | --- |
| Refinement | Candidate problems, scope, risks, decisions. | Ready items or explicit blockers. |
| Planning | Ready items, agreed goal, actual capacity. | Selected scope and sprint record. |
| Execution | Accepted criteria and dependencies. | Scoped changes, progress, and decisions. |
| Verification | Exact changed commit and authorized environment. | Demonstrated results and known gaps. |
| Review | Working behavior and evidence. | Goal outcome, feedback, unfinished items. |
| Retrospective | Observations from the work. | Concrete improvements and follow-up. |

Use the [sprint kit](../../../05-Implementation/Reference/Sprints/README.md) for detailed templates rather than duplicating actual sprint records in this guide.

## 1. Refine candidates

Confirm the user problem, current behavior, affected roles, scope/exclusions, acceptance criteria, and required checks. Identify policy, data, interface, and operational dependencies.

Apply [backlog refinement](backlog-refinement.md) and the [definition of ready](../../../05-Implementation/Reference/Sprints/definition-of-ready.md). Ready means the work can be understood and verified, not that it is approved for every external action.

PB-001 implements DEC-003 owner-only membership enforcement. Future permission work must preserve the selected rule or record an explicit safe replacement; do not infer authority from role names.

## 2. Plan the sprint goal

Agree a clear outcome rather than an unrelated collection of tasks. Select items against the goal and real capacity. Record:

- Identifier, actual dates, and participants when agreed.
- Goal and observable success criteria.
- Baseline commit and selected backlog IDs.
- Scope, exclusions, dependencies, and known risks.
- Actual owners/estimates when assigned; otherwise mark them unassigned or unestimated.

Use the [planning guide](../../../05-Implementation/Reference/Sprints/sprint-planning.md), [backlog template](../../../05-Implementation/Reference/Sprints/sprint-backlog.md), and [record template](../../../05-Implementation/Reference/Sprints/sprint-record-template.md). Do not invent velocity or deadlines.

## 3. Execute scoped work

Implement small, independently reviewable changes while preserving the agreed outcome and unrelated work. Keep backend authorization, persisted state, failure feedback, and documentation impacts visible.

Track progress and blockers with [daily progress guidance](../../../05-Implementation/Reference/Sprints/daily-progress.md). A daily meeting is optional; accurate outcome records are the requirement of this proposed process.

A blocker should identify the missing decision or dependency and the next action. Do not replace an unresolved requirement with an assumed workaround.

## 4. Manage scope changes

When new information changes the work:

1. Describe the finding and its effect on the goal.
2. Assess affected criteria, dependencies, data, and permissions.
3. Record the agreed scope decision.
4. Update selected items and evidence expectations.
5. Carry unrelated candidates back to the product backlog.

Urgency does not make an unverified outcome complete. Preserve the distinction between user steering, approved scope, and newly discovered adjacent work.

## 5. Verify and review changes

Demonstrate acceptance criteria against the exact changed commit. Run relevant backend tests and frontend lint/type/build, plus affected browser or MySQL contention checks where needed.

Record failures, skipped checks, and limitations. SQLite results do not establish MySQL contention; build success does not establish keyboard usability or runtime failure recovery.

Use the [quality plan](quality-and-risk-plan.md), [traceability](traceability.md), and [definition of done](../../../05-Implementation/Reference/Sprints/definition-of-done.md). An item remains incomplete when required outcome evidence is missing.

## Work states

| State | Meaning |
| --- | --- |
| Ready | Scope, dependencies, and verification are understood. |
| In progress | Implementation is underway. |
| Blocked | A required decision, dependency, or environment is unavailable. |
| In review | Change and evidence are being assessed. |
| Verified | Relevant criteria are demonstrated with recorded evidence. |
| Done | Agreed completion and documentation requirements are met. |
| Deferred or carryover | Work is not completed in this sprint; reason and next action are recorded. |

These states are planning conventions, not a claim of a configured issue-board automation.

## 6. Sprint review

Restate the goal, demonstrate working behavior, and compare actual outcomes with the selected criteria. Include relevant failures and permission boundaries rather than presenting only the successful path.

Use the [review template](../../../05-Implementation/Reference/Sprints/sprint-review.md). Record feedback, incomplete scope, and follow-up backlog items. Do not invent customer approvals or research findings.

Review completion does not automatically authorize release publication or deployment.

## 7. Retrospective and closure

Identify observed practices that helped or hindered delivery. Choose concrete improvements and actual follow-up owners when agreed, using the [retrospective template](../../../05-Implementation/Reference/Sprints/sprint-retrospective.md).

Record the final goal outcome, completed items, carryover reasons, tested commits, evidence, decisions, and remaining risks. Keep failed or pending work visible.

Update the backlog and next planning inputs. Use [metrics guidance](../../../05-Implementation/Reference/Sprints/sprint-metrics.md) only with agreed definitions and actual records; avoid individual productivity rankings or invented numbers.

## Sprint, milestone, and release boundaries

A sprint is an agreed work interval and goal. A milestone groups a coherent project outcome. A release identifies published source/version delivery. They may relate, but none automatically creates the others.

Link actual [milestone](milestones.md) and [release](../../../07-Deployment-Release/Release-History/README.md) records only when they exist. Follow the [release pipeline](release-pipeline.md) for separately authorized publication.

## Responsibilities and maintenance

Scope decision-makers agree outcomes, maintainers implement and verify, reviewers assess evidence, users provide observed feedback, and operators assess environment/recovery needs. These are categories, not staffing assignments.

Update this workflow when actual planning practices, evidence requirements, or delivery responsibilities change. Synchronize the PlantUML source and rendered preview.

## PlantUML diagram

![KanbanFlow sprint workflow](diagrams/sprint-workflow.png)

[Editable source](diagrams/sprint-workflow.puml)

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

title KanbanFlow Sprint Workflow
start
:Refine candidates and resolve dependencies; <<#1D4060>>
:Agree goal, scope, participants, and capacity; <<#1D4060>>
:Select ready items and record sprint plan; <<#174A43>>
:Implement small reviewed changes; <<#1D4060>>
:Verify acceptance criteria and record evidence; <<#174A43>>
if (Item outcome demonstrated?) then (yes)
 :Record completed outcome; <<#174A43>>
else (no)
 :Record blocker or unfinished work; <<#174A43>>
endif
:Review goal and user-visible behavior; <<#1D4060>>
:Record retrospective actions and carryover; <<#174A43>>
:Update backlog and next planning inputs; <<#1D4060>>
stop
@enduml
```
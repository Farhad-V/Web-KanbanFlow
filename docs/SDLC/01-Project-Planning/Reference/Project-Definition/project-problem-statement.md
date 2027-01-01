# KanbanFlow Project Problem Statement

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Core problem

Teams organizing shared project work need to discover what tasks exist, who owns them, and where they sit in the workflow. When work information is scattered across notes, lists, and separate conversations, answering these questions can require manual reconstruction.

This is KanbanFlow's working problem hypothesis. Customer interviews, adoption studies, and quantified productivity improvements are not recorded in this document. The implemented application demonstrates a proposed response; it does not by itself validate the hypothesis.

## Context and affected users

KanbanFlow targets users who organize work through shared projects and task workflows.

| Stakeholder | Information need |
| --- | --- |
| Workspace owner | Understand workspace activity and administer membership. |
| Manager | Coordinate work and inspect priorities within permitted resources. |
| Member | Find assigned work, update its stage, and discuss it with collaborators. |
| Viewer | Inspect permitted progress without requiring management actions. |
| Maintainer or operator | Keep the application reliable, understandable, and supportable. |

Actual resource permissions are enforced by the backend. These user needs are not a complete authorization specification.

## Problem hypotheses and consequences

| Hypothesis | Possible consequence | Evidence to collect |
| --- | --- | --- |
| Work is recorded in disconnected places | Users cannot reliably find the current task list. | Observe how users locate and reconcile work. |
| Ownership is unclear | Users need additional communication to identify responsibility. | Observe task handoffs and ownership questions. |
| Workflow stage is hard to inspect | Progress is reported manually or becomes outdated. | Compare reported state with actual task state. |
| Discussions are detached from tasks | Context is lost when users return to the work. | Observe how users retrieve decisions and updates. |
| Too much work is active simultaneously | Teams struggle to identify overload. | Observe active-work policies and responses to limits. |

These consequences are hypotheses to investigate, not measured findings about existing users.

## Product response

| Need | KanbanFlow capability | Intended benefit |
| --- | --- | --- |
| Shared organization | Workspaces, projects, and boards | A common place to inspect related work. |
| Visible workflow | Ordered columns and tasks | Task stage and order can be inspected directly. |
| Clear ownership | Task assignment | Users can identify the assigned member. |
| Active-work control | Optional WIP limits | Applicable limits constrain additional active work. |
| Task context | Comments and activity history | Discussion and change context remain close to work. |
| Progress awareness | Database notifications and workspace analytics | Users can inspect relevant updates and summaries. |
| Understandable interaction | Search, navigation, themes, validation, and recovery feedback | Users can locate work and understand action outcomes. |

These capabilities are described in the [overview](overview-and-goals.md) and [project README](../../../../../README.md). Consult release records for historical delivery and validation.

## Representative user journey

1. Sign in and open a permitted workspace.
2. Select a project and board.
3. Locate a task and identify its assigned member and workflow stage.
4. Inspect relevant comments or activity.
5. Make a permitted update or move.
6. Confirm that the accepted change persists after refresh.
7. If the action fails, understand the feedback and see the server's accepted state.

This journey gives problem validation a concrete observation target. It does not assume that every role may perform every action.

## Success signals and evaluation

| Signal | Observation |
| --- | --- |
| Findability | A representative user locates the relevant task without assistance. |
| Ownership clarity | The user identifies the assigned member or recognizes that the task is unassigned. |
| Progress clarity | The user identifies the current workflow column and interprets it correctly. |
| Reliable updates | Accepted changes remain visible after refresh. |
| Error understanding | The user understands a rejected action and can choose a next step. |
| Collaboration context | Relevant discussion can be found from the task workflow. |

Record the scenario, environment, tested commit, user observations, and difficulties. Establish a baseline before setting numerical time-saving, adoption, satisfaction, or performance targets. Test counts alone do not demonstrate these outcomes.

## Validation approach

- Observe current task discovery, handoffs, and progress reporting before proposing productivity claims.
- Run representative journeys with authorized test accounts and isolated data.
- Include empty states, unassigned tasks, permission denials, failed requests, and WIP rejection.
- Check keyboard interaction and narrow layouts when evaluating usability.
- Separate user observations from automated correctness checks and historical release evidence.
- Feed confirmed difficulties into the [product backlog](../Project-Management/product-backlog.md).

No participant identities, research results, dates, or numerical outcomes should be invented to fill this plan.

## Boundaries and limitations

KanbanFlow does not promise to replace organizational decision-making, eliminate all communication, or guarantee productivity improvements. Billing, payroll, time tracking, offline editing, external task synchronization, and email/SMS delivery are outside the current working scope.

Shared software can make information visible, but task quality, workflow naming, ownership decisions, and regular updates still depend on team practices. Database availability, session configuration, and reliable mutation handling affect the user experience.

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. The dated QA correction records backend enforcement and direct/indirect regressions; verify affected candidates before claiming current acceptance.

## Related definitions and maintenance

- [Overview and goals](overview-and-goals.md)
- [Scope and stakeholders](scope-and-stakeholders.md)
- [System context](project-context-diagram.md)
- [Assumptions and constraints](assumptions-and-constraints.md)
- [Risks and success criteria](risks-and-success-criteria.md)
- [Release history](../../../07-Deployment-Release/Release-History/README.md)

Update this statement when user evidence, target users, or scope changes. Keep hypotheses distinct from validated findings and regenerate diagram previews after source edits.

## PlantUML diagram

[View KanbanFlow problem and product response](diagrams/project-problem-statement.png) · [Inline figure in numbered deliverable](../../01-%28PC%29-Project-Charter.md)

[Editable source](diagrams/project-problem-statement.puml)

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

title KanbanFlow Problem and Product Response
left to right direction
rectangle "Working problem hypotheses" {
 rectangle "Scattered work information" as S #1D4060
 rectangle "Unclear ownership and stage" as U #1D4060
 rectangle "Detached discussions" as D #1D4060
}
rectangle "KanbanFlow response" {
 rectangle "Shared boards and columns" as B #1D4060
 rectangle "Assignments and WIP limits" as A #1D4060
 rectangle "Comments and activity" as C #1D4060
}
rectangle "Intended outcomes" {
 rectangle "Discover who owns work\nand its current stage" as O #1D4060
 rectangle "Update work and verify\npersisted state" as P #174A43
}
S --> B
U --> A
D --> C
B --> O
A --> O
C --> P
note bottom of O
Validate with representative users.
No quantified productivity gain is established.
end note
@enduml
```
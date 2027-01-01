# KanbanFlow Sprints

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

This section provides guides and templates for planning, executing, and reviewing agreed sprints. It does not establish dated sprint history, staffing, velocity, or completion from repository commits. Historical delivery milestones are recorded in the [milestones index](../../../01-Project-Planning/Reference/Project-Management/milestones.md).

Use a sprint to pursue a clear user or operational outcome within agreed dates and available capacity. The guidance here complements KanbanFlow's backlog and ongoing workflow; it does not impose a fixed sprint length or invent commitments for the project.

## Find a guide

| Guide | Use it to | Expected record |
| --- | --- | --- |
| [Sprint planning](sprint-planning.md) | Agree the goal, capacity, scope, and dependencies | Selected items and explicit exclusions |
| [Sprint backlog](sprint-backlog.md) | Track selected work and acceptance criteria | Owner, state, blockers, and evidence per item |
| [Sprint record](sprint-record-template.md) | Capture sprint identity and closure | Dates, participants, baseline, changes, and outcome |
| [Daily progress](daily-progress.md) | Keep progress and blockers visible | Actual observations and next actions |
| [Definition of Ready](definition-of-ready.md) | Assess whether an item can be selected | Clear scope and feasible verification |
| [Definition of Done](definition-of-done.md) | Assess whether agreed work is complete | Demonstrated outcomes and relevant review/checks |
| [Sprint review](sprint-review.md) | Compare outcomes with acceptance criteria | Demonstrated results, gaps, and feedback |
| [Sprint retrospective](sprint-retrospective.md) | Improve the working process | Specific actions, owners, and follow-up |
| [Sprint metrics](sprint-metrics.md) | Interpret measured progress | Defined measures, sample limits, and evidence |

## Before starting

Agree a sprint identifier, start/end dates, participants, one coherent goal, and the source baseline. Identify the actual available capacity rather than assuming a team size or deriving effort from commit counts.

Select items from the [product backlog](../../../01-Project-Planning/Reference/Project-Management/product-backlog.md) after [refinement](../../../01-Project-Planning/Reference/Project-Management/backlog-refinement.md). Each selected item needs an observable outcome, acceptance criteria, an accountable owner, dependencies, and a verification approach. Apply the Definition of Ready before committing to implementation.

Items that require unresolved policy remain blocked for enforcement work. PB-001/DEC-003 records the completed owner-only membership correction; any new delegation requires its own policy decision before dependent implementation.

## Create an actual sprint record

Copy the relevant templates into a dedicated folder only after a sprint is agreed. This example is a suggested layout, not an existing sprint or scheduled commitment:

```text
docs/SDLC/05-Implementation/Reference/Sprints/sprint-001/
  README.md
  backlog.md
  progress.md
  review.md
  retrospective.md
```

Use the sprint record template for `README.md` and adapt the other templates to their purpose. Replace placeholders with actual dates, owners, scope, and evidence. Update copied relative links so they resolve from the new folder. If copying diagram references, adjust their paths or provide the relevant source and preview; do not leave broken references.

Link the actual sprint record from this index when it exists. Preserve completed records as historical evidence and label later corrections. No actual dated sprint is asserted by the example above.

## Work through the sprint

| Step | Record | Decision |
| --- | --- | --- |
| Plan | Goal, selected items, capacity, exclusions, baseline | Is scope feasible and sufficiently ready? |
| Execute | Implementation references, progress, blockers | What is needed to continue toward the goal? |
| Adapt | Reason for scope changes and effect on the goal | Should an item be split, deferred, or replaced? |
| Verify | Exact commit, environment, checks, results, and gaps | Are the acceptance criteria demonstrated? |
| Review | Completed and unfinished outcomes plus feedback | What is accepted and what returns to the backlog? |
| Retrospect | Process observations and owned actions | What should change in the next cycle? |

Use the backlog states consistently: Proposed, Ready, In progress, Blocked, In review, Verified, and Done. A blocked item includes its reason and next action. Verified identifies the tested revision and result; Done requires the agreed completion criteria. Reopen or recheck affected work when later changes invalidate the evidence.

Progress records should describe actual developments rather than repeat a plan as if it happened. Record material decisions in the [decision register](../../../01-Project-Planning/Reference/Project-Management/decision-register.md) and link them from the sprint so the same policy is not described differently in two places.

## Verification and completion

Use the [verification template](../../../07-Deployment-Release/Release-History/verification-template.md) for detailed check evidence. Record pass, fail, blocked, not run, and justified not-applicable states separately. Choose checks according to affected behavior and the [quality and risk plan](../../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md).

- Identify the implemented commit and the acceptance criteria it addresses.
- Record relevant automated checks and scoped review results.
- Verify affected browser journeys when interaction or visible state changes.
- Check relevant database contention boundaries with isolated data when locking behavior changes.
- Update affected documentation and preserve remaining defects and skipped checks.

Build success does not demonstrate usability. SQLite regressions do not establish MySQL contention behavior. Historical release test totals cannot be carried forward as new sprint evidence.

An item that fails completion criteria remains unfinished. At sprint closure, record its current state and next action, then refine or reselect it for future work. Do not mark it Done merely because the sprint's end date arrived.

## Review, retrospective, and metrics

The review compares demonstrated outcomes with the agreed goal and criteria. Identify what was accepted, what remains incomplete, and what feedback changes future priorities. Do not invent attendance, sign-off, or user feedback.

The retrospective concerns the working process. Choose actionable improvements with owners and a follow-up point; link unresolved actions when the next sprint is planned.

Use metrics only when their definitions and underlying observations are available. Distinguish scope changes from delivery, and keep blocked time or unfinished work visible. Do not infer velocity, dates, person-hours, or team performance from commits, test counts, or unfilled templates.

## Release and deployment boundary

Sprint completion, source merge, version publication, and deployment are separate events. A sprint review does not automatically authorize a tag, GitHub release, production update, or data operation. Link any separately completed release record to the sprint and use the [release checklist](../../../07-Deployment-Release/Release-History/release-checklist.md) and [upgrade guidance](../../../07-Deployment-Release/Release-History/upgrade-and-rollback.md).

Document outcomes at the tested revision even if `main` later advances. Keep open risks visible when planning a release; a successful sprint does not imply production readiness or successful recovery testing.

## Related guidance and maintenance

- [Documentation index](../../../../README.md)
- [Management sprint workflow](../../../01-Project-Planning/Reference/Project-Management/sprint-workflow.md)
- [Product backlog](../../../01-Project-Planning/Reference/Project-Management/product-backlog.md)
- [Traceability](../../../01-Project-Planning/Reference/Project-Management/traceability.md)
- [Milestones](../../../01-Project-Planning/Reference/Project-Management/milestones.md)
- [Release index](../../../07-Deployment-Release/Release-History/README.md)
- [Diagram guide](../../../../diagram-guide.md)

Keep this index and copied record links current when adding or moving sprint documents. Maintain the diagram source, embedded block, and preview together. Changes to these guides are process documentation; they do not prove that a sprint has been run.

## Sprint workflow diagram

![KanbanFlow sprint planning, execution, verification, and review workflow](diagrams/README.png)

[PlantUML source](diagrams/README.puml)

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

title KanbanFlow Sprint Planning and Evidence Workflow
start
:Agree goal, dates, participants, and baseline; <<#1D4060>>
:Select ready items and record dependencies; <<#174A43>>
:Implement and record progress or blockers; <<#174A43>>
:Verify acceptance criteria on exact commits; <<#174A43>>
if (Completion criteria met?) then (yes)
 :Record completed outcomes and evidence; <<#174A43>>
else (no)
 :Record unfinished work and next action; <<#174A43>>
endif
:Review feedback and retrospective actions; <<#1D4060>>
:Refine backlog for future planning; <<#1D4060>>
note right
Release publication and deployment
require their own checks and authorization.
end note
stop
@enduml
```

# KanbanFlow Resuming an Interaction — State Diagram

The requested `resume-state-diagram.md` filename describes resuming an interaction, not résumé document states. The states below are analysis labels; they are not stored task statuses or a implemented draft-resume feature.

## Conceptual states

| State | Meaning |
| --- | --- |
| Viewing | Permitted current resource is displayed |
| Editing | User changes candidate input |
| Submitting | Request is awaiting its result |
| Accepted | Server accepted the mutation; inspect refreshed/persisted state |
| Rejected | Validation/access/conflict failure is displayed |
| Access unavailable | Session/resource permission no longer permits interaction |

Resuming requires reassessing actual access and current data. Do not assume automatic draft restoration, offline persistence, or conflict merging. If needed, those require explicit requirements and evidence.

## Analysis questions

- What happens when membership or session changes during editing?
- How are pending requests, errors, and stale visible values handled?
- Does reload confirm accepted data or reveal an unresolved mismatch?
- Which actual recovery path lets the user safely continue?

Record observed behavior at the candidate revision. Link the [editing activity](resume-editing-activity.md) and [acceptance guidance](../../02-Requirements-Engineering/Reference/validation-and-acceptance-criteria.md). Changes to task business states need their own sourced transition model.

## Related guidance

See the [analysis index](../README.md), [requirements](../../02-Requirements-Engineering/README.md), [design](../../04-System-Design/README.md), and [diagram guide](../../../diagram-guide.md). Keep proposed behavior, inspected source, and actual check results distinct.

## PlantUML diagram

![KanbanFlow Resuming an Interaction — State Diagram](../Diagrams/resume-state-diagram.png)

[PlantUML source](../Diagrams/resume-state-diagram.puml)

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

title KanbanFlow Conceptual Editing States
state Viewing
state Editing
state Submitting
state Accepted
state Rejected
state "Access unavailable" as Unavailable
[*] --> Viewing
Viewing --> Editing
Editing --> Submitting
Submitting --> Accepted : accepted request
Submitting --> Rejected : invalid or conflicting request
Submitting --> Unavailable : access no longer permitted
Rejected --> Editing : reassess and correct
Accepted --> Viewing : refresh current data
Unavailable --> Viewing : valid session and access restored
@enduml
```

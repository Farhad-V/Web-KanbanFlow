# KanbanFlow Resuming Editing Activity

The `resume-editing-activity.md` filename is retained from the requested structure. Here “resume” means returning to a KanbanFlow editing interaction; this document does not define a résumé/CV feature.

This activity is a conceptual failure/recovery analysis, not proof of automatic draft saving or offline support.

## Interaction boundaries

| Step | Analysis requirement |
| --- | --- |
| Return to an edit interaction | Check actual session and current resource access |
| Load current data | Distinguish server state from any stale client values |
| Edit and submit | Apply actual validation and authorization |
| Accepted mutation | Observe visible state and persisted result |
| Rejected mutation | Provide appropriate feedback and inspect actual recovery behavior |

If access expired or membership changed, do not assume the earlier editing permission remains valid. Specify recovery through actual authentication/navigation behavior. A requirement for draft retention must be separately proposed and agreed; it is not established here.

## Preconditions and authoritative state

Identify the actor, resource, parent workspace/project/board, and operation before evaluating recovery. Reading a resource and changing it are separate permissions. A previously opened form does not establish current permission to submit.

Use current server data as the persisted baseline. Any values still visible in a component are client state until an accepted mutation is verified. Refreshing or navigating away may discard those values; assess each actual form rather than promising automatic restoration.

Inspect the relevant page/form, API helper, controller, validation rules, and authorization policy together. For task interactions, include the board authorization and nested resource checks. See the [domain model](domain-model.md) and [business rules](business-rules-catalog.md).

## Activity and recovery decisions

1. Return to the resource and resolve the current session. Follow the implemented authentication flow if the session is unavailable.
2. Load the resource and check current access. If it is unavailable or access was removed, show the implemented recovery/navigation outcome without exposing restricted data.
3. Compare any remaining client values with the loaded baseline. Record whether the actual interface retains or discards edits; draft persistence is a separate proposed capability.
4. Edit and submit through the existing API. The server must evaluate authorization and validation for this request.
5. For an accepted response, observe the resulting interface and reload/read the resource to verify persisted values.
6. For a rejection, classify the cause and evaluate the implemented feedback and recovery. For an uncertain connection outcome, establish server state before deciding whether another submission is appropriate.

| Outcome | Analysis and verification focus |
| --- | --- |
| Invalid input | Correct actionable fields; verify the rejected request did not persist the invalid change |
| Expired session | Inspect authentication recovery and re-evaluate access after signing in |
| Membership or role changed | Verify the server rejects unauthorized mutation; earlier access is insufficient |
| Resource removed or parent mismatch | Verify actual response and navigation; do not silently recreate the resource |
| WIP or other domain rule rejection | Inspect the applicable operation and server rule; confirm state remains consistent |
| Connection loss or timeout | The response is unknown; inspect persisted state before retrying |
| Other actor changes the resource | Evaluate stale input behavior; conflict detection and merging require separate evidence |
| Cancel, refresh, or navigate away | Record actual edit retention and persisted state; do not assume unsaved values survive |

Automatic retries, saved drafts, conflict merging, and offline editing are not established by this activity model. If proposed, assign explicit requirements and acceptance cases before reporting them as supported.

## Verification scenarios

| Scenario | Evidence to capture |
| --- | --- |
| Authorized valid edit | Initial values, submitted values, response, visible update, and fresh persisted read |
| Invalid edit | Validation feedback and persisted baseline after rejection |
| Session expires while form is open | Submission response, authentication recovery, and subsequent access check |
| Access revoked while form is open | Actor membership/role before and after, denied request, and persisted result |
| Resource changes or disappears | Fresh resource state, submission result, and recovery navigation |
| Response interrupted | Whether the server committed the change and how duplicate submission is avoided or detected |
| Cancel or reload | Which client values survive and whether any mutation occurred |

Use isolated records and redact credentials, cookies, tokens, and private task content. Record the tested commit, environment, and exact form; one successful edit does not validate every resource or recovery path. A proposed scenario remains unverified until its observations are recorded.

## Handoff and open decisions

Route missing feedback or unsafe recovery to a scoped backlog item with reproduction steps, expected behavior, and an acceptance case. Record unresolved draft retention, concurrent edit, and retry decisions in [analysis decisions](analysis-decisions-and-open-questions.md). Link verification evidence through the [traceability guidance](../../01-Project-Planning/Reference/Project-Management/traceability.md).

## Evidence record

Record candidate, actor, session/resource conditions, input, observed response, and persisted state. Test rejected input and relevant stale/removal cases in isolated data. A visible form alone does not demonstrate a successful accepted edit.

See [data flow](data-flow-diagram.md), [roles requirements](../../02-Requirements-Engineering/Reference/roles-and-use-cases.md), and [acceptance guidance](../../02-Requirements-Engineering/Reference/validation-and-acceptance-criteria.md).

## Related guidance

See the [analysis index](../README.md), [requirements](../../02-Requirements-Engineering/README.md), [design](../../04-System-Design/README.md), and [diagram guide](../../../diagram-guide.md). Keep proposed behavior, inspected source, and actual check results distinct.

## PlantUML diagram

![KanbanFlow Resuming Editing Activity](../Diagrams/resume-editing-activity.png)

[PlantUML source](../Diagrams/resume-editing-activity.puml)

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

title KanbanFlow Returning to an Editing Interaction
start
:Resolve current session; <<#40345C>>
if (Session available?) then (yes)
  :Load current resource and reassess access; <<#40345C>>
else (no)
  :Follow authentication recovery; <<#40345C>>
  stop
endif
if (Resource accessible?) then (yes)
  :Establish server baseline; <<#1D4060>>
  :Inspect remaining client values; <<#1D4060>>
  :Edit and submit; <<#1D4060>>
else (no)
  :Show applicable access or resource recovery; <<#40345C>>
  stop
endif
:Server checks current authorization and validation; <<#40345C>>
if (Accepted response?) then (yes)
  :Observe update and verify persisted values; <<#174A43>>
else (no or unknown)
  if (Definite rejection?) then (yes)
    :Classify failure and inspect feedback; <<#51402C>>
    :Verify persisted state and recovery; <<#174A43>>
  else (unknown)
    :Read authoritative state before considering retry; <<#1D4060>>
  endif
endif
:Record evidence and unresolved decisions; <<#51402C>>
stop
@enduml
```

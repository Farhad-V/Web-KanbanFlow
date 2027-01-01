# KanbanFlow Decision Register

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and evidence rules

This register records material product and implementation choices and keeps unresolved questions visible. It distinguishes observed implementation from an explicit approval record.

The entries below are grounded in repository behavior and release documentation. They do not invent approvers, decision dates, rejected alternatives, or discussion history. Publication dates identify releases, not necessarily the date a decision was made.

## Decision index

| ID | Subject | State | Evidence |
| --- | --- | --- | --- |
| DEC-001 | Product name KanbanFlow; repository/folder name Web-KanbanFlow | Implemented | [Project README](../../../../../README.md) and [v1.0.2 record](../../../07-Deployment-Release/Release-History/v1.0.2.md). |
| DEC-002 | Light, Dark, and System themes with browser-local preference | Implemented | [v1.1.0 record](../../../07-Deployment-Release/Release-History/v1.1.0.md) and [frontend theme implementation](../../../../../frontend/src/components/theme). |
| DEC-003 | Manager membership operations and indirect role changes | Implemented | [Known issue history](../../../../../CHANGELOG.md) and [PB-001](product-backlog.md). |

IDs are stable references. Add new decisions when there is a material question or outcome to record; do not turn every ordinary implementation detail into a policy record.

## DEC-001 — Naming

### Context and outcome

The product is named KanbanFlow. The GitHub repository and current local project folder use Web-KanbanFlow. Product-facing titles and documentation should use the product name; repository/setup paths use the repository name.

### Evidence and consequences

The [README](../../../../../README.md) and frontend package metadata reflect the product name. The [v1.0.2 release record](../../../07-Deployment-Release/Release-History/v1.0.2.md) records naming changes. The local folder rename was pending at that historical release and is now complete.

Renaming requires updating setup links and references without rewriting historical release claims. No separate approver/date record or rejected-option analysis is reconstructed here.

### State

Implemented. Review new user-facing strings and setup references for naming consistency when changed.

## DEC-002 — Themes and preference storage

### Context and outcome

The application supports Light, Dark, and System appearance. System follows the browser's system appearance signal. The selected preference is stored in the browser and synchronized between tabs through the implemented theme behavior.

### Evidence and consequences

The [v1.1.0 release](../../../07-Deployment-Release/Release-History/v1.1.0.md) records themes and historical browser validation. [Theme source](../../../../../frontend/src/components/theme) is the implementation evidence.

Browser-local storage does not provide shared account preferences across devices. Theme changes affect contrast, focus, and readability throughout the interface, so affected views require browser checks.

### State

Implemented. New view styling should remain compatible with all supported theme modes. Historical checks are not fresh validation for later UI changes.

## DEC-003 — Manager membership policy

### Outcome — 2026-10-10

Membership additions, removals, and role updates are owner-only. Managers retain project/board management and permitted activity visibility through a separate `manageProjects` permission. This closes the remove/re-add route as well as direct role changes.

The user requested all QA findings be fixed. The conservative owner-only option was selected and communicated before implementation. It reduces manager autonomy without introducing membership-history storage. Any future delegation needs an explicit safe policy and regression coverage.

### Evidence and state

Implemented locally. Three regression checks failed against the prior behavior; the corrected membership suite and complete backend suite pass. Existing owner operations, owner protection, manager project creation, and broader authorization tests remain passing. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md). Publication and production deployment are separate states.

## Decision states

| State | Meaning |
| --- | --- |
| Open | Question unresolved; options may be under review. |
| Decided | An explicit outcome is recorded, with actual authorization evidence where applicable. |
| Implementing | The decided change is in progress. |
| Implemented | Source and relevant verification demonstrate the outcome. |
| Superseded | A later identified decision replaces the outcome. |
| Withdrawn | The proposal is intentionally abandoned with a recorded reason. |

For historical implemented behavior without a separate approval record, state that limitation. Do not fabricate a transition history.

## New decision template

| Field | Required content |
| --- | --- |
| ID and title | Stable reference and specific question. |
| Context | User problem, current behavior, and constraints. |
| Options | Viable alternatives and relevant consequences. |
| Outcome | Actual chosen rule, or explicitly unresolved. |
| Rationale | Recorded reasons, not reconstructed assumptions. |
| Authorization and date | Actual approver/evidence and date when available; otherwise not recorded. |
| Dependencies | Blocked backlog items, operational requirements, or prerequisite changes. |
| Implementation | Exact commit or pull request when delivered. |
| Verification | Scenarios/results and known gaps tied to an exact environment and commit. |
| Follow-up | Review trigger or superseding decision reference. |

## Review and change process

1. Identify the material question and affected stakeholders.
2. Collect implementation evidence and relevant constraints.
3. Compare options, including permission, data, compatibility, and operational effects.
4. Record the explicit outcome and unresolved details.
5. Link affected backlog items and scoped implementation.
6. Verify the delivered behavior before marking implementation complete.
7. Update related documentation and retain superseded history.

A decision record does not automatically authorize publication, deployment, or unrelated work. Preserve the user's explicit scope and actual approval evidence.

## Traceability and maintenance

Link decisions through [feature traceability](traceability.md) and [documentation traceability](documentation-traceability.md). Use the [verification template](../../../07-Deployment-Release/Release-History/verification-template.md) for check evidence.

Review the register when policy, architecture, compatibility, or scope changes. Keep implemented outcomes separate from roadmap proposals, historical release checks, and open risks. Synchronize the PlantUML source and rendered preview.

## PlantUML diagram

![KanbanFlow decision lifecycle](diagrams/decision-register.png)

[Editable source](diagrams/decision-register.puml)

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

title KanbanFlow Decision Lifecycle
start
:Record question, context, and evidence; <<#174A43>>
:Compare options and consequences; <<#1D4060>>
if (Explicit decision recorded?) then (yes)
 :Record outcome and actual approval evidence; <<#174A43>>
 :Implement scoped change; <<#1D4060>>
 :Verify enforcement and update documentation; <<#174A43>>
 if (Outcome demonstrated?) then (yes)
  :Mark implemented with commit and checks; <<#174A43>>
 else (no)
  :Keep implementation or verification gap open; <<#1D4060>>
 endif
else (no)
 :Keep decision open; <<#1D4060>>
 :Record next question and blocked dependencies; <<#51402C>>
endif
stop
@enduml
```
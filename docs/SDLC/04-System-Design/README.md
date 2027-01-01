# KanbanFlow Design

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Numbered phase deliverables

- [01 (HLD) High Level Design](01-(HLD)-High-Level-Design.md)
- [02 (LLD) Low Level Design](02-(LLD)-Low-Level-Design.md)
- [03 (UX) User Experience Design](03-(UX)-User-Experience-Design.md)
- [04 (UI) User Interface Design](04-(UI)-User-Interface-Design.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [Software Design Description (SDD)](Reference/Evidence-Summaries/01-Architecture/SDD.md)
- [API and data design](Reference/Evidence-Summaries/02-Data/API-DATA-DESIGN.md)
- [UI/UX design deliverable](Reference/Evidence-Summaries/03-UX/UI-DESIGN.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Purpose and evidence

This catalog connects requirements and analysis to frontend, API, authorization, data, and operational design. Documents distinguish source-observed behavior from proposed capabilities; documentation completion does not establish runtime verification.

Retained `resume-*` filenames refer to KanbanFlow resource interactions, not a resume/CV feature. File storage, downloads, PDF rendering, password change, and public resource sharing are proposed extensions where no current endpoint is established. Public entry pages are distinct from anonymous access to protected resources.

## Design catalog

For the design tokens, rendered example screens and the standalone interactive fixture, start with the [visual preview](../../prototype/README.md). This is separate from application verification.

| Document | Focus |
| --- | --- |
| [Authentication and Authorization](Reference/authentication-and-authorization.md) | Resolve session and CSRF state |
| [Authorization Decision Flow](Reference/authorization-decision-flow.md) | Resolve actor and nested resource ancestry |
| [Component Diagram](Reference/component-diagram.md) | Route pages and shared frontend components |
| [Data Model and ERD](Reference/data-model-and-erd.md) | Workspace and membership |
| [Design Decisions and Tradeoffs](Reference/design-decisions-and-tradeoffs.md) | Identify material design question |
| [Design Guide](Reference/design.md) | Read requirements and analysis |
| [Download Decision](Reference/download-decision.md) | Propose artifact and audience |
| [Editor Interaction Flow](Reference/editor-interaction-flow.md) | Load current resource and permission context |
| [Error Handling Design](Reference/error-handling-design.md) | Classify failure at its boundary |
| [File Storage and Update Design](Reference/file-storage-and-update-design.md) | Define proposed attachment ownership and lifecycle |
| [Password Change Sequence](Reference/password-change-sequence-diagram.md) | Define password change or recovery requirement |
| [PDF Rendering Design](Reference/pdf-rendering-design.md) | Define proposed report and visible data scope |
| [Private File Access Sequence](Reference/private-file-access-sequence-diagram.md) | Resolve proposed file and owning resource |
| [Public Access Sequence](Reference/public-access-sequence-diagram.md) | Identify public entry point |
| [Repository Layout](Reference/repository-layout.md) | Frontend pages features and shared components |
| [Resource Deletion Sequence](Reference/resume-deletion-sequence-diagram.md) | Resolve resource ancestry and deletion authority |
| [Resource Update Sequence](Reference/resume-update-sequence-diagram.md) | Load baseline and prepare allowed resource changes |
| [Route and Request Contracts](Reference/route-and-request-contracts.md) | Match frontend operation to backend route |
| [Schema Reference](Reference/schema-reference.md) | Read migration schema and foreign keys |
| [Site Map](Reference/site-map.md) | Home and guest login or registration |
| [System Architecture Diagram](Reference/system-architecture-diagram.md) | React browser and configured HTTP client |
| [UI and Accessibility Design](Reference/ui-and-accessibility-design.md) | Identify journey and shared UI patterns |

## Inputs and design boundaries

Use the [requirements catalog](../02-Requirements-Engineering/README.md) for intended behavior and acceptance constraints, and [analysis](../03-System-Analysis/README.md) for domain rules, data flows, threats, and unresolved questions. Compare both with the candidate source before describing a control as implemented.

The design follows the workspace → project → board → column → task hierarchy. The React client presents interactions; Laravel endpoints enforce current authorization, validation, and domain constraints. Migrations define physical schema. Client route guards, diagrams, and policy declarations alone do not establish an endpoint's complete behavior.

## Choosing a starting document

| Change or question | Start here | Cross-check |
| --- | --- | --- |
| System or component boundary | [Architecture](Reference/system-architecture-diagram.md), [components](Reference/component-diagram.md) | Routes, repository layout, and actual deployment configuration |
| Identity or resource access | [Authentication](Reference/authentication-and-authorization.md), [authorization flow](Reference/authorization-decision-flow.md) | Current membership, private visibility, nested ancestry, and threat model |
| Data or migration change | [Data model](Reference/data-model-and-erd.md), [schema](Reference/schema-reference.md) | Migrations, existing rows, domain rules, and recovery plan |
| Form, navigation, or task interaction | [Editor flow](Reference/editor-interaction-flow.md), [site map](Reference/site-map.md), [UI/accessibility](Reference/ui-and-accessibility-design.md) | Request contract, errors, themes, keyboard behavior, and persisted state |
| Mutation or deletion | [Update sequence](Reference/resume-update-sequence-diagram.md), [deletion sequence](Reference/resume-deletion-sequence-diagram.md) | Actual controller path, transactions, soft deletion, and ordering effects |
| New extension | Relevant file/PDF/download/password topic | Scope approval, decision register, route/schema changes, and acceptance cases |

## Required design record

For a scoped change, record the following before treating the design as ready for implementation:

- Requirement or backlog reference, actor, operation, and expected outcome.
- Current source behavior and candidate commit, separated from the proposed change.
- Affected UI components, routes, request/response contracts, policies, and persisted resources.
- Loading, empty, success, validation, denied-access, unavailable-resource, and uncertain-response behavior where applicable.
- Theme, keyboard, focus, and announcement expectations for affected interactions.
- Data migration, transaction, contention, backup, and rollback implications where applicable.
- Material alternatives, actual decision status, acceptance cases, and unresolved dependencies.

Do not invent an owner, approved decision, runtime measurement, or completed check. Capture missing evidence explicitly and link the responsible work item when one exists.

## Completion and handoff criteria

| Criterion | Review evidence |
| --- | --- |
| Scope is explicit | Existing behavior, proposed change, and excluded capabilities are distinguishable |
| Interfaces agree | Client calls and endpoint contracts align; failures and nested identifiers are specified |
| Authority is enforced | Actual server path applies the required visibility and mutation checks |
| Data consequences are understood | Constraints, concurrency, deletion, migration, and recovery impacts are documented as applicable |
| Interaction is reviewable | Normal and failure states include theme and keyboard expectations |
| Decisions are traceable | Alternatives, selected direction, remaining questions, and references are recorded |
| Documentation is consistent | Relative links resolve; embedded PlantUML matches its source; preview renders |
| Verification is planned | Relevant positive/negative cases and environment limitations are identified |

Passing a design review authorizes neither a claim that implementation passes tests nor a deployment. Hand the scoped package to [implementation](../05-Implementation/README.md), connect its acceptance cases to [testing](../06-Testing/README.md), and record actual results with the [verification template](../07-Deployment-Release/Release-History/verification-template.md). Source rollback does not restore deleted data; SQLite checks do not establish MySQL contention behavior.

## Maintenance and diagram conventions

Update related design documents when authentication, membership, private visibility, nested contracts, schema, component boundaries, or interaction behavior changes. Revisit proposed extensions when a concrete requirement is approved; retain their proposed status until implementation evidence exists.

Each topic contains an embedded PlantUML block, an editable `.puml` file, and a PNG preview under `diagrams/`. Keep the block and source identical, regenerate the preview after a source change, and inspect its readability. Conceptual entity diagrams are not complete physical schema specifications; proposed sequence diagrams are not proof of existing endpoints.

Use [documentation traceability](../01-Project-Planning/Reference/Project-Management/documentation-traceability.md) and the [diagram guide](../../diagram-guide.md) to keep changes connected to their source and evidence.

## Review sequence

1. Establish the requirement and current source behavior.
2. Trace the actor, route, component, authorization, and persisted resource.
3. Specify normal, rejected, unavailable, and uncertain outcomes.
4. Record material decisions, acceptance cases, and operational implications.
5. Verify the implemented candidate and retain unresolved gaps.

The membership remove/re-add authority issue remains DEC-003/PB-001. A diagram or proposed restriction does not resolve it.

## Related guidance

- [SDLC index](../README.md)
- [Analysis](../03-System-Analysis/README.md)
- [Decision register](../01-Project-Planning/Reference/Project-Management/decision-register.md)
- [Diagram guide](../../diagram-guide.md)

## PlantUML workflow

![Design workflow](Diagrams/workflow.png)

[Editable source](Diagrams/workflow.puml)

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

title KanbanFlow Design Review and Handoff
start
:Read requirements, analysis, and candidate source; <<#1D4060>>
:Separate current behavior from proposed change; <<#1D4060>>
:Specify UI, request, authority, and data boundaries; <<#174A43>>
:Define failure states and operational implications; <<#51402C>>
:Link decisions and acceptance cases; <<#1D4060>>
if (Unresolved material design question?) then (yes)
 :Record dependency and revise affected design; <<#174A43>>
 :Keep unresolved status visible; <<#51402C>>
else (no)
 :Review scope, contracts, and diagram consistency; <<#1D4060>>
 :Hand design to implementation and testing; <<#174A43>>
endif
:Record actual verification separately from design readiness; <<#174A43>>
stop
@enduml
```

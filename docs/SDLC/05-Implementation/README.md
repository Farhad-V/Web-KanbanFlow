# KanbanFlow Implementation

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Numbered phase deliverables

- [01 (BFD) Backend Foundation and Data](01-(BFD)-Backend-Foundation-and-Data.md)
- [02 (BE) Backend Features](02-(BE)-Backend-Features.md)
- [03 (UIF) UI Foundation](03-(UIF)-UI-Foundation.md)
- [04 (FE) Frontend Features](04-(FE)-Frontend-Features.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [Implementation summary](Reference/Evidence-Summaries/01-Implementation/IMPLEMENTATION-SUMMARY.md)
- [Build and verification handoff](Reference/Evidence-Summaries/02-Verification/BUILD-AND-VERIFICATION.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Purpose

This phase turns agreed requirements and design decisions into reviewable application changes. Implementation is complete for a particular change only when its acceptance cases and proportionate checks have evidence. The existence of this documentation does not certify every feature or production deployment.

## Document catalog

| Document | Responsibility |
| --- | --- |
| [Implementation](Reference/implementation.md) | Code boundaries, server authority, and change requirements. |
| [Development workflow](Reference/development-workflow.md) | Local preparation, scoped development, and verification. |
| [Dependency baseline](Reference/dependency-baseline.md) | Manifests, lockfiles, runtime alignment, and dependency changes. |
| [Implementation status](Reference/implementation-status.md) | Source-backed capabilities, open issues, and evidence limits. |
| [Change delivery](Reference/change-delivery.md) | Review, commit, synchronization, and release handoff. |

## Inputs and outputs

Inputs are an agreed problem, acceptance cases, affected design contracts, and an inspected repository state. Outputs are a focused change, relevant regression coverage, updated documentation, and a record of actual checks, limitations, and delivery identity. Unresolved policy questions return to analysis rather than becoming accidental implementation decisions.

## How to use this section

Start with [implementation status](Reference/implementation-status.md) to distinguish existing capabilities, known issues, and proposed functionality. Use [implementation guidance](Reference/implementation.md) to identify the actual code and authority boundaries, then [development workflow](Reference/development-workflow.md) for local preparation and checks. Consult [dependency baseline](Reference/dependency-baseline.md) when runtime or packages are affected. Finish with [change delivery](Reference/change-delivery.md) and a candidate-specific verification record.

This index coordinates those guides; it is not a substitute for route/controller evidence, acceptance criteria, or environment-specific deployment procedures.

## Entry checklist

- Identify the problem or backlog item, intended actor, observable outcome, and exclusions.
- Confirm acceptance criteria and relevant design/request/data contracts.
- Inspect branch, remote, working-tree changes, instructions, and affected consumers.
- Identify policy questions, dependency/runtime changes, migration needs, and recovery implications.
- Choose meaningful verification layers and isolated fixtures before editing.

If the intended permission policy is unresolved, return the question to [analysis decisions](../03-System-Analysis/Reference/analysis-decisions-and-open-questions.md) and the [decision register](../01-Project-Planning/Reference/Project-Management/decision-register.md). Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Responsibilities and handoffs

| Responsibility | Required contribution |
| --- | --- |
| Scope and policy | State the accepted behavior and resolve material authority questions. |
| Implementation | Trace affected callers, controllers/policies, and persistence; preserve unrelated work. |
| Review | Assess contracts, authorization, integrity, maintainability, and the final diff. |
| Verification | Record actual checks for the candidate and environment, including failures and gaps. |
| Delivery | Identify published commits and any separately authorized release/deployment operation. |

These are responsibilities rather than an assigned staffing roster. One person may perform multiple activities; do not invent reviewers, approvals, or dates.

## Change categories and verification

| Change category | Implementation attention | Relevant evidence |
| --- | --- | --- |
| API or authority | Nested ancestry, invoked policies, validation, response contracts, indirect operations. | Relevant backend assertions and denied-path cases. |
| Ordering or WIP | Dedicated movement contracts, transactions/locks, stale data, accepted persistence. | Backend regressions, browser recovery, and isolated MySQL contention checks when affected. |
| UI or shared controls | Pending/empty/error states, representative consumers, themes, keyboard/focus. | Frontend lint/build plus affected browser observations. |
| Dependencies or schema | Lockfiles, runtime compatibility, existing records, migration/recovery consequences. | Installation and affected behavior checks in the relevant environment. |
| Documentation | Source accuracy, local links, diagrams, and evidence boundaries. | Link checks, embedded/source consistency, rendered previews, and patch formatting. |

Backend tests use in-memory SQLite; they do not prove MySQL locking behavior. Frontend lint/build do not prove usability or accessibility. Configured CI jobs and historical release results are not fresh passing evidence. See [verification layers](../06-Testing/Reference/verification-layers.md).

## Minimum change evidence

Connect the requirement or backlog item to the design decision, changed paths, exact candidate, acceptance cases, observed results, and residual issues. Record a before/after example when it makes the behavior clearer. Use [testing verification records](../06-Testing/Reference/verification-record-template.md) and [documentation traceability](../01-Project-Planning/Reference/Project-Management/documentation-traceability.md); retain failure evidence rather than replacing it with an unsupported success statement.

## Boundaries after implementation

An implemented change may still await verification, review, release, or runtime rollout. Proposed attachment, PDF/export, public-sharing, and password-change design material does not establish implemented endpoints. Soft deletion does not establish physical erasure, descendant restoration, or a restore UI.

Hand verified candidates to [testing](../06-Testing/README.md) and [release guidance](../07-Deployment-Release/Release-History/README.md) as appropriate. Runtime changes use [deployment](../07-Deployment-Release/README.md); defects and follow-up work return through [maintenance](../08-Maintenance-Evolution/README.md). Preserve historical records when current status changes.

## Phase exit

- Behavior meets the stated acceptance cases, including denial and failure paths where relevant.
- Server authorization, resource ancestry, data integrity, and unrelated work are preserved.
- Relevant checks have recorded results for the candidate; failures remain visible.
- Dependencies, migrations, operational changes, and rollback implications are explained.
- Review and delivery evidence link to the resulting commit. A push is not a deployment.

## Related guidance

See [SDLC index](../README.md), [design catalog](../04-System-Design/README.md), [requirements](../02-Requirements-Engineering/README.md), [traceability](../01-Project-Planning/Reference/Project-Management/traceability.md), and [testing phase](../06-Testing/README.md).

## PlantUML diagram

![KanbanFlow Implementation Phase](Diagrams/workflow.png)

[Editable PlantUML source](Diagrams/workflow.puml)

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

title KanbanFlow Implementation Phase and Evidence Handoff
start
:Identify requirement, acceptance cases, and repository state; <<#1D4060>>
if (Material policy or contract unresolved?) then (yes)
 :Return question to analysis and decision register; <<#1D4060>>
 :Record dependency before implementation; <<#174A43>>
else (no)
 :Trace affected client, API authority, and persistence; <<#174A43>>
 :Implement scoped change and meaningful regression coverage; <<#1D4060>>
 :Review final diff and update affected documentation; <<#1D4060>>
 :Collect candidate-specific checks and environment limits; <<#1D4060>>
 if (Affected acceptance criteria demonstrated?) then (yes)
  :Hand off reviewed candidate for authorized delivery; <<#1D4060>>
 else (no)
  :Keep failed or unverified criteria visible; <<#1D4060>>
  :Correct scoped defect or record remaining blocker; <<#174A43>>
 endif
endif
:Link evidence, residual issues, and next phase; <<#1D4060>>
stop
@enduml
```

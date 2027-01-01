# KanbanFlow SDLC — 03 Analysis

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Analysis connects agreed requirements to an evidence-based understanding of affected behavior, data, permissions, and technical constraints. Reproduce a defect when applicable, distinguish supported causes from hypotheses, and compare bounded approaches before handing work to design.

This folder provides investigation guides and conceptual models. It does not establish a newly reproduced defect, complete security audit, exact physical database schema, or fresh application test result.

## Numbered phase deliverables

- [01 (FS) Feasibility Study](01-(FS)-Feasibility-Study.md)
- [02 (CSA) Current System Analysis](02-(CSA)-Current-System-Analysis.md)
- [03 (PDM) Process and Data Models](03-(PDM)-Process-and-Data-Models.md)
- [04 (SP) System Proposal](04-(SP)-System-Proposal.md)

The established guides, diagrams, deliverable records and historical evidence below remain authoritative at their existing paths.

## Core deliverables

- [System analysis](Reference/Evidence-Summaries/01-Models/SYSTEM-ANALYSIS.md)
- [Data and workflow analysis](Reference/Evidence-Summaries/02-Workflows/DATA-FLOWS.md)

[All SDLC deliverables](../DELIVERABLES.md)

## Guides in this folder

| Guide | Use it for |
| --- | --- |
| [Analysis process](Reference/analysis.md) | Baseline, observations, hypotheses, impact, and approach |
| [Decisions and open questions](Reference/analysis-decisions-and-open-questions.md) | Evidence, trade-offs, unresolved dependencies, and actual decisions |
| [Business rules catalog](Reference/business-rules-catalog.md) | Domain rules and source/policy boundaries |
| [Data classification and lifecycle](Reference/data-classification-and-lifecycle.md) | Storage, access, derived data, and lifecycle questions |
| [Data flow diagram](Reference/data-flow-diagram.md) | Browser/API/database flow and response/recovery boundaries |
| [Domain model](Reference/domain-model.md) | Conceptual hierarchy and model-change implications |
| [Resuming editing activity](Reference/resume-editing-activity.md) | Returning to editing with current access and data |
| [Resuming interaction state diagram](Reference/resume-state-diagram.md) | Conceptual editing, submission, acceptance, and rejection states |
| [Threat model and risk analysis](Reference/security-threat-model-and-risk-analysis.md) | Bounded misuse scenarios, controls, and residual risks |

The retained `resume-*` filenames refer to resuming KanbanFlow interactions. They do not define a CV feature, stored task statuses, automatic draft recovery, or offline editing support. Conceptual models must not be presented as implemented features.

## Inputs

| Input | Investigation use |
| --- | --- |
| [Requirements](../02-Requirements-Engineering/README.md) | Outcome, actors, constraints, and acceptance boundaries |
| [Planning](../01-Project-Planning/README.md) | Scope, dependencies, and agreed next step |
| Source and relevant tests | Actual routes, controllers, policies, frontend calls, migrations, and models |
| [Decision register](../01-Project-Planning/Reference/Project-Management/decision-register.md) | Established policy and unresolved choices |
| [Quality and risk plan](../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) | Material consequences and verification needs |
| [Product backlog](../01-Project-Planning/Reference/Project-Management/product-backlog.md) | Candidate references and follow-up work |

Identify the exact baseline and relevant environment. A historical release result supports its recorded revision, not a later candidate. Record local changes if they affect the inspected or tested behavior.

## Investigation workflow

1. Restate expected behavior and the actual observation or question.
2. Identify the owning requirement and affected user journey.
3. Inspect relevant source boundaries before broadening investigation.
4. Reproduce or perform discriminating checks where appropriate and authorized.
5. Separate evidence-backed causes from hypotheses and unknowns.
6. Assess dependencies, data compatibility, failure paths, and viable approaches.
7. Record a scoped recommendation and evidence plan, or a bounded next investigation.

Analysis should answer the material question without claiming certainty unsupported by the evidence. Keep unrelated findings as tracked follow-up rather than expanding implementation scope silently.

## Boundaries to inspect

| Boundary | Questions |
| --- | --- |
| Session | Do actual hosts/origins and expired-session behavior match the journey? |
| Authorization | Do membership, role, ancestry, and visibility checks apply together? |
| Data exposure | Are nested, aggregate, activity, and notification responses appropriately scoped? |
| Persistence | What is accepted, rejected, or unchanged after reload? |
| Ordering and WIP | Which locks, state checks, and contention conditions matter? |
| Interface recovery | Do loading, rejection, rollback, keyboard, and focus paths remain understandable? |
| Compatibility | Are configuration, assets, schema, or data changes needed? |

Policy methods alone do not describe an endpoint's complete access boundary. Read surrounding controllers/request guards and visibility scopes. Conceptual domain diagrams do not establish exact keys, cardinalities, or deletion cascades.

## Evidence and known dependencies

Use the [verification template](../07-Deployment-Release/Release-History/verification-template.md) for actual checks, with revision, environment, result, and limits. Build success does not establish usability; SQLite tests do not establish MySQL contention behavior. Missing or blocked checks remain explicit.

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. Record actual decisions in their owning register.

## Outputs and design handoff

| Output | Expected content |
| --- | --- |
| Findings | Expected/observed behavior and source or runtime evidence |
| Cause assessment | Supported explanation, alternative hypotheses, and limitations |
| Impact map | Affected UI/API/data/access boundaries and dependencies |
| Approach comparison | Viable options, trade-offs, and compatibility implications |
| Scoped recommendation | Bounded next step and actual decision or pending agreement |
| Verification plan | Criteria, relevant checks, environment needs, and known gaps |

Hand work to [04 Design](../04-System-Design/README.md) when evidence supports the bounded next step. Essential uncertainty may instead require another investigation or block dependent implementation. Do not invent approval, estimates, or a completed design to satisfy the phase label.

## Review and maintenance

- Findings identify their actual baseline and evidence.
- Hypotheses and conceptual models are clearly labeled.
- Relevant access, data, and recovery boundaries are assessed.
- Dependencies and policy questions remain visible.
- The proposed approach preserves the requirement's outcome and scope.
- Verification limits and residual risks are explicit.
- Material decisions and corrections preserve traceability.

Link needs, decisions, implementation, and checks using [traceability](../01-Project-Planning/Reference/Project-Management/traceability.md). Preserve superseded findings and explain changed evidence. Exclude secrets and unnecessary personal information from records and diagrams.

Analysis completion, implementation completion, merge, publication, and deployment remain separate events. Use [release guidance](../07-Deployment-Release/Release-History/README.md) for delivery decisions; analysis establishes no production capacity or restore guarantee.

## Related indexes

- [SDLC index](../README.md)
- [Documentation index](../../README.md)
- [Project context](../01-Project-Planning/Reference/Project-Definition/project-context-diagram.md)
- [Diagram guide](../../diagram-guide.md)

## Analysis phase diagram

![KanbanFlow analysis evidence, uncertainty handling, and scoped design handoff](Diagrams/workflow.png)

[PlantUML source](Diagrams/workflow.puml)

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

title KanbanFlow Analysis Phase and Design Handoff
start
:Identify requirement, baseline, and observed behavior; <<#1D4060>>
:Trace source, access, data, and failure boundaries; <<#51402C>>
:Assess hypotheses, options, and compatibility; <<#1D4060>>
if (Evidence sufficient for bounded approach?) then (yes)
 :Record findings, rationale, and verification plan; <<#174A43>>
 :Hand scoped approach to design; <<#1D4060>>
else (no)
 :Record uncertainty, blocker, and next investigation; <<#174A43>>
endif
:Preserve decisions and reassess changed evidence; <<#1D4060>>
stop
@enduml
```

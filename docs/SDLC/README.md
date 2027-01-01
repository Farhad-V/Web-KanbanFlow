# KanbanFlow SDLC

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

This section organizes software lifecycle guidance into the eight requested phases. It describes a working process, not evidence that every phase has been completed or that production deployment has occurred. Phases may iterate as requirements and evidence change.

**[Review the 34 numbered phase deliverables and 18 existing evidence summaries](DELIVERABLES.md)** for the concise engineering outputs and original evidence links.

## Phases

- [Planning](01-Project-Planning/README.md)
- [Requirements](02-Requirements-Engineering/README.md)
- [Analysis](03-System-Analysis/README.md)
- [Design](04-System-Design/README.md)
- [Implementation](05-Implementation/README.md)
- [Testing](06-Testing/README.md)
- [Deployment](07-Deployment-Release/README.md)
- [Maintenance](08-Maintenance-Evolution/README.md)

## How to use the lifecycle

The [visual prototype](../prototype/README.md#scope-sdlc-and-stlc-trace) includes a scoped eight-phase SDLC and STLC trace with a distinct browser verification boundary.

Start from the problem and actual source state, then read the affected phase guides rather than assuming every change needs a full new project plan. A focused defect may return through analysis, implementation, and testing; a runtime change also needs deployment/recovery assessment. Feedback and failed checks can return work to an earlier phase.

Use [project definition](01-Project-Planning/Reference/Project-Definition/README.md) for context and scope, [project management](01-Project-Planning/Reference/Project-Management/README.md) for backlog/decisions, and [sprints](05-Implementation/Reference/Sprints/README.md) for iteration records. These organize work; they do not establish completed execution by their existence.

## Phase responsibilities and outputs

| Phase | Key question | Expected output and handoff |
| --- | --- | --- |
| Planning | What problem, outcome, scope, constraints, and risks guide the work? | Scoped plan and priorities tied to project context. |
| Requirements | What observable behavior is expected for each actor and boundary? | Traceable acceptance criteria, functional/non-functional requirements, and explicit exclusions. |
| Analysis | What domain rules, data flows, threats, and decisions need resolution? | Source-backed rules/models, known risks, and visible open questions. |
| Design | How will client, API, authority, data, and errors satisfy the agreed behavior? | Contracts, diagrams, decisions/tradeoffs, and proposed versus implemented boundaries. |
| Implementation | What scoped source change realizes the accepted outcome? | Reviewable candidate, meaningful regression coverage, and updated guidance. |
| Testing | Which properties are demonstrated for this candidate/environment? | Actual results, failures, gaps, and scope-specific readiness assessment. |
| Deployment | Is the candidate ready for an identified authorized target and recoverable rollout? | Actual operation identity, smoke results, residual impact, and recovery evidence when performed. |
| Maintenance | What reports, incidents, and changes require follow-up? | Prioritized corrections, verified outcomes, and updated backlog/runbooks. |

## Evidence and status vocabulary

| State/event | Required basis |
| --- | --- |
| Proposed | Accepted need or design scope with unresolved decisions visible. |
| Implemented pending verification | Actual source/contracts identified; execution still needs evidence. |
| Verified for candidate/environment | Observed checks tied to exact source, scenario, tools/data, and environment. |
| Published source/release | Actual remote commit or tag/release identity and outcome. |
| Deployed and observed | Actual running target/source/assets plus post-rollout verification. |
| Recovered | Actual selected point, compatible runtime/data/key, restore/rollback checks, and residual loss/issues. |

A document, test file, configured CI job, or package version is not a fresh passing result. Keep historical evidence tied to its original candidate. Code rollback does not recover data, and documentation completion does not certify product security, accessibility, performance, or every lifecycle phase.

## Traceability chain

Connect user need or backlog item to acceptance criteria, domain/policy decision, design contract, changed source, verification observation, defect/correction, and actual delivery identity. Record missing links and unresolved expectations instead of inventing approvals, testers, dates, or measurements.

Use [traceability](01-Project-Planning/Reference/Project-Management/traceability.md), [documentation traceability](01-Project-Planning/Reference/Project-Management/documentation-traceability.md), and [decision register](01-Project-Planning/Reference/Project-Management/decision-register.md). Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Applying the lifecycle to common work

| Work | Relevant phase path and evidence |
| --- | --- |
| Product feature | Scope/criteria, domain decisions, design, scoped implementation, meaningful checks, and separately assessed release/runtime work. |
| Authorization defect | Actor/ancestry/visibility rules, actual invoked authority, direct/indirect regression cases, persisted state and downstream data exposure. |
| UI improvement | Accepted journey, shared consumers, implementation, lint/build plus browser themes/focus/error recovery. |
| Dependency/schema/configuration | Baseline/compatibility, affected implementation, appropriate environments, rollout/recovery consequences. |
| Documentation | Source accuracy, links, embedded/editable diagrams, rendered previews, formatting, and scoped publication. |
| Incident/recovery | Actual target/impact, authorized containment, diagnosis, compatible intervention, observed recovery, and maintenance follow-up. |

Not every documentation change requires application tests or a new version tag. Select verification from the affected behavior using [verification layers](06-Testing/Reference/verification-layers.md) and [test strategy](06-Testing/Reference/test-strategy.md).

## Review gates and feedback

- Unclear requirements or policy return to scope/analysis before implementation encodes an accidental choice.
- Contract or compatibility problems return to design and affected consumers.
- Failed acceptance retains its candidate evidence and returns a scoped correction for recheck.
- Missing runtime/recovery evidence keeps an operation pending for the identified target.
- Recurring incidents, coverage gaps, and unclear guidance become explicit maintenance/backlog work.

Entry and exit assessments are scope-specific, not a universal completion percentage. Backend SQLite tests do not establish MySQL contention, client lint/build do not establish browser acceptance, and CI does not automatically deploy or restore the application.

## Records, responsibilities, and diagram maintenance

Capture actual scope/policy, implementation, review, verification, and operational responsibilities without inventing a staffing roster. Use [testing records](06-Testing/Reference/verification-record-template.md) and [release records](07-Deployment-Release/Release-History/verification-template.md) for candidate/target observations. Keep secrets and private data out of shared source and evidence.

Update affected documents and PlantUML sources together, regenerate previews, validate local links/source identity, and inspect readability. Use [diagram guide](../diagram-guide.md). Preserve historical review/release records and label later amendments explicitly.

## Current limits

The lifecycle documents describe a source-backed process and proposed operational requirements. They establish no production provider, monitoring installation, assigned on-call service, backup schedule, measured recovery target, or completed live operation. Proposed attachments, PDF/export, public-sharing, and password-change designs are distinct from implemented endpoints. Use actual candidate/target evidence before advancing their status.

## Traceability and completion

Connect user needs, decisions, implementation, checks, and release records. Record exact commits and environments for verification. Open policy questions and failed checks remain visible. Use [project management](01-Project-Planning/Reference/Project-Management/README.md) for planning and [release guidance](07-Deployment-Release/Release-History/README.md) for publication and upgrade preparation.

Each phase has a PlantUML source and a rendered PNG preview. Regenerate previews when source changes.

## PlantUML lifecycle

![KanbanFlow SDLC](01-Project-Planning/Diagrams/Lifecycle/lifecycle.png)

[Editable source](01-Project-Planning/Diagrams/Lifecycle/lifecycle.puml)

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

title KanbanFlow Iterative SDLC and Evidence Handoffs
top to bottom direction
rectangle "Planning\nproblem / scope / risks" as P #51402C
rectangle "Requirements\nactors / acceptance / exclusions" as R #1D4060
rectangle "Analysis\nrules / threats / open decisions" as A #1D4060
rectangle "Design\ncontracts / authority / data / UI" as D #174A43
rectangle "Implementation\nscoped candidate / regression coverage" as I #1D4060
rectangle "Testing\nobservations / failures / limits" as T #51402C
rectangle "Deployment\nactual target / rollout / recovery" as DEP #1D4060
rectangle "Maintenance\nreports / incidents / improvements" as M #1D4060
P --> R
R --> A
A --> D
D --> I
I --> T
T --> DEP : assessed candidate + authorized operation
DEP --> M : actual outcome + residual issues
M --> P : feedback and priorities
T --> I : scoped correction
D --> A : unresolved policy or contract
note bottom of T
Evidence belongs to a candidate/environment.
Configured checks and documents are not passing results.
end note
note bottom of DEP
Publication, runtime deployment, and data recovery
require distinct actual identities and observations.
end note
@enduml
```
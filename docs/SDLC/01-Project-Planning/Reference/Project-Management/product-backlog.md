# KanbanFlow Product Backlog

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and current boundary

This backlog records candidate improvements, one known defect, and ongoing documentation work. It is a planning record, not an imported GitHub issue list, sprint commitment, or assertion that all items are ready.

The stable IDs PB-001 through PB-004 are retained. Named owners, estimates, delivery dates, and a final priority order have not been agreed. Do not infer them from table position or repository history.

## Backlog index

| ID | Outcome | Dependency | State |
| --- | --- | --- | --- |
| PB-001 | Close the manager remove/re-add role-change loophole. | DEC-003 membership policy agreement. | Implemented locally; owner-only membership enforcement. |
| PB-002 | Provide verified user guidance for core journeys. | Agreed journeys and behavior; final membership guidance depends on PB-001. | Proposed. |
| PB-003 | Provide environment-specific, verified backup and recovery guidance. | Target environment, recovery decisions, and isolated test setup. | Proposed. |
| PB-004 | Keep documentation claims, links, sources, and previews consistent. | Changes to source, policy, paths, and releases. | Ongoing maintenance practice; no permanent completion claim. |

## PB-001 — Membership enforcement

### Problem and outcome

Before the 2026-10-10 correction, managers could bypass owner-only role changes by removing and re-adding a member with a different role. The desired outcome is consistent backend enforcement across direct and indirect membership operations.

### Acceptance criteria for the selected policy

- Direct role updates follow the agreed rules.
- Addition, removal, and re-addition cannot bypass those rules.
- Backend checks reject unauthorized requests independently of frontend controls.
- Current membership and relevant owner protections are covered.
- Rejected operations leave persisted membership unchanged and produce clear feedback.
- Relevant regression checks and affected UI/documentation updates demonstrate the final behavior.

### Dependencies, exclusions, and state

DEC-003 selected owner-only membership mutations on 2026-10-10. Implementation and API regressions close the bypass locally; the earlier problem description records its original motivation.

Exclude unrelated role redesign or account administration. The item is implemented locally under the owner-only rule. See DEC-003 and the 2026-10-10 QA correction for implementation and regression evidence; deployment requires separate verification.

## PB-002 — User guidance

### Need and outcome

Users need instructions for signing in, navigating the collaboration hierarchy, creating permitted work, and understanding rejected actions. The desired outcome is guidance exercised against the actual demo rather than instructions inferred from screenshots.

### Acceptance criteria

- A representative user can follow the workspace-to-task journey without missing steps.
- Role-dependent actions and private-resource access are described without promising unavailable permissions.
- Task assignment, movement, applicable WIP rejection, and saved state are covered.
- Relevant keyboard, theme, and narrow-layout guidance matches the interface.
- Links resolve and examples avoid real credentials or personal data.
- Observed difficulties and the tested commit/environment are recorded.

### Dependencies and state

Agree representative journeys and scope before implementation. Basic guidance can progress independently, but final membership instructions must follow the policy outcome from PB-001. No dedicated complete user-guide section or observed user-research record is claimed by this entry. State: proposed.

## PB-003 — Backup and recovery guidance

### Need and outcome

Operators need an environment-specific way to protect and recover application data and configuration. Existing release rollback guidance is conceptual and does not demonstrate a successful restore.

### Acceptance criteria

- Identify target environment, database, backup responsibility, and agreed retention/recovery requirements.
- Document protected backup contents and configuration handling without exposing secrets.
- Exercise restoration in an isolated authorized environment.
- Verify recovered data and core journeys, recording exact evidence and limitations.
- Explain code/assets/configuration compatibility and the difference between code rollback and data recovery.
- State failures, unverified steps, and authorization required for production operations.

### Dependencies and state

Requires operational decisions and an isolated restore setup. Exclude unapproved production writes or destructive restore experiments. No numerical recovery objective or verified production procedure is implied. State: proposed.

## PB-004 — Documentation consistency

### Need and outcome

Documentation, inline PlantUML, standalone source files, and image previews can drift after changes. The desired outcome is accurate, navigable guidance tied to source evidence.

### Acceptance criteria for each affected change

- Referenced files and folders exist at their documented paths.
- Inline PlantUML matches standalone source and the preview is regenerated.
- Claims distinguish implementation, proposals, historical results, and fresh evidence.
- Version and release references do not label untagged commits as a published patch.
- Moves update inbound links, local references, and README trees.
- Scoped review records unresolved evidence gaps honestly.

### State

Ongoing maintenance practice. Many documents and previews already exist; this item does not mean they are all missing or continuously verified. Complete individual maintenance slices with evidence and keep the practice active.

## Priority and selection

Review known authorization defects explicitly before lower-risk improvements. This is a risk-review recommendation, not an agreed numbered priority or release deadline.

Select work using user impact, security/data consequences, dependencies, readiness, and actual capacity. A policy-blocked item may require a decision task first. Do not assign estimates or sprint ownership without agreement.

## Refinement and state transitions

Use [backlog refinement](backlog-refinement.md) before selecting an item. States may include Proposed, Needs clarification, Blocked, Ready, In progress, In review, Verified, Done, or Deferred.

Ready means scope and evidence are understood; Done means agreed criteria are demonstrated. An open defect is not resolved by documentation, a merged unrelated commit, or a passing general build.

## Item template and traceability

For a new candidate, record ID, user problem, evidence, affected roles, desired outcome, scope/exclusions, acceptance criteria, dependencies, state, next action, and actual owners/estimates when agreed.

Link decisions, implementation commits or pull requests, check results, and release records through [traceability](traceability.md). A local record is not automatically synchronized with GitHub Issues.

## Verification boundaries

Backend SQLite tests do not establish MySQL contention safety. Lint/build do not establish browser usability or restore correctness. Use the [quality plan](quality-and-risk-plan.md), [definition of ready](../../../05-Implementation/Reference/Sprints/definition-of-ready.md), [definition of done](../../../05-Implementation/Reference/Sprints/definition-of-done.md), and [verification template](../../../07-Deployment-Release/Release-History/verification-template.md).

Record the exact tested commit and environment. Keep skipped criteria, blockers, and residual risks explicit.

## Maintenance

Update item states only when decisions or evidence change. Retain stable IDs, record deferred reasons and superseding work, and review dependencies during planning. Regenerate the PlantUML preview when the dependency graph changes.

## PlantUML diagram

[View KanbanFlow product backlog dependencies](diagrams/product-backlog.png) · [Inline figure in numbered deliverable](../../../02-Requirements-Engineering/06-%28PB%29-Product-Backlog.md)

[Editable source](diagrams/product-backlog.puml)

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

title KanbanFlow Product Backlog Dependencies
left to right direction
rectangle "DEC-003\nOwner-only policy selected" as D #40345C
rectangle "PB-001\nOwner-only enforcement implemented" as P1 #1D4060
rectangle "PB-002\nUser guidance" as P2 #1D4060
rectangle "Target environment and recovery decisions" as O #1D4060
rectangle "PB-003\nBackup and recovery guidance" as P3 #1D4060
rectangle "PB-004\nDocumentation and diagram maintenance" as P4 #1D4060
D --> P1 : prerequisite
P1 ..> P2 : final membership instructions
O --> P3 : prerequisite
P4 ..> P1 : documentation review
P4 ..> P2 : links and previews
P4 ..> P3 : evidence consistency
note bottom of P1
Implemented: owner-only mutations.
QA regression evidence dated 2026-10-10.
end note
note bottom of P3
Proposed work, not a verified restore procedure.
end note
@enduml
```
# KanbanFlow Milestones

## Purpose and historical boundary

This index summarizes the milestone records available in the repository, connects them to source evidence, and separates historical work from future candidates. A milestone groups a coherent outcome; it is not necessarily a sprint or a published release.

Historical documents are stored in [Milestones](Milestones). Their reported completion and validation are historical claims, not fresh test results. This index does not invent dates, owners, capacity, or delivery commitments.

## Historical milestone register

| Milestone | Outcome | Recorded completion | Source reference |
| --- | --- | --- | --- |
| [5 — Collaboration and activity](Milestones/MILESTONE_5.md) | Task comments and workspace activity history. | Completed after PR #29; commit cc326c6. | Historical record lists PRs #26–#29. |
| [6 — Notifications](Milestones/MILESTONE_6.md) | Database notifications for task assignments/reassignments and notification interface. | Completed after PR #31; commit b02b0b5. | Historical record lists PRs #30–#31. |
| [7 — Analytics and task assignment](Milestones/MILESTONE_7.md) | Workspace summaries, deadline/personal task views, and assignee controls. | Completed after PR #35; commit 1e85e85. | Historical record lists PRs #33–#35. |
| [8 — CI and release readiness](Milestones/MILESTONE_8.md) | Automated checks and frontend route-based code splitting. | Completed after PR #37; commit a09155d. | Historical record describes CI and historical build/test results. |

The available folder contains milestones 5–8. This index does not reconstruct missing earlier milestone records.

## Outcome details

### Milestone 5 — Collaboration and activity

The historical scope includes comment authorship, task discussion, authorization, activity logging, and a filtered activity feed. Later releases refined private-board and removed-member access behavior; consult release records when assessing current security claims.

### Milestone 6 — Notifications

The historical scope includes persistent in-app assignment/reassignment notifications, duplicate prevention, authenticated notification endpoints, and unread-state management. It does not promise email or SMS delivery.

### Milestone 7 — Analytics and assignment

The historical scope includes workspace statistics, project/task distributions, deadline views, personal task tracking, and assignee controls. v1.0.2 later corrected analytics refresh after project mutations; milestone completion does not imply the absence of later defects.

### Milestone 8 — CI and release readiness

The historical record reports backend/frontend automation and production-build improvements. Current [CI configuration](../../../../../.github/workflows/ci.yml) runs backend tests and frontend lint/build on main pushes and pull requests into main.

The historical title “Production Readiness” does not establish deployment, uptime, backup restoration, browser support, or a security certification. Those boundaries require separate environment evidence.

## Milestones, sprints, and releases

| Record | Meaning | Evidence |
| --- | --- | --- |
| Milestone | A coherent historical or planned product/project outcome. | Outcome criteria and implementation references. |
| Sprint | An agreed work interval and goal. | Actual dates, selected items, review, and retrospective when recorded. |
| Release | Published source/version delivery. | Exact tag, release notes, and validation records. |

Use [sprint guides](../../../05-Implementation/Reference/Sprints/README.md) for planning and actual sprint records. Do not infer sprint history from milestone commits.

## Published release baseline

The [release index](../../../07-Deployment-Release/Release-History/README.md) records v1.0.0, v1.0.1, v1.0.2, v1.1.0, and v1.1.1. v1.1.0 introduced themes and broader UI improvements.

Milestone numbers and release versions are independent. Later styling or documentation commits do not automatically create a new release or milestone. Use the [changelog](../../../../../CHANGELOG.md) for published change history and inspect Git history for untagged source changes.

## Membership correction and proposed next milestone candidates

| Item | Dependency | Completion evidence | State |
| --- | --- | --- | --- |
| Membership-policy closure | Owner-only mutations selected in DEC-003 on 2026-10-10. | Backend direct/indirect regression checks and aligned UI permissions; see the dated QA correction. | Implemented in v1.1.1 source; deployment assessed separately. |
| User guidance | Agreed journeys and final behavior. | Instructions exercised against the demo by representative users. | Proposed. |
| Operational recovery guidance | Target environment and backup/recovery decisions. | Isolated restore evidence and clear deployment/rollback limits. | Proposed. |

The membership correction is implemented; the remaining candidates are not approved scope or dated delivery commitments. Track them through the [product backlog](product-backlog.md), [roadmap](roadmap.md), and [decision register](decision-register.md). Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Milestone record template

| Field | What to record |
| --- | --- |
| Identifier and title | Stable milestone reference and coherent outcome. |
| Scope and exclusions | Included capabilities and explicit boundaries. |
| Dependencies | Required decisions, earlier work, and environment needs. |
| Completion criteria | Observable outcomes and relevant failure/permission checks. |
| Implementation | Actual commits and pull requests. |
| Verification | Exact tested commit/environment, scenarios, results, and gaps. |
| State and date | Actual status and completion date when evidenced; otherwise not recorded. |
| Residual risks | Open defects and operational limitations. |
| Related delivery | Sprint or release references only when they exist. |

## Completion and verification rules

Mark a milestone complete only when its agreed outcomes are demonstrated. Do not equate merged source, passing build, or a release tag with every acceptance criterion.

Backend tests use SQLite in the configured test environment; MySQL contention and browser usability require relevant separate checks. Use the [quality plan](quality-and-risk-plan.md) and [verification template](../../../07-Deployment-Release/Release-History/verification-template.md) to record evidence.

Historical results remain attached to their historical version. Corrections and newly discovered defects should be identified explicitly rather than silently rewriting completion evidence.

## Maintenance

Keep inbound links and README trees updated when moving records. Preserve historical source documents, record missing evidence honestly, and update candidate status only when an actual decision or result changes it. Synchronize PlantUML source and preview.

## PlantUML diagram

[View KanbanFlow milestones and release evidence](diagrams/milestones.png) · [Inline figure in numbered deliverable](../../03-%28SBP%29-Schedule-and-Budget-Plan.md)

[Editable source](diagrams/milestones.puml)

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

title KanbanFlow Milestones and Release Evidence
left to right direction
rectangle "M5\nCollaboration and activity" as M5 #1D4060
rectangle "M6\nDatabase notifications" as M6 #1D4060
rectangle "M7\nAnalytics and assignment controls" as M7 #1D4060
rectangle "M8\nCI and frontend code splitting" as M8 #1D4060
rectangle "Source releases\nv1.0.0 through v1.1.1" as R #1D4060
rectangle "Implemented\nOwner-only membership enforcement" as P #40345C
rectangle "Proposed\nUser and operational guidance" as G #1D4060
M5 --> M6
M6 --> M7
M7 --> M8
M8 --> R
R --> P : included in v1.1.1
R ..> G : candidate, not scheduled
note bottom of R
Historical sequence, not a dated schedule.
CI readiness is not production deployment.
end note
@enduml
```

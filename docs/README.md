# KanbanFlow Documentation

## Interactive Prototype / Demo

**[Open the live Interactive Prototype / Demo](https://farhad-v.github.io/Web-KanbanFlow/)**

[![Clickable populated KanbanFlow board preview](prototype/screenshots/board-light.jpg)](https://farhad-v.github.io/Web-KanbanFlow/)

Click the preview or link to start the main prototype with a fictional sample account. [Prototype guide](prototype/README.md).

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](SDLC/06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Start here to find KanbanFlow's product definition, delivery guidance, planning records, and release evidence. For installation and the local demo, use the [local setup and troubleshooting](SDLC/07-Deployment-Release/Reference/local-setup.md). For the recorded change history, use the [changelog](../CHANGELOG.md).

The top-level documentation follows the eight-phase portfolio standard. [Documentation migration map](SDLC/01-Project-Planning/Reference/Documentation-Migration.md) locates the retained historical guides and evidence.

## Find the right document

| Your task | Start with |
| --- | --- |
| Understand the problem, goals, and product boundaries | [Project Definition](SDLC/01-Project-Planning/Reference/Project-Definition/README.md) |
| Choose work and resolve priorities or policy questions | [Project Management](SDLC/01-Project-Planning/Reference/Project-Management/README.md) |
| Install the actual application | [Local setup](SDLC/07-Deployment-Release/Reference/local-setup.md) |
| Explore the visual design and fixture-based workflow | **[Live Interactive Prototype / Demo](https://farhad-v.github.io/Web-KanbanFlow/)** · [Prototype guide](prototype/README.md) |
| Follow development, testing, and maintenance guidance | [SDLC](SDLC/README.md) |
| Plan and review an agreed sprint | [Sprints](SDLC/05-Implementation/Reference/Sprints/README.md) |
| Prepare or inspect a version and its verification | [Releases](SDLC/07-Deployment-Release/Release-History/README.md) |
| Create or update a diagram and its preview | [Diagram guide](diagram-guide.md) |

New contributors should read the project setup instructions, product scope, current backlog, and relevant development phase before changing behavior. Reviewers should start with the acceptance criteria and decision record for the change, then inspect its verification evidence.

## Project Definition

These documents explain the product's purpose and boundaries. Assumptions and proposed goals must be checked against implementation and evidence before being treated as established behavior.

- [Overview and goals](SDLC/01-Project-Planning/Reference/Project-Definition/overview-and-goals.md)
- [Problem statement](SDLC/01-Project-Planning/Reference/Project-Definition/project-problem-statement.md)
- [Assumptions and constraints](SDLC/01-Project-Planning/Reference/Project-Definition/assumptions-and-constraints.md)
- [Scope and stakeholders](SDLC/01-Project-Planning/Reference/Project-Definition/scope-and-stakeholders.md)
- [Stakeholders and external systems](SDLC/01-Project-Planning/Reference/Project-Definition/stakeholders-and-external-systems.md)
- [Risks and success criteria](SDLC/01-Project-Planning/Reference/Project-Definition/risks-and-success-criteria.md)
- [Project context diagram](SDLC/01-Project-Planning/Reference/Project-Definition/project-context-diagram.md)
- [Scope boundary diagram](SDLC/01-Project-Planning/Reference/Project-Definition/scope-boundary-diagram.md)

## Project Management

Use these guides to connect needs, decisions, work items, checks, and delivery records. Roadmap stages and backlog entries describe planned work; they do not establish release dates or completed implementation.

- [Product backlog](SDLC/01-Project-Planning/Reference/Project-Management/product-backlog.md)
- [Backlog refinement](SDLC/01-Project-Planning/Reference/Project-Management/backlog-refinement.md)
- [Roadmap](SDLC/01-Project-Planning/Reference/Project-Management/roadmap.md)
- [Decision register](SDLC/01-Project-Planning/Reference/Project-Management/decision-register.md)
- [Quality and risk plan](SDLC/01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md)
- [Sprint workflow](SDLC/01-Project-Planning/Reference/Project-Management/sprint-workflow.md)
- [Traceability](SDLC/01-Project-Planning/Reference/Project-Management/traceability.md)
- [Documentation traceability](SDLC/01-Project-Planning/Reference/Project-Management/documentation-traceability.md)
- [Release pipeline](SDLC/01-Project-Planning/Reference/Project-Management/release-pipeline.md)
- [Versioning strategy](SDLC/01-Project-Planning/Reference/Project-Management/versioning-strategy.md)
- [Milestones index](SDLC/01-Project-Planning/Reference/Project-Management/milestones.md)

Historical milestone records live in their own folder:

| Record | Subject |
| --- | --- |
| [Milestone 5](SDLC/01-Project-Planning/Reference/Project-Management/Milestones/MILESTONE_5.md) | Comments and activity |
| [Milestone 6](SDLC/01-Project-Planning/Reference/Project-Management/Milestones/MILESTONE_6.md) | Assignment notifications |
| [Milestone 7](SDLC/01-Project-Planning/Reference/Project-Management/Milestones/MILESTONE_7.md) | Analytics and assignee controls |
| [Milestone 8](SDLC/01-Project-Planning/Reference/Project-Management/Milestones/MILESTONE_8.md) | CI and frontend code splitting |

Historical test totals and milestone results belong to their recorded revision. Recheck affected behavior for a new candidate rather than carrying old results forward.

## Software Development Lifecycle

The [SDLC index](SDLC/README.md) explains how the phases connect. They provide an iterative process, not a declaration that every phase or production deployment has been completed.

| Phase | Guide |
| --- | --- |
| 01 | [Planning](SDLC/01-Project-Planning/README.md) |
| 02 | [Requirements](SDLC/02-Requirements-Engineering/README.md) |
| 03 | [Analysis](SDLC/03-System-Analysis/README.md) |
| 04 | [Design](SDLC/04-System-Design/README.md) |
| 05 | [Implementation](SDLC/05-Implementation/README.md) |
| 06 | [Testing](SDLC/06-Testing/README.md) |
| 07 | [Deployment](SDLC/07-Deployment-Release/README.md) |
| 08 | [Maintenance](SDLC/08-Maintenance-Evolution/README.md) |

## Sprints

The sprint section contains working guides and templates. Create dated sprint records only when goals, dates, and participants are agreed; repository commits alone do not establish a sprint history or velocity.

- [Sprint planning](SDLC/05-Implementation/Reference/Sprints/sprint-planning.md)
- [Sprint backlog template](SDLC/05-Implementation/Reference/Sprints/sprint-backlog.md)
- [Sprint record template](SDLC/05-Implementation/Reference/Sprints/sprint-record-template.md)
- [Daily progress and blockers](SDLC/05-Implementation/Reference/Sprints/daily-progress.md)
- [Definition of Ready](SDLC/05-Implementation/Reference/Sprints/definition-of-ready.md)
- [Definition of Done](SDLC/05-Implementation/Reference/Sprints/definition-of-done.md)
- [Sprint review](SDLC/05-Implementation/Reference/Sprints/sprint-review.md)
- [Sprint retrospective](SDLC/05-Implementation/Reference/Sprints/sprint-retrospective.md)
- [Sprint metrics and evidence](SDLC/05-Implementation/Reference/Sprints/sprint-metrics.md)

## Releases

Use the [release index](SDLC/07-Deployment-Release/Release-History/README.md) for publication guidance and the distinctions between a commit, tag, GitHub release, and deployment. Documentation updates on `main` may be newer than a published application release.

- [Release checklist](SDLC/07-Deployment-Release/Release-History/release-checklist.md)
- [Release notes template](SDLC/07-Deployment-Release/Release-History/release-notes-template.md)
- [Verification record template](SDLC/07-Deployment-Release/Release-History/verification-template.md)
- [Upgrade and rollback](SDLC/07-Deployment-Release/Release-History/upgrade-and-rollback.md)
- [Unreleased inventory](SDLC/07-Deployment-Release/Release-History/unreleased.md) — read its stated snapshot boundary; it is not an automatically updated feed.

Recorded versions:

| Version | Release record |
| --- | --- |
| 1.0.0 | [Initial release](SDLC/07-Deployment-Release/Release-History/v1.0.0.md) |
| 1.0.1 | [Security and usability fixes](SDLC/07-Deployment-Release/Release-History/v1.0.1.md) |
| 1.0.2 | [Login configuration and analytics corrections](SDLC/07-Deployment-Release/Release-History/v1.0.2.md) |
| 1.1.0 | [UI improvements and light/dark themes](SDLC/07-Deployment-Release/Release-History/v1.1.0.md) |
| 1.1.1 | [Owner-only membership and session recovery](SDLC/07-Deployment-Release/Release-History/v1.1.1.md) |
| 1.2.0 | [Responsive workbench and reduced-motion support](SDLC/07-Deployment-Release/Release-History/v1.2.0.md) |

## Evidence and open issues

[Local review fixes](SDLC/06-Testing/Reference/LOCAL_REVIEW_FIXES.md) records earlier review findings and fixes. Consult the [product backlog](SDLC/01-Project-Planning/Reference/Project-Management/product-backlog.md), [decision register](SDLC/01-Project-Planning/Reference/Project-Management/decision-register.md), and [quality and risk plan](SDLC/01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) for remaining work and unresolved decisions. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

Treat planned checks, completed checks, and unavailable checks separately. Verification records should identify the exact commit, environment, result, and evidence. A guide, diagram, passing historical test count, or published GitHub release does not establish production deployment, restore readiness, or completion of every user journey.

## Maintain the documentation

1. Update the document that owns the subject and link related guidance rather than copying conflicting rules.
2. Keep behavior descriptions aligned with code and record proposed or historical behavior explicitly.
3. Update this index when adding, moving, or removing a document; repair incoming relative links.
4. Follow the [diagram guide](diagram-guide.md): keep PlantUML sources, embedded blocks, and rendered previews consistent.
5. Run the [automated documentation checks](diagram-guide.md#automated-documentation-checks), inspect changed diagrams, and review the diff before committing related files together.
6. For release evidence, record real outcomes and exact revisions; leave unknown values pending.

Application setup belongs in the root README, released changes in the changelog and version records, and working process guidance in the relevant category. Keep passwords, tokens, and personal account details out of all documentation.

## Documentation map

![KanbanFlow documentation categories and their purposes](SDLC/04-System-Design/Diagrams/Documentation-Index/README.png)

[PlantUML source](SDLC/04-System-Design/Diagrams/Documentation-Index/README.puml)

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

title KanbanFlow Documentation Map
rectangle "Documentation index" as Index #1D4060
rectangle "Project Definition\nPurpose and boundaries" as Definition #1D4060
rectangle "Project Management\nPriorities and decisions" as Management #1D4060
rectangle "SDLC\nDevelopment guidance" as Lifecycle #1D4060
rectangle "Sprints\nPlanning and review kit" as Sprints #1D4060
rectangle "Releases\nVersion records and evidence" as Releases #174A43
rectangle "Diagram guide\nSources and previews" as Diagrams #1D4060
Index --> Definition
Index --> Management
Index --> Lifecycle
Index --> Sprints
Index --> Releases
Index --> Diagrams
@enduml
```

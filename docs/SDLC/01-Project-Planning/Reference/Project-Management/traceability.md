# KanbanFlow Feature Traceability

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and distinction

Feature traceability links a user need and acceptance criteria to decisions, backlog items, source changes, verification, and published delivery. It supports impact analysis and helps expose missing evidence.

[Documentation traceability](documentation-traceability.md) maps descriptive claims and document maintenance to their sources. This guide follows the feature outcome itself. Neither a source link nor a test filename proves the outcome has been freshly verified.

## Traceability chain

A complete delivery record identifies:

1. The user need and observable acceptance criteria.
2. Relevant decisions and stable backlog references.
3. Implementation files and exact commit or pull request.
4. Verification scenarios, environment, tested commit, and results.
5. Published tag/release when publication actually occurs.
6. Open gaps and follow-up work.

Not every candidate has every stage yet. A blocked decision or unimplemented proposal should remain incomplete rather than receiving invented links or dates.

## Feature-to-evidence map

| Concern | Definition or planning link | Implementation reference | Relevant check reference |
| --- | --- | --- | --- |
| Sessions | [Constraints](../Project-Definition/assumptions-and-constraints.md) | [Sanctum configuration](../../../../../backend/config/sanctum.php) and frontend authentication flows. | [SPA authentication tests](../../../../../backend/tests/Feature/SpaAuthenticationTest.php) and browser session journeys. |
| Membership | [DEC-003](decision-register.md), [PB-001](product-backlog.md) | Backend membership policies and controller. | [Membership tests](../../../../../backend/tests/Feature/WorkspaceMemberApiTest.php); owner-only enforcement closes the indirect role-change path per the dated [QA correction](../../../06-Testing/Reference/qa-corrections-2026-10-10.md); reverify affected changes. |
| Board visibility | [Scope](../Project-Definition/scope-and-stakeholders.md) | [API routes](../../../../../backend/routes/api.php), board and nested-resource access checks. | [Board tests](../../../../../backend/tests/Feature/BoardApiTest.php), [review regressions](../../../../../backend/tests/Feature/ReviewRegressionTest.php). |
| Task ordering and WIP | [Risk criteria](../Project-Definition/risks-and-success-criteria.md) | Backend task/column validation and transactional operations. | [Task tests](../../../../../backend/tests/Feature/TaskApiTest.php), [column tests](../../../../../backend/tests/Feature/ColumnApiTest.php), isolated MySQL contention. |
| Collaboration | [Product overview](../Project-Definition/overview-and-goals.md) | Comments, activity, and notification behavior. | [Comment tests](../../../../../backend/tests/Feature/TaskCommentApiTest.php), [activity tests](../../../../../backend/tests/Feature/ActivityLogApiTest.php), [notification tests](../../../../../backend/tests/Feature/NotificationApiTest.php). |
| Analytics | Product scope and historical v1.0.2 fix. | Workspace analytics and frontend invalidation behavior. | [Analytics tests](../../../../../backend/tests/Feature/WorkspaceAnalyticsApiTest.php) and refresh journeys. |
| Themes | [DEC-002](decision-register.md) | [Theme provider](../../../../../frontend/src/components/theme/ThemeProvider.tsx). | Browser persistence, tab synchronization, readability, and layout checks. |

This table identifies sources and check categories, not fresh execution results or complete coverage. Read the implementation and actual test assertions when evaluating a specific criterion.

## Stable references and evidence identity

Use existing PB and DEC identifiers rather than silently renumbering them. Criterion IDs such as G-01 or SC-03 refer to their defining documents; they are not GitHub issue numbers.

Record full commit SHA and exact tested environment for verification. Use tag/commit references for historical source. Main links help navigation but change as the repository advances.

Link issues and pull requests only when real records exist. A local backlog entry is not automatically synchronized with GitHub Issues.

## Record template

| Field | Required content |
| --- | --- |
| Need/criterion | Definition link, ID, expected observable result. |
| Planning | Backlog/decision reference and unresolved dependencies. |
| Scope | Affected users, resources, interfaces, and exclusions. |
| Implementation | Actual files, full commit SHA, and PR when available. |
| Verification | Command/scenario, environment, result, and evidence link. |
| Gaps | Failed/skipped criteria and next action. |
| Delivery | Published tag/release, or explicitly untagged/unreleased. |
| Documentation | Affected guide/diagram updates. |
| State | Proposed, blocked, implemented, verified, or published as supported by evidence. |

Do not fill unavailable fields with fabricated owners, approvals, test outcomes, or dates.

## KanbanFlow examples

### Membership policy closure

PB-001 implements the owner-only rule selected in DEC-003 on 2026-10-10. Trace the outcome to WorkspacePolicy, WorkspaceMemberController, WorkspaceMemberApiTest, frontend permissions, and the dated QA correction, including unchanged state for denied manager operations.

The dated QA correction records targeted failing-then-passing membership regression evidence; later candidates require fresh affected checks.

### Theme delivery

DEC-002 links the appearance choice to the theme provider and the [v1.1.0 release record](../../../07-Deployment-Release/Release-History/v1.1.0.md). That record contains historical browser validation. Later styling changes require affected checks against their own commit rather than inheriting the release's past results.

### Authentication and analytics

The [v1.0.2 record](../../../07-Deployment-Release/Release-History/v1.0.2.md) connects configuration and analytics fixes to historical validation. Use current source and new evidence to assess subsequent changes; retain the original record as historical delivery.

## Change-impact analysis

When behavior or policy changes:

1. Locate affected criteria, decisions, backlog items, source, and checks.
2. Identify dependent user journeys and documents.
3. Select regression and runtime checks for the actual failure boundaries.
4. Record implementation and fresh results.
5. Update delivery state only when the evidence supports it.
6. Carry unresolved criteria into visible follow-up work.

Use [backlog refinement](backlog-refinement.md) and the [quality plan](quality-and-risk-plan.md) to avoid treating a partial implementation as a complete outcome.

## Verification boundaries

Backend tests use [SQLite configuration](../../../../../backend/phpunit.xml). Relevant MySQL contention requires separate isolated checks. [CI](../../../../../.github/workflows/ci.yml) covers backend tests and frontend lint/build, not all browser, deployment, or recovery behavior.

Passing a build does not demonstrate authorization or usability. Test counts do not prove criterion coverage. Record the exact scenario and result with the [verification template](../../../07-Deployment-Release/Release-History/verification-template.md).

## Release and historical evidence

A merged main commit may remain untagged. A published release must identify its exact tag and notes; it does not establish production deployment.

Use [release records](../../../07-Deployment-Release/Release-History/README.md) and the [release pipeline](release-pipeline.md). Keep historical evidence tied to its version, and make corrections explicit.

## Review checklist and maintenance

- Does each delivered claim have a concrete acceptance criterion?
- Are policy dependencies resolved or visibly open?
- Does the implementation reference identify the actual change?
- Was the relevant behavior checked on the recorded commit/environment?
- Are failed and skipped checks visible?
- Is published delivery distinct from source merge and deployment?
- Are document links and diagram sources/previews consistent?

Review affected traces when source, tests, decisions, scope, or release state changes. No automatically complete traceability database is claimed by this document.

## PlantUML diagram

[View KanbanFlow feature traceability](diagrams/traceability.png) · [Inline figure in numbered deliverable](../../../02-Requirements-Engineering/05-%28RTM%29-Requirements-Traceability-Matrix.md)

[Editable source](diagrams/traceability.puml)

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

title KanbanFlow Feature Traceability
left to right direction
rectangle "User need and acceptance criteria" as N #1D4060
rectangle "Decision / backlog ID" as D #1D4060
rectangle "Implementation commit or PR" as I #174A43
rectangle "Verification record\nExact commit and environment" as V #174A43
rectangle "Release tag and notes\nWhen published" as R #1D4060
rectangle "Open gaps and follow-up" as G #1D4060
N --> D
D --> I
I --> V
V --> R : demonstrated outcome
V --> G : unmet or unverified criteria
G --> D : refinement
note bottom of V
Linked tests are not proof they passed.
Historical results are not fresh evidence.
end note
@enduml
```
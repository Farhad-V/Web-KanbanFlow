# KanbanFlow Non-functional Requirements

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

Quality requirements describe observable constraints on behavior. This guide identifies relevant categories without inventing numerical service targets, a complete browser matrix, or production certification.

## Quality categories

| Category | Requirement formulation | Evidence |
| --- | --- | --- |
| Accessibility | State required keyboard, focus, label, and error-feedback outcomes | Affected browser observations and appropriate checks |
| Responsive readability | Define relevant viewport and light/dark states | Visual/runtime inspection at recorded conditions |
| Integrity | Preserve ordering, WIP rules, and accepted persisted changes | Regression tests and relevant isolated database checks |
| Recoverability | Define expected rejection/rollback and configuration recovery | Failure-path observations and actual recovery exercises where required |
| Maintainability | Keep scope, ownership, and documentation understandable | Scoped review, source consistency, and link checks |
| Performance | Specify workload, environment, metric, and threshold only when agreed | Reproducible measurements with sample limits |
| Availability | Define actual operational expectation only when agreed | Appropriate deployed-environment evidence |

## Quality requirement catalog

The NFR identifiers are local documentation references, not issue numbers, agreed service levels, or completed checks. Select and agree applicable criteria for each bounded change.

| ID | Quality concern | Observable criterion to specify | Evidence boundary |
| --- | --- | --- | --- |
| NFR-01 | Keyboard accessibility | Affected controls can be reached and operated with visible focus and appropriate recovery | Recorded journeys; no full accessibility certification inferred |
| NFR-02 | Accessible feedback | Relevant fields, labels, validation, and failures provide understandable feedback | Inspect affected states and semantics |
| NFR-03 | Responsive readability | Content and controls remain usable at agreed viewports and theme states | Record browser, viewport, and state |
| NFR-04 | Data integrity | Accepted operations preserve applicable ordering, WIP limits, and resource consistency | Sequential regressions plus relevant contention checks |
| NFR-05 | Failure recovery | Rejected operations do not present false success or leave misleading cached state | Observe rejection and persisted state after reload |
| NFR-06 | Access protection | Roles, membership, and visibility restrict relevant data/actions | Direct, nested, and aggregate scenarios |
| NFR-07 | Performance | Agreed journey/workload meets a defined metric under recorded conditions | Reproducible measurements; target pending until agreed |
| NFR-08 | Availability | An actual operational service meets its agreed availability expectation | Deployment monitoring and defined measurement window |
| NFR-09 | Backup and restoration | Required recovery is demonstrated under an agreed recovery scenario | Actual restore evidence; source rollback is insufficient |
| NFR-10 | Compatibility | The agreed runtime/browser/configuration combination supports affected behavior | Tested combinations and explicit exclusions |
| NFR-11 | Maintainability | Changes remain scoped, understandable, and linked to relevant evidence | Actual review and meaningful regression checks |
| NFR-12 | Documentation quality | Owning guidance, relative links, diagram source, and previews remain consistent | Content/link/render/visual checks |

Do not treat this catalog as a universal checklist for every edit. A documentation-only change normally requires documentation checks, while changed authorization, interaction, or locking behavior needs evidence at those boundaries.

## Define a measurable criterion

Specify the journey or operation, conditions, observable result, and assessment method. If a numerical threshold is needed, agree its metric, unit, workload, environment, and measurement window before assessing compliance.

Example formulation only: for a chosen browser and viewport, a dialog can be opened, navigated by keyboard, dismissed, and return focus to its trigger. This example is not a new scheduled requirement or fresh browser result.

For performance, distinguish initial load, interaction latency, API response time, and build artifact size. A smaller individual chunk does not establish lower total transfer or faster end-to-end loading. Report sample counts and variability when measuring; do not invent percentiles from insufficient observations.

## Targets and evidence status

| State | Meaning | Next action |
| --- | --- | --- |
| Proposed | Quality outcome is being defined | Clarify conditions and criteria |
| Agreed | Applicable criterion and assessment basis are recorded | Plan/execute candidate checks |
| Blocked | Required decision or environment is unavailable | Record dependency and responsible next action |
| Superseded | A recorded decision replaces the criterion | Preserve history and link the replacement |

These are requirement states, not test results. Checks use Pass, Fail, Blocked, Not run, and justified Not applicable in the [verification template](../../07-Deployment-Release/Release-History/verification-template.md).

No numerical latency, uptime, capacity, recovery time, recovery point, or full browser-support target is established here. Unknown targets remain pending. Do not declare a proposed target achieved from unrelated historical release evidence.

## Operational and compatibility considerations

Record actual runtime, browser, database, configuration assumptions, and workload. Manifest ranges or CI versions do not prove every compatible combination. Local development hosts and origins must be appropriate to the actual environment; do not copy development values into production requirements without assessment.

Availability and restore criteria require evidence from the relevant operational environment or authorized isolated exercise. Published source, a tag, or passing CI does not demonstrate uptime, backup completeness, or restore success. Follow [upgrade and rollback guidance](../../07-Deployment-Release/Release-History/upgrade-and-rollback.md) for recovery planning and compatibility boundaries.

Browser-local theme storage is separate from shared work data; it does not imply account-wide preference synchronization. Do not introduce offline or universal real-time consistency guarantees without explicit requirements and evidence.

## Risk-based selection

Assess affected user journeys and failure consequences using the quality and risk plan. Include permission revocation, stale state, rollback, and contention when relevant. DEC-003/PB-001 records owner-only membership enforcement; recheck direct/indirect access criteria for affected candidates.

Use the [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md) for actual policy or target agreement and [product backlog](../../01-Project-Planning/Reference/Project-Management/product-backlog.md) for follow-up work. Keep unrelated residual risks visible without treating every one as a blocker for every documentation item.

## Evidence matrix

| NFR/criterion | Candidate revision | Conditions and method | Result/value | Evidence | Limitation |
| --- | --- | --- | --- | --- | --- |
| Actual criterion | Exact revision or pending | Actual environment and check | Observed value/state or unknown | Actual reference or pending | Sample or environment gap |

Record evidence at the final assessed candidate. If later source or environment changes affect the criterion, reassess the earlier result. Historical test counts do not establish coverage percentages, capacity, or fresh verification.

## Review and change control

Review whether each applicable criterion is meaningful, measurable or observable, feasible, and linked to the affected requirement. Record material target or scope changes with their rationale and actual agreement; do not lower criteria silently after failure.

Required unmet or unexecuted criteria prevent claiming the affected outcome complete under the [Definition of Done](../../05-Implementation/Reference/Sprints/definition-of-done.md). Agreement, item completion, publication, and deployment remain separate decisions.

Maintain links to [traceability](../../01-Project-Planning/Reference/Project-Management/traceability.md) and preserve superseded criteria. Exclude credentials and unnecessary personal data from evidence. Keep source and preview aligned when the diagram changes.

## Measurable record

```text
Quality requirement and affected journey:
Conditions and environment:
Metric or observable result:
Threshold and actual agreement, if applicable:
Measurement/check method:
Dependencies and limitations:
Evidence reference or pending:
```

Leave targets unknown until agreed. Code splitting or a smaller individual bundle does not by itself establish faster end-to-end loading. Test counts do not establish coverage percentages or capacity.

## Verification boundaries

Build success does not prove usability. SQLite tests do not prove MySQL contention behavior. A source release does not establish deployed uptime or successful restore. Record applicable checks and missing evidence explicitly.

Use the [quality and risk plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md), [security requirements](security-and-privacy-requirements.md), and [acceptance guide](validation-and-acceptance-criteria.md). Reassess quality constraints when scope or environment changes.

## Related guidance

See the [requirements index](../README.md), [planning phase](../../01-Project-Planning/README.md), [analysis phase](../../03-System-Analysis/README.md), and [diagram guide](../../../diagram-guide.md). Keep proposed rules, actual decisions, and performed evidence distinct.

## PlantUML diagram

![KanbanFlow Non-functional Requirements workflow](../Diagrams/non-functional-requirements.png)

[PlantUML source](../Diagrams/non-functional-requirements.puml)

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

title KanbanFlow Quality Criteria and Evidence
start
:Identify affected quality boundary and risk; <<#51402C>>
:Define criterion, conditions, and evidence method; <<#1D4060>>
if (Target and environment agreed?) then (yes)
 :Perform relevant candidate checks; <<#1D4060>>
 :Record actual results and limitations; <<#174A43>>
else (no)
 :Record pending target or environment dependency; <<#51402C>>
 :Keep affected compliance unverified; <<#1D4060>>
endif
:Review criteria and residual gaps; <<#1D4060>>
:Reassess after material changes; <<#1D4060>>
stop
@enduml
```

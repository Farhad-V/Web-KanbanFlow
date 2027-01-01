# KanbanFlow Dependency and Change Management

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Baseline and scope

Use committed manifests and lockfiles as the dependency baseline. [Dependency guidance](../../05-Implementation/Reference/dependency-baseline.md) records declared tooling; it does not certify latest releases or vulnerability status. Dependency, configuration, schema, and behavior changes need an explicit reason and affected-scope assessment.

## Change record

| Field | Record |
| --- | --- |
| Motivation | Observed defect, compatibility requirement, feature need, or dated advisory. |
| Candidate | Baseline and intended source/lockfile identities. |
| Impact | Direct/transitive packages, runtime/extensions, API contracts, UI consumers, data/schema. |
| Verification | Installation, relevant suites/static/build checks, browser or database-specific cases. |
| Recovery | Compatible prior source/assets/dependencies and actual data/configuration recovery needs. |
| Delivery | Actual commit/release/deployment evidence and unresolved issues. |

## Dependency updates

Distinguish reproducible install (`composer install`, `npm ci`) from deliberate version resolution changes. Review both manifests and lockfiles, runtime requirements, lifecycle scripts/plugins, and migration or API effects. Keep upgrades scoped rather than bundling unrelated packages solely to reach newer version numbers.

For an advisory assessment record date, exact affected versions, exploitability/context, remedy, and verified corrected candidate. A build pass is not a security audit. Do not claim all dependencies are current or safe without actual evidence.

## Application and schema changes

Assess compatibility with existing records, consumers, deployment configuration, and the known-good recovery combination. Avoid automatic migration reversal or application-key regeneration as maintenance shortcuts. Review permission changes against both direct and indirect paths, including DEC-003.

## Verification and delivery

Run proportional checks and retain failures and environmental limits. CI configuration is not a passing run; inspect candidate-specific results before reporting them. Use [verification records](../../06-Testing/Reference/verification-record-template.md), [release pipeline](../../01-Project-Planning/Reference/Project-Management/release-pipeline.md), and [versioning strategy](../../01-Project-Planning/Reference/Project-Management/versioning-strategy.md).

Source rollback does not restore lost data, and historical release checks do not validate a new upgrade. Use [upgrade and rollback](../../07-Deployment-Release/Release-History/upgrade-and-rollback.md) for an actual assessed runtime operation.

## Intake and classification

Identify the actual baseline, requested outcome, affected candidate/target, and reason for change. Distinguish a package update, runtime compatibility fix, security advisory response, application behavior change, schema migration, configuration change, and documentation correction. Several may be linked, but their effects and evidence remain explicit.

| Change type | Assessment focus |
| --- | --- |
| Package/runtime | Direct/transitive resolution, actual platform/engines, lifecycle scripts/plugins, API changes. |
| Application contract | Actor/trigger, invoked authority, ancestry, validation, consumers, and failure behavior. |
| Schema/data | Existing records, constraints, rollout sequence, old/new code compatibility, and recovery. |
| Configuration/service | Effective settings, host/session dependencies, secret handling, actual service controls. |
| Documentation | Source accuracy, links/diagrams, historical evidence, and no fabricated execution results. |

Link [product backlog](../../01-Project-Planning/Reference/Project-Management/product-backlog.md) and [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md). Resolve material policy questions rather than letting an incidental dependency/refactor change decide them.

## Upgrade assessment and reproducibility

Read the intended manifests/lockfiles and actual installed/runtime context. A declared range, resolved version, and installed package state are distinct. Use [dependency baseline](../../05-Implementation/Reference/dependency-baseline.md) for source records; re-read candidate requirements when versions change.

Review the full direct/transitive diff, package sources/integrity metadata, scripts/plugins, runtime/extensions, and changed APIs. Do not delete lockfiles, manually alter integrity records, or bypass platform requirements to hide mismatch. Keep cache, dependency directories, environment values, and generated local artifacts outside the intended commit scope.

Separate deliberate version resolution from reproducible installation. Backend framework tooling and the application frontend have different package contexts. Setup scripts that generate keys or run migrations are assessed operations, not harmless existing-installation verification.

## Advisory and urgent change handling

For an advisory record dated source/tool evidence, exact affected versions, actual exposure/context, proposed remedy or mitigation, and residual risk. An unavailable advisory source leaves the assessment unverified. Do not claim a dependency is safe or latest from a build pass or version number alone.

For an urgent fix keep scope, cause, acceptance cases, evidence, and recovery explicit. Urgency does not make destructive resets, broad authority changes, undocumented runtime edits, or skipped required evidence into verified success. Record any remaining gaps and actual operational authorization rather than inventing an emergency approval process.

## Compatibility and recovery matrix

| Boundary | Before-change question |
| --- | --- |
| Runtime/dependencies | Can the actual target install and execute the intended locked combination? |
| API/client | Do request/response changes preserve or deliberately update affected consumers and failure recovery? |
| Authority/privacy | Do direct/indirect paths and downstream visibility remain correct? Preserve DEC-003 owner-only enforcement and direct/indirect regression evidence. |
| Data/schema | Can existing records and any overlapping runtime safely use the assessed schema? |
| Configuration/assets | Do effective URLs, sessions, key, services, and frontend build match the candidate? |
| Recovery | Is the prior source/assets/runtime compatible with resulting schema/data, or does recovery need an assessed restore? |

Source rollback does not restore data or automatically reverse migrations. Restore may discard newer writes; older code can reintroduce security defects. Use [backup runbook](../../07-Deployment-Release/Reference/backup-and-recovery-runbook.md) for actual recovery evidence.

## Verification gates

1. Define affected criteria and inspect source/contract/assertion coverage.
2. Verify intended installation and actual platform/engine requirements in an appropriate environment.
3. Run relevant backend suites or frontend lint/build and retain original failures.
4. Observe affected browser, authority, persistence, or isolated MySQL contention cases as warranted.
5. Review final diff, lockfile churn, secrets, documentation, and diagram consistency.
6. Record scope-specific readiness and residual issues for the exact candidate.

SQLite checks do not establish MySQL scheduling, lint/build do not establish browser acceptance, and configured CI is not a fresh run. Use [test strategy](../../06-Testing/Reference/test-strategy.md) and [verification layers](../../06-Testing/Reference/verification-layers.md). Substantive corrections or conflict resolutions require affected rechecks on the new candidate.

## Delivery and operational boundaries

Publish the intended commit through [change delivery](../../05-Implementation/Reference/change-delivery.md) and confirm fetched remote identity separately from working-tree cleanliness. Select a release version/tag only when a release is requested and its scope is assessed. Documentation commits do not automatically need patch tags.

Runtime changes follow [release/upgrade runbook](../../07-Deployment-Release/Reference/release-and-upgrade-runbook.md) with actual target, authorization, compatibility, recovery, and smoke evidence. Do not report deployment success from source publication or claim recovery from a completed command alone.

## Copyable maintenance change record

````markdown
# Maintenance change — <actual scope>

- Reason/type and requirement/advisory references: <dated evidence>
- Baseline/candidate and affected packages/source/configuration: <actual identities>
- Runtime, contracts, data/schema, and side-effect assessment: <scope>
- Verification commands/scenarios and results: <candidate/environment/evidence>
- Failures, corrected candidate, and remaining gaps: <actual>
- Recovery combination and protected data/key needs: <assessed evidence>
- Published commit/release/runtime outcome: <separate actual results or not performed>
- Residual risks, closure decision, and follow-up: <actual or pending>
````

Protect sensitive evidence and record owners/approvals only when actually known. Update the [implementation status](../../05-Implementation/Reference/implementation-status.md), backlog, and source-linked guidance when accepted behavior changes. Preserve historical release results for their original candidates.

## Limits of this guidance

This document performs no package upgrade, advisory lookup, configuration change, migration, deployment, or recovery operation. It establishes neither a recurring update schedule nor a monitoring/approval service. Actual assessments and execution remain candidate/target-specific.

## PlantUML diagram

[View KanbanFlow dependency and change management](../diagrams/dependency-and-change-management.png) · [Inline figure in numbered deliverable](../04-%28AI%29-Adaptive-and-Improvements.md)

[Editable PlantUML source](../diagrams/dependency-and-change-management.puml)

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

title KanbanFlow Dependency and Maintenance Change Gates
start
:Identify baseline, change type, reason, and affected scope; <<#1D4060>>
:Assess resolution, runtime, contracts, data, and recovery; <<#174A43>>
if (Material compatibility or policy unresolved?) then (yes)
 :Record dependency and resolve before affected change; <<#174A43>>
else (no)
 :Implement scoped change and review manifest/source diff; <<#1D4060>>
 :Verify installation and affected behavior in appropriate layers; <<#174A43>>
 if (Required criteria demonstrated?) then (yes)
  :Record readiness and publish authorized source changes; <<#174A43>>
  :Assess separate release/runtime operation when requested; <<#1D4060>>
 else (no)
  :Retain failures or gaps and recheck corrected candidate; <<#51402C>>
 endif
endif
:Record actual outcomes, residual risks, and follow-up; <<#51402C>>
:Update status and guidance without rewriting historical results; <<#1D4060>>
stop
@enduml
```

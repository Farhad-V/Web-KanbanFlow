# KanbanFlow Quality and Risk Plan

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and status

This plan defines how to choose verification proportional to the affected behavior and risk. It connects engineering checks, user journeys, authorization, data integrity, documentation, and operational readiness.

It is a working strategy, not a claim that every scenario has been executed for the current commit. Historical release results remain historical. No numerical coverage, uptime, performance, or defect-rate target is established here.

## Quality objectives

- Accepted changes persist and remain consistent after refresh.
- Access follows the agreed membership and visibility policy.
- Ordering and applicable WIP limits remain valid under relevant competing operations.
- Failures produce clear feedback and recover optimistic state.
- Affected journeys remain usable with keyboard and narrow layouts.
- Documents and diagrams match implementation and evidence.
- Deployment and recovery claims are supported by environment-specific checks.

The manager remove/re-add loophole was corrected through owner-only membership mutations; preserve direct/indirect regression coverage.

## Current automated baseline

| Check | Configured command or evidence | Scope and limitation |
| --- | --- | --- |
| Backend tests | php artisan test from backend | [PHPUnit](../../../../../backend/phpunit.xml) uses in-memory SQLite; does not prove MySQL contention. |
| Frontend lint | npm run lint from frontend | Static rules, not runtime user journeys. |
| Type/build | npm run build from frontend | Runs TypeScript and Vite build; not accessibility or production behavior proof. |
| CI | [Workflow](../../../../../.github/workflows/ci.yml) | Backend tests and frontend lint/build on main pushes and pull requests into main. |

CI uses PHP 8.4 and Node.js 24 in the checked-in workflow. It does not automatically run browser journeys, publish releases, deploy, or restore backups.

## Risk register and check selection

| Risk | Required response when affected |
| --- | --- |
| Manager indirect role-change bypass | Preserve the owner-only DEC-003 rule and regression-test direct and remove/re-add rejection paths. |
| Private or nested resource exposure | Test membership, visibility, current access, and direct API requests. |
| Session/origin mismatch | Exercise registration, login/logout, expired sessions, and existing-session redirects with actual configured hosts. |
| Concurrent WIP/ordering conflicts | Run relevant backend checks and isolated MySQL contention/stale-state scenarios. |
| Failed optimistic mutation | Observe error feedback, rollback, cache refresh, and server state after reload. |
| Keyboard/layout/theme regression | Exercise focus, dialogs, movement handles, narrow layouts, contrast/readability, and saved preference. |
| Upgrade or recovery failure | Assess compatibility and verify authorized environment-specific smoke/restore procedures. |
| Documentation drift | Check claims, paths, inline/standalone PlantUML, and rendered previews. |

Use [risks and success criteria](../Project-Definition/risks-and-success-criteria.md) for stable risk/criterion references.

## Critical journey matrix

| Journey | Normal path | Relevant failure or boundary |
| --- | --- | --- |
| Authentication | Register, sign in, sign out, restore an existing session. | Invalid inputs, rate limit, expired session, unavailable service. |
| Workspace/project/board | Open or create permitted resources. | Invalid identifiers, missing resources, denied membership, private visibility. |
| Task workflow | Create, edit, assign, complete, and move tasks. | Invalid destination, full WIP column, stale state, rejected mutation. |
| Collaboration | Read/add/edit permitted comments and inspect activity/notifications. | Removed membership, unauthorized author/resource, visibility-sensitive data. |
| Interface | Search, navigate, select themes, use dialogs and move handles. | Empty results, focus escape/restoration, narrow layouts, refresh persistence. |

Select affected rows rather than rerunning every unrelated journey after a low-impact change. Broaden checks when failures or unresolved risks justify it.

## Verification sequence

1. Inspect requirements, affected source, configuration, and existing checks.
2. For defects, reproduce the failure and identify the cause.
3. Select observable criteria and proportionate regression checks.
4. Verify the focused change, then relevant static/build and integration checks.
5. Exercise affected runtime boundaries, including direct denied requests.
6. Inspect persisted state and UI agreement after failures and refresh.
7. Record exact commit/environment evidence and unresolved gaps.
8. Review documentation, residual risk, and release implications.

Do not substitute implementation-mirroring tests for user outcomes. Avoid adding a new testing framework solely for a small documentation or styling edit.

## Test environment and data

Use authorized local or isolated test environments. Keep production records, real credentials, and personal details out of test artifacts. Confirm database isolation before migrations, contention experiments, or restore exercises.

Separate SQLite automated evidence from MySQL concurrency evidence. Identify runtime versions, browser, database engine, configuration assumptions, and test-data lifecycle. Never assume a successful code rollback restores data.

## Failure handling

| Classification | Response |
| --- | --- |
| Product defect | Record reproduction, impact, and scoped correction; rerun relevant checks. |
| Test defect | Explain the incorrect expectation/setup and verify the correction. |
| Environment limitation | State the missing service/configuration and what remains unverified. |
| Flaky result | Investigate and record variability; do not hide it with retries. |
| Unrelated pre-existing failure | Identify evidence and scope; do not silently treat it as a pass. |

A skipped required check remains a verification gap. An elapsed wait or passing unrelated check does not resolve it.

## Evidence record

Record the exact commit, check command/scenario, environment, result, logs or links, and known limitations. Use the [release verification template](../../../07-Deployment-Release/Release-History/verification-template.md).

Counts are useful context, not proof that every requirement is covered. Historical results from the [release records](../../../07-Deployment-Release/Release-History/README.md) must not be reused as fresh verification for later code.

## Completion and release review

Use the [definition of done](../../../05-Implementation/Reference/Sprints/definition-of-done.md) for scoped work. Before publication, follow the [release checklist](../../../07-Deployment-Release/Release-History/release-checklist.md) and review applicable upgrade/recovery implications.

Required criteria must be demonstrated or explicitly recorded as unmet with a review decision. Open security and integrity defects must remain visible in notes; no documentation update alone closes the membership loophole. Publication and deployment are separate authorized actions.

## Responsibilities and maintenance

Maintainers select and execute scoped checks, reviewers assess evidence, operators validate environment/recovery boundaries, and participating users provide observed usability feedback. These are responsibilities, not named assignments.

Update this plan when CI, runtime, data flows, permission rules, or user journeys change. Link work through [traceability](traceability.md), keep [documentation traceability](documentation-traceability.md) current, and synchronize diagram sources/previews.

## PlantUML diagram

[View KanbanFlow risk-based quality review](diagrams/quality-and-risk-plan.png) · [Inline figure in numbered deliverable](../../04-%28RQCP%29-Risk-Quality-and-Communication-Plan.md)

[Editable source](diagrams/quality-and-risk-plan.puml)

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

title KanbanFlow Risk-Based Quality Review
start
:Identify change scope and failure boundaries; <<#51402C>>
:Select focused regression and static checks; <<#1D4060>>
:Run relevant browser, database, or operational checks; <<#174A43>>
:Record exact commit, environment, and results; <<#174A43>>
if (Required outcome demonstrated?) then (yes)
 :Review residual risks and documentation; <<#51402C>>
 :Assess release readiness; <<#1D4060>>
else (no)
 :Classify failure or verification gap; <<#51402C>>
 :Repair within scope or record blocker; <<#174A43>>
 :Repeat affected verification; <<#1D4060>>
endif
stop
@enduml
```
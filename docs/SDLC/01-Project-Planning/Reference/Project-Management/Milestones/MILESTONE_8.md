# Milestone 8 — Production Readiness and Continuous Integration

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Historical status and source identity

**Recorded status: Completed.** The original record states completion after PR #37 merged. Local Git history confirms a09155d as that merge commit.

- [PR #37 — CI and frontend code splitting](https://github.com/Farhad-V/Web-KanbanFlow/pull/37)
- [Completion commit](https://github.com/Farhad-V/Web-KanbanFlow/commit/a09155d)
- [Milestone index](../milestones.md)

“Production readiness” here refers to the recorded repository verification and build improvements. It does not establish a production deployment, uptime target, security certification, supported-browser matrix, or verified recovery procedure.

## Purpose and delivered scope

Milestone 8 improved automated verification, dependency-installation efficiency, and frontend loading structure. It made source changes easier to check before delivery and reduced the recorded largest JavaScript chunk through route-based splitting.

| Area | Historical outcome |
| --- | --- |
| Backend automation | Laravel test job in GitHub Actions. |
| Frontend automation | ESLint, TypeScript, and Vite build job. |
| Triggers | Main pushes and pull requests targeting main. |
| Dependency caching | Composer and npm download caches based on lockfiles. |
| Route loading | React lazy-loaded pages with Suspense fallback. |
| Build output | Separate chunks and removal of the recorded large-chunk warning. |

## Historical objectives

- Automate backend and frontend verification.
- Check pull requests and main-branch changes.
- Cache dependency downloads.
- Add route-based code splitting.
- Reduce the recorded main/largest JavaScript chunk.
- Verify local checks and GitHub Actions results.

These objectives and outcomes come from the original milestone document. No new runtime measurements or fresh application test results are claimed by this documentation update.

## CI workflow

The workflow is at [ci.yml](../../../../../../.github/workflows/ci.yml). It contains two independent jobs.

### Backend Tests

The historical record describes Ubuntu, PHP 8.4, Composer 2, SQLite extensions, dependency cache restoration, locked dependency installation, environment/key setup, and php artisan test.

The test configuration uses [in-memory SQLite](../../../../../../backend/phpunit.xml). Passing it does not establish MySQL lock contention, production database behavior, or browser correctness.

### Frontend Build and Lint

The historical record describes Ubuntu, Node.js 24, npm cache restoration, npm ci, ESLint, and the TypeScript/Vite production build.

A successful build establishes compilation/package output for that environment, not accessibility, browser journeys, deployment, or recovery correctness.

### Automation boundary

Current CI still runs on main pushes and pull requests targeting main. It does not automatically publish release tags, create GitHub releases, deploy services, or restore backups.

Inspect current workflow source for current details; the historical description is not a guarantee that tooling never changes.

## Dependency caching

Composer and npm caches reduce repeated download work. The recorded cache keys use backend/composer.lock and frontend/package-lock.json.

Lockfile-based installation supports reproducibility, while caches are installation aids rather than verification evidence. A cache hit does not prove dependencies or application behavior are correct.

## Route-based frontend loading

The historical record identifies Home, Login, Register, Dashboard, Workspace, Project, and Board pages as dynamically loaded routes. React Suspense provides loading feedback while modules load.

See [App.tsx](../../../../../../frontend/src/App.tsx) for current routing. Later interface changes may alter chunk sizes and loading behavior; inspect the actual build when assessing a new commit.

## Recorded bundle comparison

| Historical measurement | Size | Gzip |
| --- | --- | --- |
| Main JavaScript bundle before splitting | 556.69 kB | 159.69 kB |
| Largest JavaScript bundle after splitting | 314.40 kB | 101.94 kB |

The original record reports separate page/feature chunks and no longer seeing the prior warning for JavaScript chunks larger than 500 kB.

These measurements describe historical artifacts with different chunk structure. They do not measure total application transfer, user-perceived load time, or present-day build sizes. No performance percentage or service guarantee is inferred.

## Historical validation

| Check | Original recorded result |
| --- | --- |
| Backend suite | 153 tests and 429 assertions passed. |
| Frontend lint | Passed. |
| TypeScript/Vite build | Passed; 242 modules transformed. |
| Git diff check | Passed. |
| GitHub Actions Backend Tests | Passed. |
| GitHub Actions Frontend Build and Lint | Passed. |

These are preserved historical claims. The original document does not provide a specific CI run URL or dated environment artifact here; none is invented. Later releases have different test counts and source behavior.

## Criteria for fresh assessment

When changing CI or loading behavior, verify:

- Workflow triggers, runtime setup, locked dependency installation, and job results.
- Relevant local checks against the exact changed commit.
- Route loading and failure/loading feedback in the browser when affected.
- Actual build chunks and warnings, without comparing unlike totals blindly.
- No unintended deployment/publication permissions or secret exposure.
- Explicit limits for browser, MySQL contention, deployment, and recovery evidence.

Use the [quality plan](../quality-and-risk-plan.md) and [verification template](../../../../07-Deployment-Release/Release-History/verification-template.md).

## Release and operational boundaries

Milestone completion and CI success do not automatically publish a version. Follow the [release pipeline](../release-pipeline.md) for separately authorized tags and notes.

Before production claims, establish the target environment, configuration, service checks, data compatibility, backup/restore evidence, and agreed operational targets. Consult [upgrade and rollback guidance](../../../../07-Deployment-Release/Release-History/upgrade-and-rollback.md). Code rollback does not restore data.

## Known issue and later history

The manager remove/re-add role-change loophole remains unresolved; CI existence does not prove the missing policy is enforced. See the [decision register](../decision-register.md).

[Release records](../../../../07-Deployment-Release/Release-History/README.md) describe later security, session, analytics, and interface changes. Preserve those changes at their actual version rather than backdating them into this milestone.

## Maintenance

Preserve historical source identity and measurements, qualify unsupported claims, and add later evidence with its exact commit/environment. Synchronize PlantUML source and preview when this record changes.

## PlantUML diagram

![KanbanFlow Milestone 8 CI and build readiness](diagrams/MILESTONE_8.png)

[Editable source](diagrams/MILESTONE_8.puml)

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

title KanbanFlow Milestone 8 CI and Build Readiness
start
:Main push or pull request targeting main; <<#1D4060>>
fork
 :Backend job on Ubuntu; <<#1D4060>>
 :PHP 8.4 and Composer dependencies; <<#1D4060>>
 :SQLite test environment and Laravel tests; <<#174A43>>
fork again
 :Frontend job on Ubuntu; <<#1D4060>>
 :Node.js 24 and npm ci; <<#1D4060>>
 :Lint and TypeScript/Vite build; <<#1D4060>>
end fork
:Review exact commit and job results; <<#174A43>>
:Record historical readiness evidence; <<#174A43>>
note right
Route-based lazy loading reduces
initial page-module loading.
CI does not deploy or prove
production recovery/readiness.
end note
stop
@enduml
```
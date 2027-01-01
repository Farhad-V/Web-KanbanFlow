# KanbanFlow Upgrade and Rollback Guidance

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and limits

This guide provides an assessment and verification sequence for updating KanbanFlow source/assets/configuration and deciding how to recover if an update fails.

It is not a demonstrated production runbook. Hosting topology, backup retention, recovery objectives, and verified restore procedures have not been established here. Production writes, deployment, and data restoration require the authorized operation and environment-specific evidence.

## Identify the starting point

Record:

- Current source commit/tag and target version.
- Whether the running assets match that source.
- Actual PHP/Node/dependency and database environment.
- Deployment layout, configuration locations, and service controls.
- Local changes, untracked files, and environment values that must be preserved.
- Known issues and security behavior in both versions.

Main may be newer than a published tag. Package metadata alone does not establish which source or assets are running.

## Compatibility review

| Area | Assess before changing |
| --- | --- |
| Source/API | Routes, request/response behavior, permissions, and supported consumers. |
| Database | Schema/data changes, migration requirements, and old/new source compatibility. |
| Configuration | Hosts, stateful origins, cookies, secrets, and cache effects. |
| Dependencies | Lockfile changes and required runtime/extensions. |
| Frontend | Built assets, routes, and affected browser journeys. |
| Recovery | Available backups, restore evidence, and safe source/assets/configuration combinations. |

Read the exact target release notes and diff. A migration is not automatically reversible, and a code checkout is not a data recovery operation.

## Preserve before updating

Preserve unrelated source work and environment files without committing secrets. Record the known-good version and relevant lockfiles/assets.

Before data-affecting changes, use an actual verified backup procedure for the target environment. Identify what it protects, where it is stored, how restoration is verified, and who may perform it. This guide does not invent a backup command or imply a successful restore.

Avoid destructive database reset commands as routine upgrade steps. Do not overwrite local work or reuse deployment-specific secrets from examples.

## Known release requirements

| Release | Recorded upgrade effects |
| --- | --- |
| [v1.0.1](v1.0.1.md) | No migrations/dependency upgrades reported; rebuild/restart as applicable. Private-board access restrictions affect users who previously accessed another user's board. |
| [v1.0.2](v1.0.2.md) | No migrations/dependency upgrades reported; align session hosts/origins and clear stale configuration. |
| [v1.1.0](v1.1.0.md) | No migrations/dependency upgrades reported; rebuild frontend assets for themes/UI changes. |

These are historical release claims, not a blanket guarantee for future candidates or later main commits.

For the documented local v1.0.2 setup, APP_URL and VITE_API_URL use http://localhost:8000; FRONTEND_URL uses http://localhost:5173; SANCTUM_STATEFUL_DOMAINS includes localhost:5173,localhost:8000. Use actual deployed domains and transport outside local development.

## Update sequence

1. Agree the target source and operation scope.
2. Review compatibility and preserve required work/data/configuration.
3. Validate the target in an isolated environment.
4. Install dependencies from the intended lockfiles when required.
5. Apply only assessed migrations/configuration changes.
6. Build matching frontend assets and manage services using the environment's procedure.
7. Refresh affected configuration caches when needed.
8. Verify application behavior and persisted state.
9. Record exact identity, results, and limitations.

Use the [setup guide](../../../../README.md) for project commands. Backend configuration cache clearing is a targeted configuration action, not a replacement for service and cookie checks. Do not regenerate the application key as an ordinary existing-installation update step.

## Post-update smoke checks

| Check | Evidence to observe |
| --- | --- |
| Identity/services | Intended source/assets and reachable backend/database. |
| Authentication | Sign-in, sign-out, existing session behavior, and protected requests. |
| Authorization | Permitted resources accessible; relevant denied/private paths rejected. |
| Task data | Existing records readable and accepted edits persist after refresh. |
| Ordering/WIP | Relevant workflow movements and rejected actions behave correctly. |
| UI | Affected themes, navigation, keyboard focus, and narrow layouts. |
| Collaboration/analytics | Relevant comments, notifications, and summaries agree with accepted records. |

Use isolated test accounts/data where appropriate. Do not treat a health endpoint or build success as proof of every journey.

## Failure containment and recovery choice

If checks fail, record the trigger, affected users/data, exact versions, and evidence. Avoid repeated mutations or destructive actions that make the state harder to recover.

Choose between a scoped forward correction and a compatible rollback based on the actual cause, data state, security consequences, and available recovery evidence. Do not silently declare a failed update successful.

## Rollback compatibility assessment

| Layer | Required assessment |
| --- | --- |
| Source | Known-good commit and supported behavior. |
| Assets | Frontend output matches the selected source/API. |
| Configuration | Selected version accepts the current environment settings. |
| Dependencies | Installed packages/runtime match intended lockfiles. |
| Data/schema | Older code can safely read/write the current records. |
| Security | Returning to older permission/session behavior does not introduce unacceptable exposure. |

Rolling back v1.0.1 security/privacy corrections can reintroduce defects. Review version-specific consequences rather than assuming older means safer.

## Data restoration boundary

Restore only from a backup whose coverage and procedure have been verified for the environment. Validate the restore in isolation before production use. Reconcile data created after the backup and document what may be lost.

Code rollback, asset replacement, and configuration changes do not restore deleted records or reverse all migrations. Restoration is its own authorized operation, not an implicit step in source publication.

## Verification and recovery record

Record exact current/target/recovery commit identities, environment, preserved artifacts, compatibility decisions, operations performed, check results, and remaining gaps.

Use the [verification template](verification-template.md). Backend SQLite tests do not demonstrate production MySQL recovery or contention. Browser usability and post-update behavior need relevant runtime evidence.

## Open issues and related guidance

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. See the [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md).

- [Release index](README.md)
- [Release checklist](release-checklist.md)
- [Release pipeline](../../01-Project-Planning/Reference/Project-Management/release-pipeline.md)
- [Quality plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md)
- [Operational backlog candidate PB-003](../../01-Project-Planning/Reference/Project-Management/product-backlog.md)

## Maintenance

Update this guide when runtime, schema, deployment configuration, or actual recovery procedures change. Keep historical release requirements distinct from current target assessment, and synchronize PlantUML source and preview.

No deployment, backup restore, or new release is performed by this documentation update.

## PlantUML diagram

![KanbanFlow upgrade and recovery assessment](diagrams/upgrade-and-rollback.png)

[Editable source](diagrams/upgrade-and-rollback.puml)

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

title KanbanFlow Upgrade and Recovery Assessment
start
:Identify current and target source/environment; <<#1D4060>>
:Review compatibility, permissions, and data effects; <<#40345C>>
:Preserve local work, configuration, and verified backups; <<#1D4060>>
:Validate update in isolated environment; <<#40345C>>
if (Target checks pass and operation authorized?) then (yes)
 :Apply environment-specific update; <<#1D4060>>
 :Verify services and accepted data; <<#174A43>>
 if (Post-update checks pass?) then (yes)
  :Record successful update evidence; <<#174A43>>
 else (no)
  :Contain failure and assess recovery; <<#51402C>>
  :Choose compatible forward fix or verified rollback; <<#51402C>>
 endif
else (no)
 :Keep update pending and record blocker; <<#51402C>>
endif
stop
@enduml
```
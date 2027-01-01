# KanbanFlow Deployment Architecture

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Repository-backed components

The runtime design contains a browser application built from `frontend/`, a Laravel backend from `backend/`, and persistent application data. The local example uses MySQL. Hosting layout, domains, redundancy, TLS termination, and service supervision remain environment-specific decisions; this document does not claim a deployed topology.

| Component | Operational responsibility |
| --- | --- |
| Browser/client assets | Serve the matching React/Vite build and support SPA navigation. `VITE_API_URL` must match the intended API when building. |
| HTTP server/PHP runtime | Route backend requests through its public entry point; configure transport, proxy handling, and runtime extensions for the target. |
| Laravel API | Authentication, resource ancestry, server authorization, validation, and database mutations. |
| Database | Domain records and configured session/cache/queue tables where those drivers are used. |
| Storage | Configured local/private/public disks or an explicitly configured external disk; protect private data. |
| Background services | Supervise workers/scheduled tasks only where actual application behavior and configuration require them. |

## Current configuration boundaries

The backend environment example uses database sessions, cache, and queues, and a local filesystem disk. [Filesystem configuration](../../../../backend/config/filesystems.php) includes private/public local and S3 settings; S3 configuration is not proof of an active cloud deployment or implemented attachment feature. Determine the actual data written before defining backup scope.

The [queue configuration](../../../../backend/config/queue.php) supports multiple drivers. Inventory actual queued work before prescribing worker scale or notification latency; PHPUnit's synchronous test setting does not demonstrate deployed asynchronous delivery.

## Trust and failure boundaries

Browser UI restrictions are not server authority. Public frontend assets may be cached, but credentials and private API data require the appropriate transport/session controls. Cross-origin SPA sessions depend on coordinated API URL, trusted stateful domains, CORS, and cookie settings. Shared service failures can affect sessions, cache, or queue work as well as domain data.

## Request and asset paths

1. The browser loads the matching frontend build from its actual static hosting location.
2. Client requests use the build's API configuration and the browser's session/CSRF context.
3. The target HTTP/PHP entry path reaches Laravel through `backend/public`, with the actual middleware and route contracts.
4. Laravel performs ancestry, authorization, validation, persistence, and relevant side effects.
5. The client consumes the operation-specific response and refreshes authoritative state where applicable.

Configure SPA deep-link fallback for client navigation while preserving API status/JSON responses. Do not route failed API requests into a frontend HTML fallback. Vite development/preview servers do not establish a production hosting architecture.

## Deployment units and identity

| Unit | Identity and compatibility to record |
| --- | --- |
| Backend source | Exact commit, public entry point, runtime/extensions, and installed Composer lock baseline. |
| Frontend assets | Source commit, npm lock baseline, build-time API settings, and matching artifact identity. |
| Database/schema | Engine/version, applied migrations, data compatibility, and actual selected connection. |
| Configuration/key | Protected environment values, established application key, actual cache state and secret recovery reference. |
| Services/storage | Actual drivers, writable roots, service controls, and protected data locations. |

A shared package version string does not establish that source, assets, database, and configuration belong to the same compatible deployment. Record actual units through [release verification](../Release-History/verification-template.md).

## Exposure and trust boundaries

| Boundary | Required target assessment |
| --- | --- |
| Public client/static path | Only intended build artifacts exposed; no environment files, repository internals, dumps, or private storage. |
| Backend HTTP entry | Public entry point and transport/proxy behavior appropriate to target; preserve request/status handling. |
| SPA session/origin | Actual API/frontend hosts, CORS credentials, stateful domains, cookies and CSRF behavior agree. |
| Application authority | Server checks apply independently of client visibility; nested resource and private-data boundaries remain enforced. |
| Data/service network | Database/storage/service access and credentials limited to the actual operational need. |
| Operator/backup access | Restricted procedures for configuration, key, artifacts, logs, and recovered private data. |

These are assessment requirements, not claims that infrastructure controls are configured or audited. Workspace visibility metadata does not establish anonymous public sharing. Filesystem/S3 settings do not establish implemented file delivery or a deployed cloud store.

## Persistence and service dependencies

The local example selects database-backed sessions/cache/queues. Inventory what the actual installation uses and how service/database outages affect authentication, domain writes, or queued work. Operational logs, domain activity records, and backup metadata have different purposes and protection needs.

Use actual application behavior to decide whether worker/scheduler services are required and how they are supervised. Do not assume every notification is asynchronous or that framework driver options are active services. Reconcile relevant queued work and external side effects when restoring data.

## Availability, scaling, and recovery decisions

| Scenario | Decision and evidence required |
| --- | --- |
| Single instance | Target service controls, failure detection, restart/recovery procedure, and protected persistent state. |
| Multiple API instances | Compatible source/configuration, session/cache coordination, storage access, and concurrency assumptions. |
| Cached/static assets | Build identity, invalidation/versioning approach, and compatibility with the running API during rollout. |
| Database changes | Migration sequencing and old/new source/schema compatibility; safe data recovery options. |
| Backup restoration | Coordinated database/files/key/runtime recovery point and actual restore validation. |

No redundant hosting, automatic failover, deployment slots, autoscaling, or recovery-time objective is established by the repository. Assess such capabilities explicitly if introduced rather than inferring them from a diagram.

## Failure observations and verification

Distinguish static availability, API reachability, database-backed readiness, real SPA sessions, and accepted persisted mutations. The health response is narrower than an end-to-end journey. Inspect actual source/assets identity, relevant service diagnostics, current authority, and data state after a rollout or recovery.

Backend SQLite results do not establish deployed MySQL contention; frontend builds do not establish browser behavior. Use [verification layers](../../06-Testing/Reference/verification-layers.md), [deployment guide](deployment.md), and [backup runbook](backup-and-recovery-runbook.md) for scoped evidence. Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass.

## Target architecture record

Before an actual operation record non-secret host/origin paths, runtime and artifact identities, database/schema, storage/drivers, service controls, transport/proxy assumptions, monitoring, backup/recovery evidence, operators, and remaining decisions. Keep credentials and actual keys outside the diagram and shared record.

Update this architecture when those boundaries change. The diagram below describes logical deployment responsibilities with target-specific choices unresolved; it is not an inventory of running production hosts or a completed infrastructure/security audit.

## Operational decisions still required

Record target hosts, TLS/proxy behavior, database version/isolation, storage locations, credential management, service controls, monitoring, backup retention, recovery objectives, and ownership. Assess scaling/session consistency if multiple API instances are introduced. Do not infer high availability from the component diagram.

See [environment review](environment-and-configuration.md), [system architecture](../../04-System-Design/Reference/system-architecture-diagram.md), and [backup runbook](backup-and-recovery-runbook.md).

## PlantUML diagram

[View KanbanFlow deployment architecture](../diagrams/deployment-architecture.png) · [Inline figure in numbered deliverable](../01-%28PP%29-Production-Preparation.md)

[Editable PlantUML source](../diagrams/deployment-architecture.puml)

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

title KanbanFlow Deployment Boundaries - Actual Target To Be Recorded
left to right direction
actor "Browser\nSPA session / CSRF" as B
package "Public HTTP surfaces" {
 rectangle "Static frontend build\nmatching source / API configuration" as UI #1D4060
 rectangle "HTTP / PHP entry\nbackend/public" as HTTP #1D4060
}
package "Application boundary" {
 rectangle "Laravel API\nauthentication / ancestry / authority" as API #1D4060
 rectangle "Background services\nonly where configured and required" as BG #1D4060
}
package "Persistent / protected state" {
 database "Actual database\ndomain + selected service tables" as DB #174A43
 rectangle "Configured storage\nactual private/public/external use" as FS #40345C
 rectangle "Protected configuration\nestablished key / secrets" as CFG #1D4060
}
rectangle "Recovery artifacts\ncoordinated point + compatible runtime" as REC #1D4060
B --> UI : load matching assets
B --> HTTP : session-aware API requests
HTTP --> API : preserve routes / responses
API --> DB : validated persistence
API --> FS : actual storage use
CFG ..> API : target settings
BG --> DB : relevant work only
REC ..> DB : assessed restore scope
REC ..> FS : required files
REC ..> CFG : protected recovery
note bottom of HTTP
Hosts, TLS/proxy, service supervision,
and production topology remain target-specific.
end note
@enduml
```

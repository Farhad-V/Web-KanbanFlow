# Go Live and Handover (GLH)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Go-live readiness and handover package (proposed)

A live application requires identified runtime services and protected data, not only a live public prototype. GitHub Pages provides the interactive static demonstration; no production API/database, actual user service, operational handover or availability guarantee has been confirmed here. The exact source candidate checks are green but target readiness is unknown.

| Handover item | Acceptance criterion and evidence |
| --- | --- |
| Runtime manifest | Approved target/HTTPS hostname, actual source SHA, immutable frontend asset identity, app/DB versions and deployment time |
| Access and configuration | Authorized operator and ownership boundaries; protected credentials and key/config references, debug off, proper CORS/stateful/cookie routing |
| Data and backup | Database migration/output, compatibility, protected backup/checksum/restore point and isolated recovery evidence; agree retained versions/RPO/RTO |
| Operational procedures | How to observe actual health + DB, log errors safely, manage services, incident escalation and maintenance; no unconfirmed on-call or SLA |
| User documentation | Core role/journey guidance, known limits, read-only/denied behaviors appropriately explained; prototype demonstration clearly separate |
| Release and support records | Exact PR/main CI, acceptance and residual risk, actual smoke output, rollback path, ownership/contact and follow-up date approved |

![Deployment readiness and operational handoff](diagrams/workflow.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/workflow.puml).

## Planned target go-live checks and communication

| Check | Expected observation | Current state |
| --- | --- | --- |
| Public routing and assets | HTTPS routing, correct built frontend and API URL, no debug output, refresh of SPA deep links | Not run |
| API health and DB | `/api/health` responds plus actual authenticated database query; no inference from health alone | Not run on target |
| Session and security | Register/login (if allowed), actual cookies/CSRF, logout and denied guest access; test private board and owner-only membership | Scoped exact isolated browser baseline passed; target unverified |
| Role/resource flows | Authorized workspace/project/board/column/task, direct denied wrong ancestry/private mutation, accepted state persists | Scoped backend/browser baseline; target unverified |
| WIP and ordering | Controlled synthetic active-task WIP and denied overflow, correct ordering and relevant activity | Exact isolated contention and browser checks passed; target unverified |
| Data integrity and recoverability | Protected pre-change backup/reference, authorized restore evidence and compatible recovery | 19 tables exact in isolated DB rehearsal; target backup not verified |
| Reliability and handover | Monitoring signals tested; operator can use recovery/support procedure, agreed thresholds and contact channel | Not established |

Smoke must use authorized synthetic scope; do not create or delete real shared user data to force a check. Stop release and preserve evidence on material failure; assess data/schema changes before choosing compatible recovery. Inform actual approved recipients through authorized channels only; no external communication has been sent.

## Handover acceptance record

| Record field | Current observation |
| --- | --- |
| Production target, service owner and operator | Not confirmed |
| Approved release/version and exact deployment time | Not confirmed |
| Live service/asset revision, backup and run logs | Not observed |
| Target acceptance and residual risks | Not run / not approved |
| Monitoring threshold/SLO, support contact and schedule | Not agreed |
| Post-go-live decision | Pending actual runtime and approval |

Record actual observations with UTC time, role, environment and evidence separately from proposed checklists. Verification gates on this source baseline are [Continuous Integration](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533), [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470), [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536), [Documentation checks](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198502); none proves successful live rollout. Pass the handover package to the authorized operator only after target and scope are confirmed.

## Source and verification references

- [deployment](Reference/deployment.md)
- [backup recovery activity](Reference/backup-recovery-activity.md)
- [verification template](Release-History/verification-template.md)
- [README](../08-Maintenance-Evolution/README.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

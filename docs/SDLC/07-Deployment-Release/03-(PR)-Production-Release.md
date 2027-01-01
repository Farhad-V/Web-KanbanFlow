# Production Release (PR)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Proposed controlled production runbook (not executed)

Execute only after separate authorization and target identification. Use a staged candidate rather than directly editing live source. Commands below express typical Laravel/Node operations, not a confirmed server-specific procedure; adapt to approved runtime, service manager and assessed migration compatibility. Never run these against an unapproved target.

| Step | Precondition and intended action | Verification / stop condition |
| --- | --- | --- |
| 1. Preflight | Record target, live SHA/assets and DB identity, authorized operator, window and current effective configuration. Check disk, runtime, PHP extensions and database availability | Stop if source/target/version unknown or insufficient resources |
| 2. Capture recovery point | Protect previous app/assets, environment/key references and consistent DB backup; verify checksum, access and separate restore viability | Stop before mutation if backup/rollback compatibility unknown |
| 3. Stage artifact | Fetch exact candidate; install locked Composer packages consistent with runtime; build frontend with correct public API URL from npm lock | Check source revision and build digest; stop if dependency/build fails |
| 4. Review data path | Inspect migration status and candidate changes; assess backward compatibility, data impact, and maintenance controls | Stop if migration plan unapproved; do not execute destructive down/fresh/reset |
| 5. Apply approved changes | Use target's existing release procedure, assessed migration only, configure app runtime and refresh relevant caches/services | Record actual migration output, service identity, revision and errors |
| 6. Switch traffic | Adopt approved source/assets and route/TLS configuration, preserve previous compatible fallback | Verify browser loads actual expected assets and correct HTTPS API |
| 7. Smoke/acceptance | Health + database-backed session, allowed/denied board routes, representative task persistence and WIP rejection; verify no hidden leaks | If critical check fails, stop additional changes and initiate assessed rollback decision |
| 8. Record | Timestamp, operator, exact artifact/SHA, output, residual risk, approval and monitoring/handover | No production success until actual observed results |

Example proposed build/verification command sequence in an isolated candidate preparation directory:

~~~bash
git rev-parse HEAD
cd backend
composer install --no-dev --optimize-autoloader
php artisan migrate:status
cd ../frontend
npm ci
npm run build
~~~

Use the target's existing app key and protected environment; never copy development example credentials or regenerate established key. The controlled production migration command, if appropriate, is `php artisan migrate --force` only after review/authorization and recovery preparation. It is not executed here. Cache and service reload depend on actual target settings; use the approved runtime controls and verify running rather than simply staged files.

![Upgrade activity and recovery decisions](diagrams/upgrade-activity.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/upgrade-activity.puml).

## Backup and recovery decision

The prior exact main isolated MySQL job demonstrated a consistent database dump, checksum, separate empty destination restore, exact 19-table row counts/digests, authenticated app reads and negative private access/WIP plus an accepted persisted edit. This supports a database-only recovery rehearsal, not proof of production backup coverage. [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470).

| Symptom | Decision rule | Recovery check |
| --- | --- | --- |
| Build or dependency install fails before switch | Keep prior version running; preserve logs and resolve candidate | Prior assets/API continue healthy; no data changes |
| New app/asset fails after switch, schema compatible | Consider restore previous source/assets/config after operator assesses impact | Check running SHA, asset digest, browser/session and database-backed behavior |
| Schema migration or data mutation fails/inconsistent | Freeze further changes; assess actual migration/persistence and compatibility; do not blindly reverse | Use separately authorized recovery decision; compare expected recovery point and restored domain invariants |
| Private exposure/unauthorized mutation | Escalate high-priority confidentiality/integrity incident; preserve sanitized evidence | Verify affected access paths and owner scope post-containment; assess impact |
| Restore of database required | Restore into a separate controlled destination first; never overwrite existing live data without explicit assessed approval | Check checksum, row/table identity, app key/config compatibility, positive/negative smoke, recovery point versus newer data |

Backup policy for actual target still requires operator, secret/key protection, secure access, encryption, offsite coverage, retention and agreed RPO/RTO. Do not claim recovered production data or completed rollback.

![Recovery activity with decision gates](diagrams/backup-recovery-activity.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/backup-recovery-activity.puml).

## Actual release record template

| Field | Observation |
| --- | --- |
| Candidate / target / operator | Current source baseline known; production target and operator not established |
| Approved change / time / reviewer | Not established |
| Previous version / restored backup point | Not recorded for target |
| Executed migration and result | Not run |
| Source/assets and runtime identity | Not observed for target |
| Smoke and acceptance / rollback decision | Not run |
| Residual risk and handover | Await documented approval and target evidence |

## Source and verification references

- [release and upgrade runbook](Reference/release-and-upgrade-runbook.md)
- [DEPLOYMENT RUNBOOK](Reference/Evidence-Summaries/02-Operations/DEPLOYMENT-RUNBOOK.md)
- [upgrade and rollback](Release-History/upgrade-and-rollback.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

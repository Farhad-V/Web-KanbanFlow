# Deployment and recovery runbook

**Evidence status:** Environment-specific procedure outline; actual production steps, operator and target pending.

1. Record authorized target, current/intended SHA and matching frontend assets, exact lockfiles and runtime/data compatibility.
2. Preserve application key, configuration, and database; demonstrate appropriate recovery point/restore on an isolated target before a consequential rollout.
3. Install locked dependencies and compile client assets, apply reviewed configuration and migrations only; confirm actual origins, cookies, stateful domains and services.
4. Verify actual API/database-backed operations, sessions, private denial paths, task WIP/order and affected browser journeys. Use isolated test records.
5. On failure, stop and assess current state; choose compatible code/assets/configuration rollback or validated data-recovery operation. Source rollback does not restore lost data.

Do not regenerate an existing key or use migrate:fresh to troubleshoot. Target-specific commands, traffic handling, rollback decisions and evidence must be filled in and authorized separately.

Source: [Local setup](../../../../local-setup.md) · [Deployment architecture](../../deployment-architecture.md) · [Environment configuration](../../environment-and-configuration.md) · [Backup/recovery](../../backup-and-recovery-runbook.md) · [Release/upgrade](../../release-and-upgrade-runbook.md).

[Phase guide](../../README.md) · [Deliverables index](../../../DELIVERABLES.md)

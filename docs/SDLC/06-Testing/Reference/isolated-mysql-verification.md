# Isolated MySQL verification

This is a repeatable, non-deploying rehearsal associated with [#127](https://github.com/Farhad-V/Web-KanbanFlow/issues/127) and [#126](https://github.com/Farhad-V/Web-KanbanFlow/issues/126), separate from the existing SQLite feature tests. The workflow at [mysql-isolated-verification.yml](../../../../.github/workflows/mysql-isolated-verification.yml) records the exact candidate SHA, PHP version, MySQL server version, each result and measured rehearsal times in GitHub Actions. A workflow definition or previous green run does not establish a pass for a newer candidate.

## MySQL contention schedules (#127)

The workflow provisions a fresh MySQL 8.4 service. The harness creates committed synthetic fixtures, then uses two independent PHP processes carrying real Sanctum bearer tokens through the Laravel HTTP kernel (routing, authentication, authorization, validation and production controllers). It holds the relevant column row using an independent transaction until MySQL's `performance_schema.data_lock_waits` confirms **both** request sessions are waiting. If actual contention is not observed within the deadline, the check fails rather than treating two nearby requests as evidence of contention. After releasing the lock, it evaluates the exact HTTP outcomes and persisted data.

| Competing requests | Expected outcome |
| --- | --- |
| Two active creates with one free WIP slot | One 201, one WIP 422; exactly one active task and one committed creation activity. |
| Two moves from separate source columns into one free slot | One 200, one WIP 422; rejected task stays in its original column, no lost task and one move activity. |
| Move and create into one free slot | Either move or create accepted; other rejected consistently, no WIP overrun or phantom activity. |
| Two creates in a column with an existing task and no WIP limit | Both 201; existing task remains first and new positions are unique and contiguous. |
| Two reorders in a full column | Both 200; no WIP exception for within-column reorder, positions contiguous and final order matches one of the serial schedules. |
| Reorder against append into the last available WIP slot | Both accepted; expected order persists, exactly three active tasks, no duplicate positions. |

See [contention harness](../../../../backend/tests/Integration/mysql-contention.php), [request worker](../../../../backend/tests/Integration/mysql-request.php), and [shared test setup](../../../../backend/tests/Integration/mysql-bootstrap.php). It is deliberately separate from PHPUnit's SQLite suite and requires a disposable MySQL test database; root is used only inside the isolated service to inspect lock waits. No production credentials are accepted or required. This is bounded evidence, not proof of every transaction interleaving, load level, deadlock/retry policy, deployment, or all supported engine versions.

## Database-only recovery rehearsal (#126)

The same workflow creates separate, initially empty source and destination schemas in that ephemeral MySQL service. The runner is the rehearsal operator; it uses only disposable synthetic accounts and no external side effects. Dumps, fixture state and synthetic tokens are restricted to a temporary directory, not printed, uploaded or committed. The runner removes its temporary files on exit and the CI service expires with the job. These are rehearsal controls, not production backup retention, encryption, or operational ownership decisions.

The [recovery harness](../../../../backend/tests/Integration/mysql-backup-recovery.php) and workflow execute the following checkpoints:

1. Migrate the source schema, create isolated fixtures, then exercise authenticated task creation/assignment, movement, commenting and reads.
2. Capture every database table's row count and deterministic canonical row digest, independent of row retrieval order. Do not retain tokens or dump contents in shared results.
3. Dump the source with `mysqldump --single-transaction --no-tablespaces --set-gtid-purged=OFF` and record observed duration, size and integrity checksum. Make an additional synthetic source change after capture to distinguish the recovery point from newer writes.
4. Verify checksum and destination emptiness, restore the dump into that **separate** destination, and compare the complete restored relational snapshot before requests update token metadata.
5. Demonstrate authenticated task list, comments, activities and notification reads; ordinary member, outsider and anonymous access denials; WIP rejection without a persisted overflow task; and an accepted edit that actually persists. Confirm the post-backup source change is not recovered.

Run evidence must distinguish passed, failed, and blocked/not-run steps. Times are observations on tiny synthetic data, not measured production RPO/RTO. The rehearsal protects only the database; it does not demonstrate backups of external files, secrets, application-key recovery, a deployed session/cache/queue configuration, release rollback, encryption at rest, off-site storage, or a full production recovery. Compatibility beyond this exact code/dependencies and MySQL service is unverified. Production recovery still requires a selected target, protected storage, authorized operators, retention, key management, and agreed recovery objectives, as described in the [backup and recovery runbook](../../07-Deployment-Release/Reference/backup-and-recovery-runbook.md). Never adapt this script to an existing installation or override its database guard.

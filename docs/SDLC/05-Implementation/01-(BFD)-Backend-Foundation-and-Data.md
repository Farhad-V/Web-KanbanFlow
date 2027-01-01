# Backend Foundation and Data (BFD)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** source `b1e53e6374622572c3009f4534f10ee61318c069`. This deliverable documents the backend foundation and reproducible local workflow. It does not execute migrations or modify an existing environment.

## Runtime and dependency inventory

The backend is Laravel 13 with PHP, Composer, Sanctum, Eloquent and MySQL. The application manifest specifies PHP `^8.3`, Laravel `^13.8`, Sanctum `^4.0`, and PHPUnit `^12.5.12`; use the checked-in Composer lockfile to resolve the exact versions. CI uses PHP 8.4 with Composer v2 and SQLite in-memory for feature/unit tests. PHP 8.4.29, Laravel 13.40.0, Sanctum 4.3.2 and PHPUnit 12.5.31 were recorded for the exact December 31 candidate, not an already-inspected production host.

| Layer | Repository implementation | Reproducibility control |
|---|---|---|
| Entry point | `public/index.php`, `bootstrap/app.php`, `artisan` | Laravel public directory only, configured application environment |
| Web/auth | `routes/web.php`, Auth controllers | Stateful session, CSRF, password hashing, login throttle |
| API | `routes/api.php`, API controllers | JSON and auth:sanctum, explicit scoped resource rules |
| Models | `app/Models/` | Eloquent casts, relations, soft-delete behavior |
| Authorization | `app/Policies/` and board visibility scope | Owner/manager rules, owner-only membership writes, private resource visibility |
| Collaboration | `app/Services/ActivityLogger.php`, notification model relations | Workspace-scoped logs and user-scoped database notifications |
| Schema | `database/migrations/`, factories, seeders | Ordered migrations, FK actions and indexes, test-only fixtures |
| Validation | `backend/tests/`, phpunit.xml | SQLite feature tests, separate real MySQL contention/restore integration scripts |

The local environment template uses `APP_ENV=local`, `APP_DEBUG=true`, MySQL, database-backed sessions/cache, database queue configuration and local filesystem. These are development defaults, not safe production defaults. Never publish real .env content, keys, connection credentials or database dumps. A new environment needs a generated app key; an existing environment must preserve its key and data. A framework job table or configured queue is not proof of deployed worker operation.

## Migration and data foundation

The schema is managed by versioned Laravel migrations, not manually inferred from mockups. The principal migration groups are:

| Migration sequence | Structure established |
|---|---|
| 0001_01_01_000000 → 000002 | users, password_reset_tokens, sessions, cache/cache_locks, jobs/job_batches/failed_jobs |
| 2026_07_14_172813 | personal_access_tokens for Sanctum's supported data model |
| 2026_07_18_164350 → 164654 | workspaces and workspace_user membership pivot, unique workspace/user pair |
| 2026_07_19_140215 → 174936 | projects and boards, scoped slug constraints and ordered positions |
| 2026_07_19_181154 → 184626 | columns and tasks, optional WIP, nullable assignment/completion and indexed positions |
| 2026_07_20_162512 → 172020 | task comments and activity logs with scoped relationships |
| 2026_07_20_175702 | UUID polymorphic database notifications |

The physical schema and relationships are catalogued in [LLD](../04-System-Design/02-%28LLD%29-Low-Level-Design.md). IDs and timestamps originate from persistence; UI ordering is a server-managed position, and client-supplied position edits are prohibited on ordinary update endpoints. Controllers serialize ordering writes with transactions and row-level locks. The test data factory/seeders are isolated development tools: the default seeder creates a Test User; never seed sample accounts into a live database or copy real customer records into a demo.

A restore is not just a set of tables. It must preserve the application's approved configuration, schema version, storage and relevant keys, and be validated through row checks plus actual authorized and denied requests. The existing MySQL recovery script demonstrates one isolated restoration path; no production restore is established by its existence.

## Reproducible local developer commands

From a clean checkout, use an isolated or otherwise authorized empty MySQL database and dedicated credentials. Use the same hostname across application URLs to preserve session/cookie behavior. The following is an example of a fresh local environment; **do not overwrite existing .env or generate a new key for an initialized instance.**

```bash
cd backend
composer install
# Only for a fresh environment with no .env:
cp .env.example .env
php artisan key:generate
# Edit .env to point at an authorized local MySQL database.
php artisan migrate:status
php artisan migrate
php artisan serve --host=localhost --port=8000
```

Set `APP_URL=http://localhost:8000`, `FRONTEND_URL=http://localhost:5173`, `SANCTUM_STATEFUL_DOMAINS=localhost:5173,localhost:8000` for the template local arrangement. Check database host/port/name/user/password from your local configuration, not from copied production secrets. Use `php artisan route:list` to discover current routing; `GET http://localhost:8000/api/health` returns the application health response but does not prove a usable database. Test a real registration/login and authorized workspace request on the disposable local environment.

```bash
# From backend, with test configuration checked:
php artisan config:clear
php artisan test
vendor/bin/pint --test
```

Use the backend `phpunit.xml` (in-memory SQLite) and the dedicated [isolated MySQL verification](../06-Testing/Reference/isolated-mysql-verification.md) workflow for actual MySQL contention/backup checks. Do not run `migrate:fresh`, reset a remote database or replay an isolated destructive test script against an existing application. The local setup reference lists troubleshooting and environment examples.

![Local development and verification workflow](Diagrams/development-workflow.png)

*Documented local development only; not a claim of production deployment.* [Editable PlantUML source](Diagrams/development-workflow.puml).

## Foundation implementation and verification gates

| Check | Evidence to collect | Exit condition |
|---|---|---|
| Dependency installation | Exact Composer lockfile, PHP extensions/runtime and successful install | No unresolved dependencies or unchecked lockfile changes |
| Schema initialization | Target namespace/database identity; migration status and migration result | Only intended fresh/test target modified; schema version recorded |
| API/session | Health response, CSRF cookie, valid session, protected resource and denied guest request | Successful session and server authorization; no secret material in report |
| Domain integration | Feature tests, MySQL workload and restored snapshot | Parent/role boundaries, ordering, WIP and no partial writes on failure |
| Code quality | Pint check and peer review when changed | Consistent style and test-focused diff |
| Deployment handover | Candidate SHA, logs, rollback path, target configuration | Pending approved production deployment and environment validation |

The December 31 candidate reports 164 SQLite tests and 473 assertions, six isolated MySQL request schedules, and 19 restored tables matching expected checks. These are scoped observations for exact tested candidate `469791aa968950b371beab483c5943efded566a6`; they are not statements about a live database. Revalidate exact head before release. The source remains on the existing local/CI foundation.

## Source and verification references

- [Composer manifest](../../../backend/composer.json) · [Composer lockfile](../../../backend/composer.lock) · [Backend README](../../../backend/README.md)
- [Physical migrations](../../../backend/database/migrations/) · [API routes](../../../backend/routes/api.php) · [Laravel bootstrap](../../../backend/bootstrap/app.php)
- [Dependency baseline](Reference/dependency-baseline.md) · [Development workflow](Reference/development-workflow.md) · [Local setup](../07-Deployment-Release/Reference/local-setup.md)
- [Exact candidate evidence](../07-Deployment-Release/Release-History/candidates/469791aa9689.md) · [Isolated MySQL workflow](../../../.github/workflows/mysql-isolated-verification.yml)

**Status:** source-grounded current backend foundation; local setup guidance, no production migration or release authorization.

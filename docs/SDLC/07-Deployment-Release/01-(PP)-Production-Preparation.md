# Production Preparation (PP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Environment prerequisites and deployment topology

The current documented local installation is split into PHP Laravel API and React/TypeScript Vite client with a MySQL database. The production topology is a **proposal**: browser accesses trusted HTTPS frontend/static assets and API routing; API requires PHP runtime and persistent MySQL; backend secrets are protected from client assets and public directory. The actual host, web/PHP service, certificate management, firewall, capacity and operators are not established. Do not equate GitHub Pages static prototype publishing with product hosting.

| Component | Source-supported baseline | Preparation decision for target |
| --- | --- | --- |
| API runtime | Laravel 13, Sanctum 4; PHP manifest ^8.3, CI PHP 8.4; Composer lock | Select compatible PHP with extensions, installed dependency identity, runtime account, writable storage/cache, document root restricted to Laravel public directory |
| Build/static frontend | React 19, TypeScript/Vite, Node 24 CI, npm lock | Build immutable assets from exact commit with intended public API URL; serve SPA routes and assets with appropriate fallback |
| MySQL | Local example MySQL; isolated CI MySQL 8.4; SQLite PHPUnit not a production substitute | Select supported target/version, scoped application account, migration credentials, backups and storage limits |
| Sessions, cache, queues | Example database drivers; configured session cookies and Sanctum stateful domains | Validate actual drivers/tables and process supervision only where required; verify trusted origins, TLS and cookie settings |
| Network and secrets | Local development loopback/localhost example and debug mode | Authorize actual hostname/TLS and reverse proxy; no public debug output; protect key, DB credentials and environment files |

![Proposed target deployment boundaries](diagrams/deployment-architecture.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/deployment-architecture.puml).

## Reproduce a new disposable development installation

For a fresh local installation only, verify PHP/Composer/Node/npm/MySQL and required extensions; clone at a reviewed commit, create a new database (do not reuse production or existing user data). Use the source [local setup](Reference/local-setup.md), [backend example](../../../backend/.env.example) and [frontend example](../../../frontend/.env.example).

~~~bash
git clone https://github.com/Farhad-V/Web-KanbanFlow.git
cd Web-KanbanFlow/backend
composer install
cp .env.example .env
# Configure a NEW local database, trusted origins, and development settings.
php artisan key:generate
php artisan migrate
php artisan serve --host=localhost --port=8000
# separate terminal at repository root:
cd frontend
npm ci
cp .env.example .env
# Match VITE_API_URL to the running API.
npm run dev -- --host=localhost --port=5173
npm run build
~~~

Developer local defaults are not production values. Keep both origins consistently localhost (or consistently 127.0.0.1 in the browser fixture). Never overwrite existing environment, regenerate established app key, run fresh/reset migrations or seed real databases during upgrade. Check health endpoint and a DB-backed authenticated query; the health response alone is not DB readiness.

## Configuration and readiness checklist

| Gate | Expected record | Status |
| --- | --- | --- |
| Host/domain/TLS | Target approved, actual URLs, web root/proxy route, HTTPS and redirect verified | Not established |
| App credentials/key | Preserve existing key securely, access controls and compatible recovery; production debug disabled | Target-dependent, unknown |
| Backend env and database | APP_ENV/APP_URL, DB runtime user/driver, migrations/schema status, effective cached config | Local example verified; target unknown |
| Frontend origin | FRONTEND_URL, VITE_API_URL at build time, Sanctum stateful domains, CORS allowlist and credentials, session cookie domain/path/TLS | Source contract known; target browser check pending |
| Process/storage | PHP service identity, writable private storage/logs/cache, DB session/cache/queue tables; service controls if required | Not established |
| Data protection | Pre-change protected backup reference, checksum, isolated restore, key/asset compatibility and retained previous version | 19-table disposable DB restore evidence; production storage/retention/access/RPO/RTO pending |
| Verification | Exact PR/main CI, target smoke cases, negative auth/role and persistence checks | Baseline CI success; target smoke not run |
| Acceptance | Authorized operator, maintenance scope, rollback decision owner, release version and approval | Not established |

Do not include real secrets or dump contents in documentation, logs or client configuration. Vite build variables are public; do not put backend credentials there. Treat environment and cached runtime settings separately: edited file is not proof effective configuration changed. Configuration change may require assessed cache reload, rebuild and service restart; verify through actual browser/session and DB-backed requests.

## Source and verification references

- [local setup](Reference/local-setup.md)
- [environment and configuration](Reference/environment-and-configuration.md)
- [deployment architecture](Reference/deployment-architecture.md)
- [backup and recovery runbook](Reference/backup-and-recovery-runbook.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

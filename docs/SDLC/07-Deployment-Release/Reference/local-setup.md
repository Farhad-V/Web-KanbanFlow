# KanbanFlow local setup

[Back to project overview](../../../../README.md) · [Implementation status](../../05-Implementation/Reference/implementation-status.md)

## Technology and prerequisites

| Component | Baseline |
| --- | --- |
| Backend | Laravel 13, Sanctum 4, PHP manifest requirement `^8.3`; CI uses PHP 8.4. |
| Database | MySQL for the documented local setup; backend tests use SQLite. |
| Frontend | React 19, TypeScript 6, Vite 8, Tailwind CSS 4. |
| Client libraries | Axios, TanStack Query, React Router, React Hook Form, Zod, and dnd-kit. |
| Tools | Composer 2, Node.js 24 (CI baseline), npm, and Git. |

Use the committed lockfiles for exact dependency versions. Installed PHP must satisfy all locked packages and required extensions, including the MySQL PDO driver for the local database. See the [dependency baseline](../../05-Implementation/Reference/dependency-baseline.md).

On Windows, XAMPP can supply MySQL and a compatible PHP installation. Check `php -v`: an older bundled PHP may need upgrading. The demo below runs the API and frontend in separate terminals.

## Run the local demo

These steps initialize a **new local installation**. For an existing installation, preserve its environment file, application key, and database; follow the [upgrade and rollback guide](../Release-History/upgrade-and-rollback.md).

### 1. Get the source and create the database

```bash
git clone https://github.com/Farhad-V/Web-KanbanFlow.git
cd Web-KanbanFlow
```

Start MySQL, then create the database using your database administration tool:

```sql
CREATE DATABASE kanbanflow
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
```

### 2. Configure the backend

From the repository root:

```bash
cd backend
composer install
```

Copy the example configuration in PowerShell:

```powershell
Copy-Item .env.example .env
```

On Linux/macOS, use `cp .env.example .env`. Edit the new `.env` to match your local database credentials and these development origins:

```dotenv
APP_URL=http://localhost:8000
FRONTEND_URL=http://localhost:5173
SANCTUM_STATEFUL_DOMAINS=localhost:5173,localhost:8000
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=kanbanflow
DB_USERNAME=your_local_database_user
DB_PASSWORD=your_local_database_password
```

The example file uses local `root` credentials with an empty password; adjust them for your installation. Keep actual credentials out of Git.

Generate the key once for this new installation and create the schema:

```bash
php artisan key:generate
php artisan migrate
php artisan serve --host=localhost --port=8000
```

Leave this terminal running. The example configuration uses database-backed sessions, cache, and queues, so migrations and database access are required for normal application use.

### 3. Configure and start the frontend

Open a second terminal at the repository root:

```bash
cd frontend
npm ci
```

Copy its example configuration in PowerShell:

```powershell
Copy-Item .env.example .env
```

On Linux/macOS, use `cp .env.example .env`. Confirm the frontend setting:

```dotenv
VITE_API_URL=http://localhost:8000
```

Start the interface:

```bash
npm run dev -- --host localhost --port 5173 --strictPort
```

Open [the local demo](http://localhost:5173). Both terminals and MySQL must remain running.

### 4. Create an account and explore

Choose **Register** and create your own account. Then create a workspace, a project, a board, columns, and tasks. Try assigning a task, moving it between columns, setting a WIP limit, adding a comment, and switching appearance modes.

There is no universal demo username/password created by the installation steps. Existing installations retain their own accounts. Running the database seeder is not required for this walkthrough, and the interface currently has no password-recovery flow.

### Troubleshooting

| Symptom | Check |
| --- | --- |
| Frontend cannot reach the API | Keep the backend terminal running; confirm `VITE_API_URL` and restart Vite after editing it. |
| Login/session or CSRF failures | Use `localhost` consistently; check frontend/backend origins and Sanctum stateful domains. Inspect the failed request before changing credentials. |
| Database/session/cache errors | Start MySQL, verify database credentials, and run pending migrations. |
| Port already in use | Stop the conflicting service or update the affected ports and origin configuration together. |
| Configuration change appears ignored | Run `php artisan optimize:clear` from `backend` and restart affected development servers. |
| Build/dependency installation fails | Check PHP/Node versions and lockfile requirements against the dependency baseline. |

Do not use `php artisan migrate:fresh` to troubleshoot an existing database: it drops tables and their data.

## Verification

Run backend checks from `backend`:

```bash
php artisan test
```

Run frontend checks from `frontend`:

```bash
npm run lint
npm test
npm run build
```

`npm run preview` serves a built frontend for local inspection; it still needs the API and compatible authentication configuration. It is not a production deployment procedure.

The [CI workflow](../../../../.github/workflows/ci.yml) configures backend tests on PHP 8.4 and frontend lint, session regression tests, and build on Node.js 24 for pushes and pull requests targeting `main`. Check [GitHub Actions](https://github.com/Farhad-V/Web-KanbanFlow/actions) for results tied to the relevant commit.

Backend SQLite tests do not establish MySQL locking or contention behavior. Frontend lint/build do not verify browser journeys or accessibility; `npm test` covers the protected-route session boundary with controlled query outcomes, rather than complete browser journeys. Use the [manual acceptance checklist](../../06-Testing/Reference/manual-acceptance-checklist.md), [automated test inventory](../../06-Testing/Reference/automated-test-inventory.md), and [verification record template](../../06-Testing/Reference/verification-record-template.md) to record actual results and limitations.


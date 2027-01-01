# Technology inventory and engineering rationale

This concise companion records the implemented stack and practical consequences. Where the original selection rationale is not recorded, it is identified below as a **current engineering interpretation**, not a historical ADR. The [decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md) retains authority for recorded choices; [design tradeoffs](design-decisions-and-tradeoffs.md) retain their limitations.

## Implemented and configured stack

| Area | Technologies and role | Source evidence |
| --- | --- | --- |
| API / persistence | PHP, Laravel 13, Sanctum, Eloquent ORM, migrations, relational SQL/MySQL, HTTP JSON REST API; SQLite for backend tests | [Composer manifest](../../../../backend/composer.json), [API routes](../../../../backend/routes/api.php), [local configuration](../../../../backend/.env.example), [PHPUnit config](../../../../backend/phpunit.xml) |
| Client | React 19/React DOM, TypeScript, HTML/CSS, Tailwind CSS, Vite + React/Tailwind plugins, React Router | [npm manifest](../../../../frontend/package.json), [app entry](../../../../frontend/src/main.tsx), [Vite config](../../../../frontend/vite.config.ts) |
| Client data / forms | Axios (credentials + XSRF), TanStack Query (server-state reads/mutations), React Hook Form, Hookform resolver and Zod (client validation) | [API client](../../../../frontend/src/api/client.ts), [login form](../../../../frontend/src/pages/LoginPage.tsx), [app entry](../../../../frontend/src/main.tsx) |
| Board interaction | dnd-kit core/sortable/utilities, React task state and server-validated movement | [Task list](../../../../frontend/src/features/tasks/components/TaskList.tsx), [task controller](../../../../backend/app/Http/Controllers/Api/TaskController.php), [interaction design](editor-interaction-flow.md) |
| Quality and delivery | PHPUnit, Node.js 24 and node:test, TypeScript compiler, ESLint (JS/TypeScript, React Hooks/Refresh, browser globals), Composer, npm, Git, GitHub Actions | [CI](../../../../.github/workflows/ci.yml), [frontend scripts](../../../../frontend/package.json), [ESLint config](../../../../frontend/eslint.config.js), [test inventory](../../06-Testing/Reference/automated-test-inventory.md) |
| Engineering documentation and prototype | Markdown, PlantUML with diagram PNGs; standalone HTML/CSS/JavaScript fixture; Python, Playwright and Chromium for prototype smoke checks | [Diagram guide](../../../diagram-guide.md), [prototype guide](../../../prototype/README.md), [browser verification](../../../prototype/verify.py) |

Support tooling declared in the manifests, not additional production services: Laravel Tinker, Pail, PAO, Pint, Faker, Mockery and Collision; backend Vite/Laravel Vite plugin, Tailwind and concurrently. Type definitions and framework Composer plugins are development dependencies. The [dependency baseline](../../05-Implementation/Reference/dependency-baseline.md) and committed manifests/lockfiles give the complete package/version inventory.

## Why these choices

| Choice | Rationale and consequence | Nature / evidence |
| --- | --- | --- |
| React/TypeScript + Laravel API | Separates interactive UI from server authority; typed client interfaces clarify resource contracts without implying microservices. | Current interpretation; [architecture](system-architecture-diagram.md), [component design](component-diagram.md) |
| MySQL/Eloquent | The workspace/project/board/task hierarchy uses relationships, foreign keys and transactions; server validation protects ordering and active-task WIP. SQLite CI does not prove MySQL contention behavior. | Current interpretation; [ERD](data-model-and-erd.md), [tradeoffs](design-decisions-and-tradeoffs.md) |
| Sanctum sessions + policies | Cookie/XSRF SPA authentication identifies the actor; endpoint authorization and nested ancestry enforce resource access. Owner-only membership closes indirect role escalation, while managers retain project/board management. | Session choice: current interpretation; owner policy: recorded [DEC-003](../../01-Project-Planning/Reference/Project-Management/decision-register.md#dec-003--manager-membership-policy). [Auth design](authentication-and-authorization.md) |
| TanStack Query, dnd-kit, React Hook Form/Zod | Query refresh separates client feedback from persisted state; drag/drop handles interaction while Laravel accepts or rejects moves; schema-backed forms give earlier feedback without replacing server validation. | Current interpretation; [tradeoffs](design-decisions-and-tradeoffs.md), [editor flow](editor-interaction-flow.md) |
| Tailwind and browser-local themes | Shared styling supports consistent view states; local Light/Dark/System preference synchronizes between tabs, not accounts. | Styling benefit: current interpretation; theme scope: recorded [DEC-002](../../01-Project-Planning/Reference/Project-Management/decision-register.md#dec-002--themes-and-preference-storage) |
| GitHub Actions, PHPUnit and frontend checks | Repeatable regression checks, lint and build provide commit-specific evidence. They are not production deployment, full browser acceptance or a security audit. | Current interpretation; [test strategy](../../06-Testing/Reference/test-strategy.md), [CI](../../../../.github/workflows/ci.yml) |

No claim of deployed Docker/Redis/cloud services, microservices, real-time streaming, attachment/export endpoints or cross-device preferences follows from configuration and design material.

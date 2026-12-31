# KanbanFlow

[![Interactive KanbanFlow board preview](docs/visual-preview/screenshots/board-light.jpg)](docs/visual-preview/README.md)

![Technology skills: PHP, Laravel, Sanctum, MySQL, REST API, PHPUnit, React, TypeScript, Tailwind CSS, TanStack Query, dnd-kit, GitHub Actions](docs/visual-preview/technology-skills.svg)

*Browser-only prototype using illustrative data, not a deployed application.*

[Interactive prototype](docs/visual-preview/README.md) · [Design system](docs/visual-preview/screenshots/design-system.jpg) · [Workspace overview](docs/visual-preview/screenshots/workspace.jpg) · [Dark mode](docs/visual-preview/screenshots/board-dark.jpg) · [Mobile](docs/visual-preview/screenshots/board-mobile.jpg)

KanbanFlow is a full-stack collaboration application for managing projects and tracking work through configurable Kanban boards.

## Features

- Workspace membership, role-based access and private boards.
- Projects, ordered columns and drag-and-drop tasks.
- Task priorities, assignments, due dates, comments and completion.
- Active-task WIP limits; completed tasks do not consume capacity.
- Assignment notifications, activity feeds and workspace analytics.
- Responsive interface with light, dark and system themes.

## Architecture

- **Backend:** PHP, Laravel 13, Sanctum, REST API, Eloquent, MySQL.
- **Frontend:** React 19, TypeScript, React Router, Vite, Tailwind CSS, Axios, TanStack Query, dnd-kit, React Hook Form and Zod.
- **Quality:** PHPUnit, SQLite, Node.js test runner, ESLint, GitHub Actions; Playwright/Chromium for prototype smoke checks.

### System architecture

[![System architecture: React browser, Laravel API and MySQL persistence with request and response boundaries](docs/visual-preview/architecture-system-dark.svg)](docs/SDLC/04-design/system-architecture-diagram.md)

### Software architecture

[![Software architecture: React feature components, query state, Laravel controllers, policies, Eloquent and side effects](docs/visual-preview/architecture-software-dark.svg)](docs/SDLC/04-design/component-diagram.md)

### Task workflow and data integrity

[![Task movement: authorize, lock and recheck, apply WIP, then persist or recover from rejection](docs/visual-preview/architecture-workflow-dark.svg)](docs/SDLC/03-analysis/data-flow-diagram.md)

[ERD](docs/SDLC/04-design/data-model-and-erd.md) · [API contracts](docs/SDLC/04-design/route-and-request-contracts.md) · [Task controller](backend/app/Http/Controllers/Api/TaskController.php) · [Client movement recovery](frontend/src/features/columns/components/ColumnList.tsx)

## Key decisions

- Laravel owns validation and authorization; React presents responsive task interactions.
- MySQL relationships and server transactions support ordering and WIP rules.
- Sanctum and owner-only membership protect resource boundaries; TanStack Query refreshes server state.

[Technology inventory and rationale](docs/SDLC/04-design/technology-choices.md) distinguishes current engineering interpretation from recorded decisions.

## Verification

[GitHub Actions, 30 December 2026](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/52856771751): **164 backend tests, 473 assertions, 10 frontend session regression tests, lint and build passed.** Backend CI uses SQLite; MySQL contention and production deployment are not established by these checks.

## Run the local demo

[Setup and troubleshooting](docs/local-setup.md) for the actual Laravel/React application. For an offline walkthrough, open `docs/visual-preview/index.html` in a browser after cloning the repository.

## Engineering documentation

- [SDLC deliverables](docs/SDLC/DELIVERABLES.md) · [SDLC and requirements](docs/SDLC/README.md) · [STLC and test evidence](docs/SDLC/06-testing/README.md)
- [Design system and prototype verification](docs/visual-preview/README.md) · [Implementation status and limitations](docs/SDLC/05-implementation/implementation-status.md)
- [Documentation index](docs/README.md) · [Release history](docs/Releases/README.md) · [Changelog](CHANGELOG.md)

## License

Project-owned software and documentation are licensed under the [MIT License](LICENSE). Copyright (c) 2026 Farhad Valizadegan. Third-party notices and earlier distribution terms are preserved; see [notices](THIRD_PARTY_NOTICES.md).

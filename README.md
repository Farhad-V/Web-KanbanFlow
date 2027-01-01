# KanbanFlow

## Interactive Prototype

| Sign in · sample roles | Delivery board · populated workspace |
| --- | --- |
| [![KanbanFlow sign-in with four sample roles](docs/visual-preview/screenshots/login.jpg)](https://farhad-v.github.io/Web-KanbanFlow/) | [![KanbanFlow delivery board with sample tasks, WIP and columns](docs/visual-preview/screenshots/board-light.jpg)](docs/visual-preview/screenshots/board-light.jpg) |

![Technology skills: PHP, Laravel, Sanctum, MySQL, REST API, PHPUnit, React, TypeScript, Tailwind CSS, TanStack Query, dnd-kit, GitHub Actions](docs/visual-preview/technology-skills.svg)

*Browser-only prototype using illustrative data, not a deployed application.*

**[Open the live interactive prototype](https://farhad-v.github.io/Web-KanbanFlow/)** · [Prototype guide](docs/visual-preview/README.md) · [Design system](docs/visual-preview/screenshots/design-system.jpg) · [Workspace overview](docs/visual-preview/screenshots/workspace.jpg) · [Dark mode](docs/visual-preview/screenshots/board-dark.jpg) · [Mobile](docs/visual-preview/screenshots/board-mobile.jpg)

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

### UML Deployment diagram

[![UML Deployment: local browser, Vite, PHP and MySQL execution environments and artifacts](docs/visual-preview/uml-deployment.svg)](docs/visual-preview/uml-deployment.svg)

[PlantUML source](docs/visual-preview/uml-deployment.puml) · [Local topology and evidence](docs/local-setup.md)

### UML Component diagram

[![UML Component: React and Laravel components, dependencies and API interface](docs/visual-preview/uml-component.svg)](docs/visual-preview/uml-component.svg)

[PlantUML source](docs/visual-preview/uml-component.puml) · [Component design](docs/SDLC/04-design/component-diagram.md)

### UML Sequence diagram — move task

[![UML Sequence: lifelines, authentication, move transaction, WIP and error recovery alternatives](docs/visual-preview/uml-sequence.svg)](docs/visual-preview/uml-sequence.svg)

[PlantUML source](docs/visual-preview/uml-sequence.puml) · [Task movement source](backend/app/Http/Controllers/Api/TaskController.php) · [Client recovery](frontend/src/features/columns/components/ColumnList.tsx)

[ERD](docs/SDLC/04-design/data-model-and-erd.md) · [API contracts](docs/SDLC/04-design/route-and-request-contracts.md) · [Earlier system overview](docs/visual-preview/architecture-system-dark.svg)

## Key decisions

- Laravel owns validation and authorization; React presents responsive task interactions.
- MySQL relationships and server transactions support ordering and WIP rules.
- Sanctum and owner-only membership protect resource boundaries; TanStack Query refreshes server state.

[Technology inventory and rationale](docs/SDLC/04-design/technology-choices.md) distinguishes current engineering interpretation from recorded decisions.

## Verification

[Exact candidate evidence, 31 December 2026](docs/Releases/candidates/469791aa9689.md): **164 SQLite backend tests, 473 assertions; 13 frontend session tests; lint and TypeScript/Vite build; protected browser journeys; six isolated MySQL contention schedules; 19 restored tables; documentation checks.** These observations apply to the recorded candidate and isolated environments, not production capacity or a deployed service. See the [interactive prototype verification](docs/visual-preview/README.md#verification-command) separately.

## Run the local demo

[Setup and troubleshooting](docs/local-setup.md) for the actual Laravel/React application. For a synthetic walkthrough, [open the static preview](https://farhad-v.github.io/Web-KanbanFlow/) or open `docs/visual-preview/index.html` locally after cloning. Choose a sample account; no real authentication, backend or database is used.

## Engineering documentation

- [SDLC deliverables](docs/SDLC/DELIVERABLES.md) · [SDLC and requirements](docs/SDLC/README.md) · [STLC and test evidence](docs/SDLC/06-testing/README.md)
- [Design system and prototype verification](docs/visual-preview/README.md) · [Implementation status and limitations](docs/SDLC/05-implementation/implementation-status.md)
- [Documentation index](docs/README.md) · [Release history](docs/Releases/README.md) · [Changelog](CHANGELOG.md)

## License

Project-owned software and documentation are licensed under the [MIT License](LICENSE). Copyright (c) 2026 Farhad Valizadegan. Third-party notices and earlier distribution terms are preserved; see [notices](THIRD_PARTY_NOTICES.md).

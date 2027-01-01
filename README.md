# KanbanFlow

## Interactive Prototype / Demo

**[Open the live Interactive Prototype / Demo](https://farhad-v.github.io/Web-KanbanFlow/)**

[![Clickable KanbanFlow delivery-board preview showing realistic sample tasks, WIP and columns](docs/prototype/screenshots/board-light.jpg)](https://farhad-v.github.io/Web-KanbanFlow/)

Click the preview or the link above to open the main interactive prototype. Choose a sample account on the sign-in screen and select **Sign in**.

*Browser-only prototype using illustrative data, not a deployed application.*

[Prototype guide](docs/prototype/README.md) · [Sign-in screenshot](docs/prototype/screenshots/login.jpg) · [Workspace overview](docs/prototype/screenshots/workspace.jpg) · [Dark mode](docs/prototype/screenshots/board-dark.jpg) · [Mobile](docs/prototype/screenshots/board-mobile.jpg) · [Design system](docs/prototype/screenshots/design-system.jpg)

![Technology skills: PHP, Laravel, Sanctum, MySQL, REST API, PHPUnit, React, TypeScript, Tailwind CSS, TanStack Query, dnd-kit, GitHub Actions](docs/prototype/technology-skills.svg)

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

[View UML Deployment: local browser, Vite, PHP and MySQL execution environments and artifacts](docs/SDLC/04-System-Design/Diagrams/uml-deployment.svg) · [Inline figure in numbered deliverable](docs/SDLC/04-System-Design/01-%28HLD%29-High-Level-Design.md)

[PlantUML source](docs/SDLC/04-System-Design/Diagrams/uml-deployment.puml) · [Local topology and evidence](docs/SDLC/07-Deployment-Release/Reference/local-setup.md)

### UML Component diagram

[View UML Component: React and Laravel components, dependencies and API interface](docs/SDLC/04-System-Design/Diagrams/uml-component.svg) · [Inline figure in numbered deliverable](docs/SDLC/04-System-Design/01-%28HLD%29-High-Level-Design.md)

[PlantUML source](docs/SDLC/04-System-Design/Diagrams/uml-component.puml) · [Component design](docs/SDLC/04-System-Design/Reference/component-diagram.md)

### UML Sequence diagram — move task

[View UML Sequence: lifelines, authentication, move transaction, WIP and error recovery alternatives](docs/SDLC/04-System-Design/Diagrams/uml-sequence.svg) · [Inline figure in numbered deliverable](docs/SDLC/04-System-Design/02-%28LLD%29-Low-Level-Design.md)

[PlantUML source](docs/SDLC/04-System-Design/Diagrams/uml-sequence.puml) · [Task movement source](backend/app/Http/Controllers/Api/TaskController.php) · [Client recovery](frontend/src/features/columns/components/ColumnList.tsx)

[ERD](docs/SDLC/04-System-Design/Reference/data-model-and-erd.md) · [API contracts](docs/SDLC/04-System-Design/Reference/route-and-request-contracts.md) · [Earlier system overview](docs/SDLC/04-System-Design/Diagrams/architecture-system-dark.svg)

## Key decisions

- Laravel owns validation and authorization; React presents responsive task interactions.
- MySQL relationships and server transactions support ordering and WIP rules.
- Sanctum and owner-only membership protect resource boundaries; TanStack Query refreshes server state.

[Technology inventory and rationale](docs/SDLC/04-System-Design/Reference/technology-choices.md) distinguishes current engineering interpretation from recorded decisions.

## Verification

[Exact candidate evidence, 31 December 2026](docs/SDLC/07-Deployment-Release/Release-History/candidates/469791aa9689.md): **164 SQLite backend tests, 473 assertions; 13 frontend session tests; lint and TypeScript/Vite build; protected browser journeys; six isolated MySQL contention schedules; 19 restored tables; documentation checks.** These observations apply to the recorded candidate and isolated environments, not production capacity or a deployed service. See the [interactive prototype verification](docs/prototype/README.md#verification-command) separately.

## Run the local demo

[Setup and troubleshooting](docs/SDLC/07-Deployment-Release/Reference/local-setup.md) for the actual Laravel/React application. For a synthetic walkthrough, [open the static preview](https://farhad-v.github.io/Web-KanbanFlow/) or open `docs/prototype/index.html` locally after cloning. Choose a sample account; no real authentication, backend or database is used.

## Engineering documentation

- [SDLC deliverables](docs/SDLC/DELIVERABLES.md) · [SDLC and requirements](docs/SDLC/README.md) · [STLC and test evidence](docs/SDLC/06-Testing/README.md)
- [Design system and prototype verification](docs/prototype/README.md) · [Implementation status and limitations](docs/SDLC/05-Implementation/Reference/implementation-status.md)
- [Documentation index](docs/README.md) · [Release history](docs/SDLC/07-Deployment-Release/Release-History/README.md) · [Changelog](CHANGELOG.md)

## License

Project-owned software and documentation are licensed under the [MIT License](LICENSE). Copyright (c) 2026 Farhad Valizadegan. Third-party notices and earlier distribution terms are preserved; see [notices](THIRD_PARTY_NOTICES.md).

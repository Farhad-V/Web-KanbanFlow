# KanbanFlow Interactive Prototype / Demo

**[Open the live Interactive Prototype / Demo](https://farhad-v.github.io/Web-KanbanFlow/)**

[![Clickable populated KanbanFlow delivery-board preview](screenshots/board-light.jpg)](https://farhad-v.github.io/Web-KanbanFlow/)

Click the preview or link to launch the main prototype. Select a fictional sample account and click **Sign in**.

A source-grounded, self-contained interactive prototype of the KanbanFlow workflow. It follows the real application's Home → Sign in/Register → Dashboard → Workspace → Project → Board structure and the material/light/dark design system in [DESIGN.md](../../DESIGN.md). The preview is separate from application code. It uses fictional records with the portfolio author's name only as a **sample owner label**, and generated fictional portraits reused from the portfolio demonstration artwork. The portraits are not depictions of the named people.

For offline use, open [index.html](index.html) after cloning. The local version works offline without dependencies, no build, no account, no backend or database. All changes—including sign-in and registration—use in-memory fixtures, reset on reload, and never reach a server. Never enter real credentials.

## Guided walkthrough

| Sample account | Email | Workspace role |
| --- | --- | --- |
| Farhad | owner@example.test | Owner |
| Jamie | manager@example.test | Manager |
| Sam | member@example.test | Member |
| Nina | viewer@example.test | Viewer |

Password for all four fictional accounts: **demo-only**. Choose a sample account to populate the form, then **Sign in**.

1. Open a workspace, then a project, then a board. Search resources and see empty states. Owners can create/edit/delete workspaces and manage members; managers may maintain projects and boards without membership administration.
2. Open **Delivery board**. Try dragging a card, choosing a destination from **Move to…**, ordering cards/columns, and creating/editing/deleting resources. A move into a full active-task WIP lane is rejected; completion frees capacity, completed tasks bypass active WIP and reopening checks capacity.
3. Open task comments, add/edit/delete a fixture discussion, and explore dashboard assignment notifications (mark read, mark all read, delete).
4. Sign out and choose manager, member or viewer; private **Release readiness** is limited to visible permitted roles. Direct inaccessible demo routes give safe feedback. Owner-only membership controls and owner/manager board controls are represented separately.
5. Register a new fictional .test sample account to see an empty workspace, then create a workspace. The sample password is fixed; real credentials are not accepted or stored.
6. Switch **Appearance** between Light, Dark and System. Open **Design system** to inspect live swatches. **Reset demo** restores all starting records and signs out.

This preview illustrates actual route and role boundaries, but its JavaScript is not a security implementation. It does not emulate real CSRF/session cookies, backend persistence, asynchronous request failures, database concurrency, cross-tab collaboration, account recovery, or full production validation. The actual application's browser and MySQL verification remain separate.

## Rendered prototype

These are screenshots of the interactive static fixture, not a deployed application or live account.

[![Fixture sign-in with four sample roles](screenshots/login.jpg)](https://farhad-v.github.io/Web-KanbanFlow/)

*Select the preview to open the same main live prototype.*

Individual screenshot files: [Dashboard](screenshots/dashboard.jpg) · [Board, light](screenshots/board-light.jpg) · [Board, dark](screenshots/board-dark.jpg) · [Workspace analytics and membership](screenshots/workspace.jpg) · [Mobile board](screenshots/board-mobile.jpg) · [Design system](screenshots/design-system.jpg).

## Design system

The current app uses a skeuomorphic workbench: neutral desk texture behind raised paper cards; machined neutral chrome and a blue enamel action; recessed lanes/fields; a small semantic palette. The visual preview derives the selected final token values from [frontend/src/index.css](../../frontend/src/index.css), which is the authority for the application; [DESIGN.md](../../DESIGN.md) describes the product direction.

| Semantic role | Light | Dark | Intended use |
| --- | --- | --- | --- |
| Canvas | `#e5e9ec` | `#17212d` | Workbench |
| Surface | `#fffdf8` | `#2a3746` | Stable content |
| Heading | `#202f40` | `#f4f6f9` | Titles / action context |
| Body text | `#384a5d` | `#d8e1eb` | Reading |
| Muted | `#55687a` | `#aebed0` | Metadata |
| Accent | `#2359d6` | `#3471ed` | Selection / primary action |
| Enamel gradient | `#377eea → #184aa9` | `#438aef → #2256b6` | Raised primary control |
| Paper gradient | `#fffefa → #f5f1e9` | `#354456 → #293748` | Task and resource cards |
| Tray | `#dfe5e9` | `#1c2938` | Recessed workflow column |
| Mint / success | `#10735d` | `#82e2c5` | Completion / positive state |
| Violet | `#7050b0` | `#c5b0fa` | Workflow orientation |
| Amber / warning | `#925011` | `#f4cf88` | High priority / capacity |
| Rose / danger | `#ad2946` | `#ffafc0` | Urgent / invalid state |

- Type: application stack Inter, Segoe UI, system sans; readable body and metadata, restrained heading hierarchy. Prototype uses the same stack.
- Components: native text/select controls, visible keyboard focus, active/disabled/hover states, labeled priority and completion; lanes use color for orientation, never to carry meaning alone.
- Material: paper contours use small corner radii; chrome and primary controls use consistent bevel/light from above; solid text surfaces maintain legibility.
- Responsive layout: the board track may scroll horizontally without page overflow; other content reflows. Reduced-motion mode disables prototype animation and transitions.
- Theme tokens in [tokens.css](tokens.css) are a documented subset of the application palette, not a second production theme. Preview controls deliberately shade the brighter enamel stop to improve white-label contrast without changing source palette values.

## Scope, SDLC and STLC trace

| Lifecycle stage | Evidence / handoff |
| --- | --- |
| [Planning](../SDLC/01-Project-Planning/README.md) | Visual portfolio walkthrough only; no scope expansion of the application. |
| [Requirements](../SDLC/02-Requirements-Engineering/Reference/functional-requirements.md) | FR-01–FR-14: public entry, registration and sample sessions, hierarchy, role/visibility boundaries, WIP/task movement, comments, notifications, scoped local summaries, resource discovery and appearance. |
| [Analysis](../SDLC/03-System-Analysis/Reference/business-rules-catalog.md) | Active-only WIP rule; distinguish illustrative UI from authoritative membership/resource policy. |
| [Design](../SDLC/04-System-Design/Reference/ui-and-accessibility-design.md) | Product tokens, existing navigation, priority labels, keyboard/recovery and responsive patterns. |
| [Implementation](../SDLC/05-Implementation/README.md) | Standalone HTML, CSS and JavaScript. No changes to the Laravel API, MySQL schema, React application routes or permissions. |
| [Testing](../SDLC/06-Testing/README.md) | Browser smoke scenarios in [verify.py](verify.py); test implementation and observed result recorded separately. |
| [Deployment](../SDLC/07-Deployment-Release/README.md) | Static GitHub Pages and local opening; no production API or runtime deployment. |
| [Maintenance](../SDLC/08-Maintenance-Evolution/README.md) | Update the fixture, linked images and selected tokens when source journeys/design change; rerun verification before replacing screenshots. |

STLC flow: analyze selected acceptance criteria, plan fixture scenarios, execute isolated browser checks, record defects/rechecks, and retain the evidence/limitations here. The current [automated test inventory](../SDLC/06-Testing/Reference/automated-test-inventory.md) and [manual acceptance checklist](../SDLC/06-Testing/Reference/manual-acceptance-checklist.md) remain authoritative for broader application tests. A passing prototype check never certifies live permissions, real MySQL behavior, backend persistence or complete accessibility.

## Verification command

Use an existing Playwright Chromium install, or install Playwright separately in an isolated Python environment. Run from repository root:

```bash
python docs/prototype/verify.py
# To reproduce the visual assets after reviewing a source change:
python docs/prototype/verify.py --screenshots
```

Set `CHROMIUM_PATH` if using a compatible preinstalled Chromium executable. Browser smoke coverage is intentionally distinct from the existing frontend `npm test` session checks and application backend tests. Screenshots are visual design evidence, not proof of API behavior or accessibility certification.

### Observed result (30 December 2026)

- Chromium 158.0.8127.0 (Playwright): all smoke assertions passed, including hierarchy navigation, search/empty state, active-only WIP move/reopen rejection, completed-task movement, editor/add/reset, pointer drag, board view and theme switching, 390/320 px layout, and no browser page errors or external requests. Screenshots were regenerated from the passing fixture and visually inspected.
- Checked all 82 prototype theme declarations against the application CSS cascade and new relative documentation/image links against the checkout; passed.
- Existing frontend at the baseline `274fccf`: `npm ci`, `npm run lint`, `npm test` (10/10 session regressions), `npm run build` passed. No application source was altered. Backend tests were not run in this isolated environment because PHP and Composer were unavailable.

- Static visual lint identified the bright enamel gradient as a white-label contrast risk; the preview uses a darker mix. Inter and the workbench texture are retained intentionally because they are part of the existing design. This is not a comprehensive WCAG audit.

### Expanded fixture verification (1 January 2027)

- Chromium 158.0.8127.0 (Playwright): all smoke assertions passed, including sign-in, registration, guest redirect/reload, owner/manager/member/viewer roles, workspace/project/board/column/task CRUD, owner-only membership updates, WIP rejection and completed-task handling, pointer and select movement/order, comments, notifications, private-board access, search and reset. Zero page errors, failed or unexpected external requests.
- Screenshots are generated from the same fixture after the passing checks; CHROMIUM_PATH may point to a compatible Chromium binary.
- The procedure tests 320 and 390 px overflow and Light/Dark/System behavior. It is not a production or accessibility certification.

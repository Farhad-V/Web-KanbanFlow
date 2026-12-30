# KanbanFlow visual preview

A source-grounded, self-contained interactive prototype of the KanbanFlow workflow. It follows the real application's `Dashboard → Workspace → Project → Board` structure and the material/light/dark design system in [DESIGN.md](../../DESIGN.md). The preview is separate from application code, uses fictional records with the portfolio author’s name only as the sample owner, and resets its in-memory state when refreshed. It never uses an authentication session, backend, database, network request, or personal account information.

## Try it locally

After cloning or downloading the repository, open [index.html](index.html) from this directory in a modern browser. It requires no build, dependencies, account, or server. GitHub displays the HTML source rather than executing it, so run the checked-out copy. This is not a hosted application.

1. Open the **Workspaces** navigation and follow the sample workspace and project to the board.
2. On the board, drag a task or select a destination from its **Move to…** field; try a lane that has reached its WIP limit. The prototype rejects the move and retains the original task location.
3. Complete an active task to free capacity. Reopen is still subject to the active-task limit. Completed tasks may move without consuming active-task capacity.
4. Open a task title to edit its fixture fields, or add a new task. Try **Detailed** and **Overview**.
5. Switch **Appearance** between Light, Dark and System. Open **Design system** to inspect live swatches, typography, controls and status examples. **Reset demo** restores the starting fixture, without changing application data.

The desktop and narrow viewport versions share one UI implementation. Navigation, pointer movement, the native select movement alternative, editing, board view and theme switching operate within the local fixture. No implementation parity is claimed for server authorization, async query state, persistence, same-column ordering, real-time collaboration, comments, notifications or analytics beyond the local examples.

## Rendered prototype

These are screenshots of this checked-in interactive prototype, not claims about a deployed instance or live account. All workflow records and other collaborators are fictional; Farhad Valizadegan is the portfolio author’s sample owner label, without contact information.

| Desktop board (Light) | Desktop board (Dark) |
| --- | --- |
| [![Overview board in light mode](screenshots/board-light.jpg)](screenshots/board-light.jpg) | [![Overview board in dark mode](screenshots/board-dark.jpg)](screenshots/board-dark.jpg) |
| [Workspace analytics and project navigation](screenshots/workspace.jpg) | [Mobile board with horizontal lane scrolling](screenshots/board-mobile.jpg) |

[Open full design-system screenshot](screenshots/design-system.jpg).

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
| [Planning](../SDLC/01-planning/README.md) | Visual portfolio walkthrough only; no scope expansion of the application. |
| [Requirements](../SDLC/02-requirements/functional-requirements.md) | FR-02, FR-04–FR-08, FR-12–FR-14: hierarchy, WIP/task movement, local analytics example, resource discovery and appearance. |
| [Analysis](../SDLC/03-analysis/business-rules-catalog.md) | Active-only WIP rule; distinguish illustrative UI from authoritative membership/resource policy. |
| [Design](../SDLC/04-design/ui-and-accessibility-design.md) | Product tokens, existing navigation, priority labels, keyboard/recovery and responsive patterns. |
| [Implementation](../SDLC/05-implementation/README.md) | Standalone HTML, CSS and JavaScript. No changes to the Laravel API, MySQL schema, React application routes or permissions. |
| [Testing](../SDLC/06-testing/README.md) | Browser smoke scenarios in [verify.py](verify.py); test implementation and observed result recorded separately. |
| [Deployment](../SDLC/07-deployment/README.md) | Repository files only; local opening, not production deployment. |
| [Maintenance](../SDLC/08-maintenance/README.md) | Update the fixture, linked images and selected tokens when source journeys/design change; rerun verification before replacing screenshots. |

STLC flow: analyze selected acceptance criteria, plan fixture scenarios, execute isolated browser checks, record defects/rechecks, and retain the evidence/limitations here. The current [automated test inventory](../SDLC/06-testing/automated-test-inventory.md) and [manual acceptance checklist](../SDLC/06-testing/manual-acceptance-checklist.md) remain authoritative for broader application tests. A passing prototype check never certifies live permissions, real MySQL behavior, backend persistence or complete accessibility.

## Verification command

Use an existing Playwright Chromium install, or install Playwright separately in an isolated Python environment. Run from repository root:

```bash
python docs/visual-preview/verify.py
# To reproduce the visual assets after reviewing a source change:
python docs/visual-preview/verify.py --screenshots
```

Set `CHROMIUM_PATH` if using a compatible preinstalled Chromium executable. Browser smoke coverage is intentionally distinct from the existing frontend `npm test` session checks and application backend tests. Screenshots are visual design evidence, not proof of API behavior or accessibility certification.

### Observed result (30 December 2026)

- Chromium 158.0.8127.0 (Playwright): all smoke assertions passed, including hierarchy navigation, search/empty state, active-only WIP move/reopen rejection, completed-task movement, editor/add/reset, pointer drag, board view and theme switching, 390/320 px layout, and no browser page errors or external requests. Screenshots were regenerated from the passing fixture and visually inspected.
- Checked all 82 prototype theme declarations against the application CSS cascade and new relative documentation/image links against the checkout; passed.
- Existing frontend at the baseline `274fccf`: `npm ci`, `npm run lint`, `npm test` (10/10 session regressions), `npm run build` passed. No application source was altered. Backend tests were not run in this isolated environment because PHP and Composer were unavailable.

- Static visual lint identified the bright enamel gradient as a white-label contrast risk; the preview uses a darker mix. Inter and the workbench texture are retained intentionally because they are part of the existing design. This is not a comprehensive WCAG audit.

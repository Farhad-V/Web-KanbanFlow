# User Interface Design (UI)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** implemented CSS, components and `DESIGN.md` at `b1e53e6374622572c3009f4534f10ee61318c069`. This specification records actual design tokens and expected presentation behavior, not a new redesign or a Figma approval.

## Visual concept and actual design tokens

KanbanFlow uses a skeuomorphic workbench: neutral textured canvas, raised paper cards, machined floating chrome, enamel blue controls and recessed workflow trays. This is the existing application's visual style. Light mode resembles a daylight desk; graphite surfaces form the dark theme. The texture stays on the canvas, not dense reading surfaces. Blue is the primary interaction color; supporting mint, violet, amber and rose provide orientation/status. Explicit borders and labels carry meaning, so shadows are decorative rather than the only affordance.

The later skeuomorphic overrides in `frontend/src/index.css` supersede the earlier canvas/material values while retaining unchanged semantic accent/status tokens. The following are effective source values for the core palette:

| Semantic token | Light | Dark | Intended role |
|---|---|---|---|
| canvas | #e5e9ec | #17212d | Desk background and global view |
| surface | #fffdf8 | #2a3746 | Paper cards and dense content |
| field | #e9edf0 | #192431 | Recessed fields |
| glass | #f1f3f4 | #2a3746 | Secondary chrome surfaces |
| glass-strong | #f8f9fa | #303e4f | Floating toolbar and navigation base |
| heading | #202f40 | #f4f6f9 | Primary titles |
| body-text | #384a5d | #d8e1eb | Reading text |
| secondary | #4c6074 | #bdcbd9 | Supporting information |
| muted | #55687a | #aebed0 | Metadata and read-only details |
| line-soft | #cdd3d9 | #425265 | Subtle division |
| line | #9daab8 | #667b91 | Input/interaction boundary |
| accent | #2359d6 | #3471ed | Primary action |
| link | #174dbd | #9dc6ff | Link and focus ring |
| mint/success | #10735d | #82e2c5 | Success/low priority |
| violet | #7050b0 | #c5b0fa | Lane orientation |
| warning | #925011 | #f4cf88 | Warning/high priority |
| danger | #ad2946 | #ffafc0 | Error/urgent priority |
| material-top → material-bottom | #ffffff → #e3e8ed | #394a5e → #253343 | Chrome bevel |
| paper-top → paper-bottom | #fffefa → #f5f1e9 | #354456 → #293748 | Card material |
| enamel-top → enamel-bottom | #377eea → #184aa9 | #438aef → #2256b6 | Primary button gradient |
| tray | #dfe5e9 | #1c2938 | Recessed Kanban lanes |

Typography uses the system sans stack (Inter, Segoe UI, system-ui fallback), 1rem body size and 1.6 line height; source CSS adjusts headings and line heights. Fields and buttons have consistent rounded bounds, focus-visible outlines and readable labels. Preserve light, dark and system theme options: ThemeProvider resolves system through matchMedia, writes `data-theme`, persists only the theme preference in `localStorage` under `kanbanflow-theme`, and tolerates storage errors. Use the existing shared SVG Icon component instead of emoji or Unicode interface icons.

[![Synthetic prototype design-system swatches and material controls, open interactive demo](../../prototype/screenshots/design-system.jpg)](https://farhad-v.github.io/Web-KanbanFlow/)

*Illustrative prototype design-system capture; the application CSS remains the authoritative token implementation.*

## Component visual contract

| Surface / component | Structural and visual requirements | Interaction states |
|---|---|---|
| AppShell and app bar | Mark, navigation, theme selector, account action, breadcrumbs; sticky chrome without covering content | Public/protected nav, current route, focus/hover, responsive wrap |
| AuthLayout and PasswordField | Form labels and raised auth card; illustrative board specimen only | Input focus, invalid, password visibility toggle, pending |
| Dashboard/workspace cards | Readable workspace/project names, subordinate descriptions, status and role | Loading skeleton, empty, filter/no result, focus-within |
| Workspace analytics | Metric panels, lists, tabular numeric summaries derived from API | Upcoming/assigned empty states, query error, data loading; no synthetic metrics in actual app |
| Membership panel | Existing users, textual roles; owner-only changes | Read-only view for other members; validation/error/confirmation |
| Kanban track and lane | Named lanes, WIP label, color orientation, recessed background and contained scrolling | Empty lane, reorder grip/hover, sortable interaction, WIP rejection state |
| Task card | Paper material, readable title, textual priority, due date, assignee and complete state | Hover, keyboard focus, dragging, updating, read/comment actions |
| Modal and notifications | Clear title, close/action labels, overlays and visible focus | Open, pending, error, cancel/Escape and restoration |
| Error/NotFound | Plain-language failure and safe retry/return action | Session unavailable, unauthorized, missing route, recoverable connection |

Metadata remains read-only where appropriate; long names wrap or truncate only when full identity remains discoverable. Sortable wrapper transforms are owned by dnd-kit; motion CSS must not overwrite those transforms and interfere with drop order. Toolbars, field outlines and lane labels remain visible in both themes and forced-colors settings. Native overlays keep actions reachable. Use state-specific text for priority and status, never color alone.

[![Synthetic KanbanFlow dark-mode board showing actual design direction, open interactive demo](../../prototype/screenshots/board-dark.jpg)](https://farhad-v.github.io/Web-KanbanFlow/)

*Fictional dark-theme fixture illustrates lane/card material and priority labels, not a deployed board.*

## Layout and motion

The source stylesheet defines responsive thresholds at 1100, 850, 700 and 420px. Auth layouts shift toward a single column; the public board specimen scales or hides nonessential detail; navigation controls simplify at narrow widths. The task board track scrolls horizontally while the viewport stays contained. High-density data should use stable clean surfaces. Avoid an outer document horizontal scrollbar due to wide lanes, long task names or oversized dialog.

Source motion variables include fast/settle/arrival timings and a spring curve. Page, card and overlay arrival is transient, not perpetual decoration. Respect reduced-motion and forced-colors rules in the stylesheet; focus-visible has a distinct 3px outline. No animation may conceal content or prevent keyboard control.

## Preview and visual review

[Open the live interactive prototype](https://farhad-v.github.io/Web-KanbanFlow/) for the approved synthetic walkthrough. [Login](../../prototype/screenshots/login.jpg), [workspace](../../prototype/screenshots/workspace.jpg), [board light](../../prototype/screenshots/board-light.jpg), [board dark](../../prototype/screenshots/board-dark.jpg), [board mobile](../../prototype/screenshots/board-mobile.jpg) and [design system](../../prototype/screenshots/design-system.jpg) capture fictional records. The root README already presents the clickable preview; this design specification embeds two distinct design-relevant captures and links the remaining individual assets instead of repeating the root preview.

A visual check should cover a full route at desktop and mobile, both palettes, system preference, full-text task data, card metadata, collection loading/empty states, modal errors, focus visibility and navigation. The source CSS and actual compiled app take precedence over a stale screenshot. Browser QA verifies selected behavior; accessibility contrast and assistive technology coverage require their own measured checks.

## Source and verification references

- [Design guide](../../../DESIGN.md) · [Actual CSS tokens](../../../frontend/src/index.css) · [Theme provider](../../../frontend/src/components/theme/ThemeProvider.tsx)
- [App shell](../../../frontend/src/components/layout/AppShell.tsx) · [Task card/list](../../../frontend/src/features/tasks/components/TaskList.tsx) · [Board lanes](../../../frontend/src/features/columns/components/ColumnList.tsx)
- [Prototype guide](../../prototype/README.md) · [UI/accessibility design](Reference/ui-and-accessibility-design.md)

**Status:** existing implemented visual system with a separate synthetic preview; no new application UI change.

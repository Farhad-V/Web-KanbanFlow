# User Experience Design (UX)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** current source `b1e53e6374622572c3009f4534f10ee61318c069`. Interaction decisions are based on the implemented React screens, design guide and historic isolated verification. No production user research or accessibility certification is claimed.

## User scenarios and navigation objectives

The principal scenario is a project owner or manager coordinating work across a workspace. A collaborator needs to find authorized work, inspect task details and comment; a viewer needs to inspect permitted board data without being misled into expecting editing permission. An unauthenticated visitor needs a clear sign-in/register entry point and useful recovery when the API is unreachable. These are engineering personas inferred from the real roles and routes, not surveyed user demographics.

| User journey | Information needed | User outcome | Error/recovery requirement |
|---|---|---|---|
| Public entry → login/register → dashboard | Identity fields, welcome description and illustrative board specimen | Valid server session leads to dashboard | Invalid credentials/validation errors visible; network outage separate from unauthenticated |
| Dashboard → workspace | Workspace name, description, ownership/membership and search | Select a permitted workspace or create work where allowed | Loading, empty, search-no-results and API failures have distinct states |
| Workspace → project | Projects, scoped analytics, member roles and activity | Find active/completed/archived work; manage as owner/manager | Read-only and owner-only membership controls reflect actual rights |
| Project → board | Board name, visibility and ordering | Open a visible board, create/reorder if allowed | Private-board and ancestry failures do not expose other data |
| Board → task | Lanes, WIP label, active/completed, priority, assignee, due date, comments | Inspect task, move/edit/complete or collaborate as authorized | Invalid destination/WIP rejection shows feedback and restores authoritative state |
| Notification → task context | Current-user notice and unread status | Mark notice read, follow trusted route, remove notice | Missing/removed resource produces normal not-found state |
| Logout → public context | Account menu and confirmation where appropriate | Session cleared; protected views no longer rendered | Server logout failure reported; do not pretend logout succeeded |

## Navigation and feedback design

The route tree in `frontend/src/App.tsx` includes public `/`; guest-only `/login` and `/register`; protected `/dashboard`, `/workspaces/:workspaceId`, `/workspaces/:workspaceId/projects/:projectId` and `/workspaces/:workspaceId/projects/:projectId/boards/:boardId`. Breadcrumbs reflect the current hierarchy. The shared app shell provides theme selection, navigation and landmarks; a not-found page handles unknown URLs. Lazy screen loading has a visible route fallback.

GuestRoute and ProtectedRoute query `/api/user`; loading is a named state, a genuine 401 selects the login or guest screen, while connection/server failures display an error and retry rather than redirecting to login and implying expired credentials. A valid session visiting guest routes navigates to dashboard. Client query state should not retain another account's records after session changes. This is a usability/security boundary: UI session state complements, but never substitutes for server middleware.

![Current browser site map and access boundaries](Diagrams/site-map.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Diagrams/site-map.puml).

## Board interaction and accessibility

A Kanban lane is a named workflow stage with its own order, optional WIP limit and tasks. A card displays textual priority, assignment, due date, and completion. Lane color helps orientation but is not a workflow rule. Blue/violet/mint/amber repeat independently of lane names. Completion is explicit rather than encoded by color alone. Client state may be optimistic during a reorder; when the API rejects a move, display the reason (e.g. active WIP limit) and reconcile the visible order with the server.

The board is horizontally scrollable within the board track; the page should not develop uncontrolled horizontal overflow. The task drag handle uses dnd-kit's pointer/keyboard sensor setup; keyboard controls and non-drag editing controls allow users to act without a precise mouse drag. Disabled management controls correspond to current workspace permissions. Modal form labels, validation field feedback, loading controls, meaningful accessible names and close behavior help users recover. Native dialog and focus restoration are part of the interaction design. Preserve skip navigation and keyboard focus rings; do not disable them to improve appearance.

| Feedback state | Presentation and next step |
|---|---|
| Loading / mutation pending | Status or disabled submit/action while the request is pending; avoid duplicate request |
| Empty list | Explain there is no data and offer allowed creation path; no fake cards in actual application |
| Filter without matches | Separate from initially empty collection; allow clearing search |
| Invalid input | Field validation text and correction, no generic “successful” state |
| Unauthorized/not found | Deny access, retain safe return navigation; never render unauthorized resource data |
| WIP conflict or stale move | Human-readable reason, restore/refetch board, retry only after viewing current state |
| Connection failure | Retry current query or return to valid prior context; distinguish from an expired session |
| Modal close | Restore appropriate focus to initiating control where possible; preserve cancel interaction |

![Form editing and submission interaction](Diagrams/editor-interaction-flow.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](Diagrams/editor-interaction-flow.puml).

## Responsive and motion behavior

At desktop, hierarchy navigation, toolbars and lanes have enough room for consistent reading and task movement. At narrower widths, use wrapping breadcrumb/header controls, single-column auth layouts and a contained horizontal board track. Source CSS breakpoints include 1100, 850, 700 and 420 pixels; these are layout change thresholds, not a claim that every device is tested. Reduced motion disables animation and smooth scrolling under the user's preference; forced-colors handling and explicit boundaries retain visible interaction affordances.

The phase acceptance criteria are functional navigation, correct permission-specific view, keyboard operability of essential interactions, visible focus, modal escape/cancel behavior, no unintended page overflow, legible labels at narrow sizes and error recovery. Validate light and dark plus system preference, loading, direct link, board creation and movement, denied private access, and logout using actual application journeys rather than only screenshot inspection.

## Prototype journey and evidence

[Open the live Interactive Prototype](https://farhad-v.github.io/Web-KanbanFlow/) for the illustrated journey. Choose a sample account; the preview uses fictional data only and cannot establish actual session, persistence, authorization or browser-to-API operation. [Prototype guide](../../prototype/README.md) explains how to open locally and its verification scope. A matching UI should be judged against the live React implementation and historical browser tests separately.

The 31 December candidate records isolated protected browser journeys and keyboard access. That evidence is linked below and tied to exact source SHA `469791aa968950b371beab483c5943efded566a6`; it is not a complete WCAG audit, user study, or production performance test. Re-run applicable journeys when routes, permissions, styles, or focus behavior change.

## Source and verification references

- [UI design](Reference/Evidence-Summaries/03-UX/UI-DESIGN.md) · [Accessibility design](Reference/ui-and-accessibility-design.md) · [Core journeys](Reference/User-Guide/core-journeys.md)
- [Application routes](../../../frontend/src/App.tsx) · [Protected route](../../../frontend/src/components/auth/ProtectedRoute.tsx) · [Guest route](../../../frontend/src/components/auth/GuestRoute.tsx)
- [Board interaction](../../../frontend/src/features/columns/components/ColumnList.tsx) · [Dialog](../../../frontend/src/components/ui/Modal.tsx) · [Browser QA](../../../frontend/browser-qa/)
- [Exact historical candidate](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** implemented interaction design, with separate browser/prototype evidence and explicitly limited accessibility claims.

# KanbanFlow Site Map

## Scope and design

The application has home `/`, guest `/login` and `/register`, protected `/dashboard`, workspace `/workspaces/:workspaceId`, project `/workspaces/:workspaceId/projects/:projectId`, and board `/workspaces/:workspaceId/projects/:projectId/boards/:boardId` routes. A catch-all shows the not-found page.

Workspace/project/board pages provide the resource hierarchy; task interactions are not evidence of a dedicated task URL. ProtectedRoute and GuestRoute govern frontend navigation, while backend checks enforce resource access.

Review direct navigation, invalid identifiers, session expiry, back links, breadcrumbs, loading, and not-found behavior. Public share, profile/password, résumé, and export pages are not established in the inspected route set.

## Route inventory

`frontend/src/App.tsx` is the route source; `main.tsx` composes BrowserRouter and providers. Paths below are browser navigation paths, not backend API endpoints.

| Path | Page/component | Access/navigation boundary |
| --- | --- | --- |
| `/` | HomePage | Public entry; shell shows sign-in/get-started navigation |
| `/login` | LoginPage | GuestRoute resolves session before showing guest form |
| `/register` | RegisterPage | GuestRoute resolves session before showing guest form |
| `/dashboard` | DashboardPage | ProtectedRoute; workspace overview/entry |
| `/workspaces/:workspaceId` | WorkspacePage | ProtectedRoute; workspace context and project journey |
| `/workspaces/:workspaceId/projects/:projectId` | ProjectPage | ProtectedRoute; project context and board journey |
| `/workspaces/:workspaceId/projects/:projectId/boards/:boardId` | BoardPage | ProtectedRoute; board, columns, and task interactions |
| `*` | NotFoundPage | Unmatched browser route; action links to dashboard |

Tasks, comments, membership, analytics, and notifications have feature/API interactions without necessarily having standalone pages. No task/comment/profile/password/download/PDF/share/resume URL is established by this route set.

## Navigation hierarchy and shared shell

The main resource journey follows dashboard → workspace → project → board. The shell offers Workspaces navigation on non-public paths and a brand link to dashboard; on home/login/register it offers sign-in/get-started and a brand link to home.

`AppShell.tsx` derives workspace/project breadcrumb context from path segments and numeric identifier checks. Breadcrumbs link back to dashboard, workspace, and project where applicable and mark current context. These labels are generic resource labels, not proof that the selected resource exists or access is permitted.

The shell sets document titles from route context, includes a skip-to-content link, and provides Light/Dark/System selection. Page content is composed under the shell with lazy-route Suspense and the error boundary. Review actual page back links separately; browser history, breadcrumbs, and page actions have different destinations.

## Session and resource states

| Situation | Current source behavior / review requirement |
| --- | --- |
| Protected page session pending | ProtectedRoute shows loading before rendering its Outlet |
| Protected session query fails | Redirects to login for any query error, including possible connection/server failure |
| Guest page with valid session | GuestRoute redirects to dashboard |
| Guest session lookup returns Axios 401 | GuestRoute renders login/register content |
| Other guest lookup failure | Connection error state with retry; not silently assumed logged out |
| Page data unavailable or denied | Review actual page/feature query behavior; frontend route match is not proof of a valid resource |
| Unmatched frontend path | NotFoundPage; distinct from a backend resource 404/403 |
| Lazy page or rendering failure | Suspense/error boundary behavior; no unsaved-work preservation implied |

Resource API authorization remains independent of session navigation. Current workspace membership, private-board visibility, operation authority, and matching nested identifiers must be evaluated server-side. A well-formed URL or visible breadcrumb cannot grant access.

## Direct navigation and deployment assumptions

Verify copying/opening a resource URL, refreshing a nested page, and using browser back/forward. BrowserRouter navigation needs an appropriate server fallback for frontend paths in the actual hosting configuration; source route declarations do not prove that deployed refresh works.

Distinguish frontend origin/path configuration from `VITE_API_URL`. Opening a page must not accidentally serve the backend API or duplicate its prefix. Invalid, nonnumeric, mismatched, deleted, and unauthorized resource identifiers need actual page/API evidence; AppShell's numeric checks only affect shell context.

No return-to-original-page-after-login contract is established here. Inspect actual login navigation before promising it. No public board access is implied by board visibility workspace or workspace visibility metadata.

## Interaction and accessibility review

Check landmarks, skip-link destination/focus, main navigation, breadcrumb names/current-page indication, page headings/titles, and keyboard operation. Review focus after navigation, pending/error announcements, and meaningful recovery links rather than assuming shared markup proves full accessibility.

Inspect representative home/auth/dashboard/resource pages in light/dark/system modes and narrow layouts. Read-only metadata should remain distinguishable from editable controls. Theme persistence and tab synchronization do not establish cross-device account preferences.

When adding a route, define its audience, source page, nested identifiers, navigation/back links, loading/empty/error states, and server authority. Update shell titles/breadcrumbs and request contracts as affected; do not infer a new capability from adding a site-map node.

## Acceptance matrix

| Scenario | Evidence required |
| --- | --- |
| Guest home/login/register journey | Actual entry links, session lookup outcomes, and destination behavior |
| Authenticated visitor to guest pages | Dashboard redirect and usable resource navigation |
| Direct protected URL without session | Actual loading/redirect and API denial; no private data leakage |
| Direct authorized resource URL | Correct resource/parent context, page data, breadcrumbs, and back destinations |
| Removed member/private board | Resource-specific safe denial/recovery despite route match |
| Invalid/mismatched/deleted identifiers | Actual page/API outcomes and no unrelated resource disclosure |
| Nested refresh/back/forward | Actual hosting fallback, route resolution, and correct restored context |
| Backend unavailable | ProtectedRoute and GuestRoute behavior recorded separately |
| Unknown browser URL | NotFoundPage and its dashboard action, with resulting session behavior |
| Lazy/render failure | Loading/fallback readability and actual recovery consequences |
| Keyboard/themes/narrow layout | Skip-link focus, links, breadcrumbs, headings, theme control, and feedback |
| New route, if added | Navigation, title, identifiers, API authority, and relevant documentation agree |

Use isolated accounts/resources and [verification records](../../07-Deployment-Release/Release-History/verification-template.md). Record candidate commit, browser/frontend/backend origins, actor/session state, starting path, steps, visible result, API observations, and remaining gaps. This guide documents source and criteria, not newly executed browser or deployment checks.

## Maintenance and related views

Update the map after routes, session guards, shell context, resource hierarchy, or navigation actions change. Keep unsupported future sharing, account, and artifact pages marked proposed until actually implemented and verified.

Cross-check [public access](public-access-sequence-diagram.md), [authentication](authentication-and-authorization.md), [authorization flow](authorization-decision-flow.md), [request contracts](route-and-request-contracts.md), [UI/accessibility](ui-and-accessibility-design.md), and [error handling](error-handling-design.md).

## Review and evidence

Record the candidate commit, actor, environment, affected source paths, proposed change, observed checks, and remaining questions. Link implementation and acceptance evidence; keep untested behavior explicit. This document adds no application feature or newly executed security/behavior test.

## Related guidance

- [Design catalog](../README.md)
- [Requirements](../../02-Requirements-Engineering/README.md)
- [Analysis](../../03-System-Analysis/README.md)
- [Decision register](../../01-Project-Planning/Reference/Project-Management/decision-register.md)
- [Verification record](../../07-Deployment-Release/Release-History/verification-template.md)
- [Diagram guide](../../../diagram-guide.md)

## PlantUML diagram

[View Site Map](../Diagrams/site-map.png) · [Inline figure in numbered deliverable](../03-%28UX%29-User-Experience-Design.md)

[Editable PlantUML source](../Diagrams/site-map.puml)

```plantuml
@startuml
skinparam backgroundColor #0B1422
skinparam defaultFontName SansSerif
skinparam defaultFontColor #E8F3FF
skinparam defaultFontSize 14
skinparam shadowing false
skinparam ArrowColor #7DD3FC
skinparam ArrowFontColor #DCEBFA
skinparam lineColor #7DD3FC
skinparam stereotypeFontColor #E8F3FF
skinparam TitleFontColor #67E8F9
skinparam CaptionFontColor #A5C3DF
skinparam noteBackgroundColor #24384F
skinparam noteBorderColor #FBBF24
skinparam noteFontColor #F1F7FF
skinparam packageBackgroundColor #122237
skinparam packageBorderColor #60A5FA
skinparam packageFontColor #93C5FD
skinparam actorBorderColor #67E8F9
skinparam actorFontColor #E7F5FF
skinparam usecaseBackgroundColor #163C4A
skinparam usecaseBorderColor #67E8F9
skinparam usecaseFontColor #F3FAFF
skinparam classBackgroundColor #18364F
skinparam classBorderColor #60A5FA
skinparam classFontColor #F1F7FF
skinparam classAttributeFontColor #D9EAFE
skinparam classStereotypeFontColor #93C5FD
skinparam classFontStyle bold
skinparam componentBackgroundColor #173E4A
skinparam componentBorderColor #67E8F9
skinparam componentFontColor #F2F9FF
skinparam rectangleBackgroundColor #1A344D
skinparam rectangleBorderColor #60A5FA
skinparam rectangleFontColor #EAF6FF
skinparam databaseBackgroundColor #40304D
skinparam databaseBorderColor #C084FC
skinparam databaseFontColor #F6EAFE
skinparam nodeBackgroundColor #18364F
skinparam nodeBorderColor #60A5FA
skinparam nodeFontColor #EAF6FF
skinparam artifactBackgroundColor #174A43
skinparam artifactBorderColor #5EEAD4
skinparam artifactFontColor #F0FDFA
skinparam activityBackgroundColor #163C4A
skinparam activityBorderColor #67E8F9
skinparam activityFontColor #F0FAFF
skinparam activityDiamondBackgroundColor #4B3651
skinparam activityDiamondBorderColor #C084FC
skinparam activityDiamondFontColor #FAF0FF
skinparam activityStartColor #5EEAD4
skinparam activityEndColor #5EEAD4
skinparam stateBackgroundColor #1B3C52
skinparam stateBorderColor #7DD3FC
skinparam stateFontColor #EAF6FF
skinparam stateStartColor #5EEAD4
skinparam stateEndColor #5EEAD4
skinparam sequenceParticipantBorderColor #7DD3FC
skinparam sequenceParticipantBackgroundColor #163C4A
skinparam sequenceParticipantFontColor #F3FAFF
skinparam sequenceLifeLineBorderColor #5D85AA
skinparam sequenceArrowColor #7DD3FC
skinparam sequenceArrowFontColor #E8F3FF
skinparam sequenceGroupBorderColor #A78BFA
skinparam sequenceGroupHeaderFontColor #E9D5FF
skinparam sequenceGroupBackgroundColor #20324B
skinparam sequenceDividerBackgroundColor #24384F
skinparam sequenceDividerFontColor #E8F3FF
skinparam responseMessageBelowArrow true
skinparam entityBackgroundColor #18364F
skinparam entityBorderColor #60A5FA
skinparam entityFontColor #EAF6FF
skinparam interfaceBackgroundColor #174A43
skinparam interfaceBorderColor #5EEAD4
skinparam interfaceFontColor #E8F3FF
skinparam legendBackgroundColor #20324B
skinparam legendBorderColor #A78BFA
skinparam legendFontColor #F1F7FF

title KanbanFlow Browser Site Map and Access Boundaries
rectangle "Home /" as Home #1D4060
package "GuestRoute" {
 rectangle "Login /login" as Login #1D4060
 rectangle "Register /register" as Register #1D4060
}
package "ProtectedRoute" {
 rectangle "Dashboard /dashboard" as Dashboard #1D4060
 rectangle "Workspace /workspaces/:workspaceId" as Workspace #1D4060
 rectangle "Project /workspaces/:workspaceId/projects/:projectId" as Project #1D4060
 rectangle "Board .../boards/:boardId" as Board #1D4060
}
rectangle "Unmatched route / NotFoundPage" as Missing #1D4060
rectangle "Board feature interactions: Columns / Tasks / Comments" as Tasks #174A43
Home --> Login
Home --> Register
Login ..> Dashboard : valid session redirects
Register ..> Dashboard : valid session redirects
Dashboard --> Workspace : resource journey
Workspace --> Project
Project --> Board
Board --> Tasks : within page
Workspace ..> Dashboard : breadcrumb
Project ..> Workspace : breadcrumb
Board ..> Project : breadcrumb
Missing --> Dashboard : recovery action
note bottom of Tasks : Feature interaction does not establish a standalone task URL.
note bottom of Dashboard : Backend independently checks current resource authority.
@enduml
```

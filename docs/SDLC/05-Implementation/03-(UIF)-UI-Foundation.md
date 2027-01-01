# UI Foundation (UIF)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** `b1e53e6374622572c3009f4534f10ee61318c069`. This describes the committed React UI foundation and its build/quality contracts; the prototype itself is a separate artifact.

## Dependency and module foundation

The frontend is React 19 with TypeScript, Vite, Tailwind CSS, React Router, Axios, TanStack Query, React Hook Form/Zod and dnd-kit. Use `frontend/package-lock.json` with `npm ci`; the manifest version is 1.2.0 and CI uses Node 24. Package manifests specify ranges; the historical exact candidate recorded React 19.2.7, TypeScript 6.0.3 and Vite 8.1.4 resolved in the lockfile. Do not conflate backend npm assets with the independently built frontend application.

| Module | Responsibility | Dependency direction |
|---|---|---|
| `src/main.tsx` | BrowserRouter, QueryClientProvider, ThemeProvider; mount root | Application bootstrap → shared providers → App |
| `src/App.tsx` | Route composition, protected/guest wrappers, ErrorBoundary, Suspense lazy pages | Shared shell and routed pages |
| `src/api/client.ts` | Axios configured with VITE_API_URL, credentials, XSRF cookie/header | All feature API modules → client |
| `components/auth/` | AuthLayout, GuestRoute and ProtectedRoute | Session query and navigation; no server authority |
| `components/layout/AppShell.tsx` | Shared application header/navigation, breadcrumbs/landmarks and shell state | Theme, auth and current route |
| `components/theme/` | ThemeContext and ThemeProvider | localStorage preference and system media |
| `components/ui/` | Shared SVG Icon, Modal, PasswordField, BoardPreview, ErrorBoundary | Pure reusable UI/feedback |
| `features/*/api.ts`, `types.ts` | Typed server response/input and request path construction | Feature components → API functions → HTTP |
| `features/*/components/` | Forms, list cards, task drag/edit, analytics, notifications | Feature data, queries/mutations, shared UI |
| `pages/` | Public/auth and workspace hierarchy view composition | Compose features; no alternative datastore |
| `src/index.css` | Tailwind semantic token mappings, material/theme styles, breakpoints, motion and focus | Presentation only, no API behavior |

The QueryClient default configuration has queries retry once, staleTime 30 seconds, no window-focus refetch and no automatic mutation retry. Session queries explicitly disable retry so user-interface state can distinguish actual unauthorized response and connection error. Prefer feature query keys containing scoped IDs to avoid mixing data across workspaces. Invalidate affected queries after server changes, especially board task collections and workspace analytics/activity. A query cache is not the primary database.

![Repository responsibility map](../04-System-Design/Diagrams/repository-layout.png)

*Source-backed logical view; implementation and verification details are defined in this section.* [Editable PlantUML source](../04-System-Design/Diagrams/repository-layout.puml).

## Authentication, forms and theme infrastructure

`features/auth/api.ts` obtains `/sanctum/csrf-cookie` before register/login/logout. Axios sends cookies/CSRF to the configured API. `getCurrentUser` queries `/api/user`. GuestRoute allows unauthenticated auth forms only after a genuine 401; ProtectedRoute redirects unauthenticated access to login and presents a retry screen for other failures. Avoid representing any network error as expired session.

React Hook Form with Zod is used for client validation of sign-in/register. Client registration checks name ≥2 characters and ≤255, valid email, password ≥8 and confirmation match; Laravel remains authoritative and additionally enforces unique lowercase email. Forms should display server validation rather than assuming client acceptance guarantees success. Mutations disable appropriate actions while pending and handle 401/403/422 and generic errors with readable messages. Client-side policy checks improve affordance but cannot authorize a request.

The theme provider stores only `light`, `dark` or `system` under `kanbanflow-theme`, resolves system preference via media query, applies `data-theme` and colorScheme to documentElement, synchronizes changes via storage events and safely tolerates unavailable storage. The existing semantic tokens, final workbench overrides, CSS gradients and responsive behaviors are described in [UI design](../04-System-Design/04-%28UI%29-User-Interface-Design.md). Do not implement a separate inline palette in every feature.

Native Modal uses `showModal()`, captures opener focus, focuses an input when present, prevents background scrolling, traps Tab between visible controls, and restores focus on cleanup if opener remains connected. Escape triggers close unless busy. Preserve these behaviors when modifying dialogs; avoid duplicate overlays or controls that are visually hidden but still focusable.

## Reproducible frontend developer commands

A working backend and database are prerequisites for protected views. From a clean checkout:

```bash
cd frontend
npm ci
# Only for a new local configuration:
cp .env.example .env
# Ensure VITE_API_URL=http://localhost:8000 for documented local setup.
npm run dev
```

The Vite dev server uses the configured local origin. Match it with the Laravel `FRONTEND_URL`, `APP_URL` and Sanctum stateful domains. A missing VITE_API_URL throws a clear client configuration error. Do not use a production API during isolated test/dev unless specifically authorized. The Pages prototype does not need VITE_API_URL, a backend or a database.

```bash
npm run lint
npm test
npm run build
npm run preview
```

`npm run build` runs `tsc -b && vite build`. The Node test script runs `tests/*.test.cjs`. Build output is a static artifact, not proof of deployed service. A production target needs configured API URLs and router fallback; changing environment values at runtime does not necessarily change an already-built Vite bundle. Rebuild and verify against approved target configuration.

Browser test dependencies are separately locked under `frontend/browser-qa`; the dedicated isolated acceptance workflow starts a disposable PHP/MySQL environment, compiles frontend and exercises protected journeys. Do not install untracked application dependencies just to view the offline prototype.

## Quality and review criteria

UI foundation changes must preserve route fallbacks, current-user checks, loading/error/empty states, mutation rejection, scoped query keys, accessibility semantics and no secret storage. Verify no uncontrolled overflow at narrow widths, keyboard focus, dialog close/restoration, reduced motion and system theme transitions. Use the existing shared components rather than introducing competing visual or authentication mechanisms. Type-check and lint must pass before review; route and permission changes require targeted browser or feature regression. Exact CI check and historical candidate evidence must be tied to source SHA.

## Source and verification references

- [Frontend manifest](../../../frontend/package.json) · [Lockfile](../../../frontend/package-lock.json) · [Frontend README](../../../frontend/README.md)
- [Bootstrap](../../../frontend/src/main.tsx) · [App routes](../../../frontend/src/App.tsx) · [CSS](../../../frontend/src/index.css) · [AppShell](../../../frontend/src/components/layout/AppShell.tsx)
- [HTTP client](../../../frontend/src/api/client.ts) · [Auth functions](../../../frontend/src/features/auth/api.ts) · [Modal](../../../frontend/src/components/ui/Modal.tsx)
- [Dependency baseline](Reference/dependency-baseline.md) · [Browser acceptance workflow](../../../.github/workflows/browser-acceptance.yml) · [Historical candidate evidence](../07-Deployment-Release/Release-History/candidates/469791aa9689.md)

**Status:** implemented frontend architecture and local build guidance; no new dependencies, build publication or production deployment.

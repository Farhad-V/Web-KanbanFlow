# User Experience (UX)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## User experience quality scope and evidence

KanbanFlow's application uses actual authenticated workspace/board routes, role-specific controls, dnd-kit pointer/keyboard movement, dialogs, notification surfaces and persistent theme preference. The public interactive prototype is a different fixture-only static artefact: it cannot establish session or authorization correctness. Inspect both only within their proper scope.

## UI acceptance catalogue and checked scenarios

| Case | Procedure | Evidence to record | Exact baseline observation / gap |
| --- | --- | --- | --- |
| UI-001 | Exercise Light/Dark/System across affected pages; change system preference and another tab's selection. | Actual mode transitions, readability, persisted preference, tab behavior, and storage-failure limitations. | Browser light/dark/system and persisted preference after reload covered; multi-tab/storage failure not exhaustive. |
| UI-002 | Use Tab/Shift+Tab, Enter/Space, skip link, and available keyboard movement paths. | Focus order/visibility, operable controls, resulting movement, and unsupported paths. | Browser keyboard task movement, dialog focus/Escape and restoration; other keyboard directions/skip links not exhaustively tested. |
| UI-003 | Open/close representative dialogs, including invalid/pending states and removed opener conditions. | Initial focus, containment, Escape/close behavior while busy, scroll restoration, and focus return. | Browser dialog focus/Escape and return; invalid/pending/busy and removed opener across all dialogs pending. |
| UI-004 | Submit invalid forms and toggle password visibility. | Labels, field/error relationships, clear pending/error feedback, and visibility button state/name. | Browser registration/login validation, password visibility and pending/error/retry feedback; full field/assistive assessment pending. |
| UI-005 | Use narrow layout, browser zoom, long content, and reduced motion. | Readable content, reachable actions, controlled overflow, and observed motion behavior. | Browser 1440×1100 and 390×844, in-board scroll and reachable controls; reduced transition/animation CSS measured; zoom/long strings/device matrix pending. |
| UI-006 | Inspect metadata/status and use applicable assistive tools. | Information is distinguishable from inputs; status is understandable beyond color; record actual announcements/contrast measurements when checked. | Source design labels/status and metadata; independent screen-reader/contrast assessment not established. |

## Actual runtime browser checks and limits

[Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536) recorded one sequential protected Playwright journey in 33.2 seconds on exact main. The scenario exercises real registration/auth cookies, actual API creation, accessible focus restoration, keyboard reorder, WIP rejection and optimistic rollback, direct private-board denial, role change/removal and notification read. It also checks dark/light/system modes, reload preference, desktop 1440 × 1100, narrow 390 × 844 and reduced-motion behavior. This is not a full WCAG audit or end-to-end coverage of all screens.

## Proposed contextual UI verification plan

| Surface / task | Expected behavior | Additional evidence needed |
| --- | --- | --- |
| Authentication | Label/input/error association, visible pending, password toggle accessible name, guest redirect and API outage retry distinguished from invalid credentials | Keyboard/assistive and invalid/duplicate across supported browsers |
| Workspace/board dashboard | Clear scope and creator/date metadata, meaningful empty/loading/error, long names and analytics filters with correct visible-authority counts | Narrow/zoom/long content and alternative browser |
| Board movement | Action reachable by pointer and keyboard; focus valid, status announced; failed optimistic state returns to persisted data; completed vs active WIP respected | All affected keyboard directions/cancel and failure status announcements |
| Form/modal | Focus initial/restoration, Tab/Shift+Tab containment, Escape behavior and busy state, true status instead of premature success | Representative consumer dialog matrix; test if opener removed |
| Notification and role controls | No override of server authority through hidden UI; relevant action exposed based on current role | All affected status and deletion actions, stale role and notification ownership |
| Color, motion, readability | Verify both themes, measured contrast, zoom, touch targets, text wrapping and reduced motion; information discernible beyond color | Actual contrast/assistive-tool measurements and results, not just CSS or screenshots |

![UI and accessibility verification workflow](../04-System-Design/Diagrams/ui-and-accessibility-design.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](../04-System-Design/Diagrams/ui-and-accessibility-design.puml).

## Fixture-only prototype review

The live [Interactive Prototype](https://farhad-v.github.io/Web-KanbanFlow/) demonstrates navigation, interactions and synthetic records independently of the actual backend. Use [local prototype validation](../../prototype/verify.py) according to its README. Verify offline fixture invariants and absence of external requests where relevant; record a fresh run and screenshots rather than assuming old evidence proves a new build. Do not mix static simulation with the runtime browser evidence above. Keep prototype unchanged by documentation review.

## UX result recording

For each targeted case record candidate/asset identity, browser/device/version, viewport/zoom/theme, input method, motion preference, actual focused element or accessible label/status, expected/observed result, screenshot or trace without private data, and unresolved accessibility risk. Escalate inability to reach critical routes/actions, misleading persisted state and inaccessible sign-in before release. Missing assistive-tool evidence remains open rather than becoming an accessibility-conformance claim.

## Source and verification references

- [browser acceptance](Reference/browser-acceptance.md)
- [ui and accessibility design](../04-System-Design/Reference/ui-and-accessibility-design.md)
- [verify](../../prototype/verify.py)
- [README](../../prototype/README.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

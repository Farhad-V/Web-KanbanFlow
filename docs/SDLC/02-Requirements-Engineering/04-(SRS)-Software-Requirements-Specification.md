# Software Requirements Specification (SRS)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## Specification boundary and terms

FR, NFR and SP identifiers are the existing local documentation catalogs. They identify behavior/quality/security requirements, not committed issue priorities or fresh proof of completion. Priorities are risk-driven at change selection: access and integrity are safety-critical gating concerns; other affected requirements still need acceptance. No numbered priority, date or approval is fabricated.

## Functional requirements — full active catalog

| ID | Capability | Expected functional outcome | Relevant acceptance scenarios |
| --- | --- | --- | --- |
| FR-01 | Registration and sessions | Users can establish and end an authenticated session through permitted flows | Valid/invalid input, trusted origin, sign-in/out, expired session, protected access |
| FR-02 | Workspace organization | Users can inspect and manage workspaces according to applicable authorization | Current membership, permitted mutations, inaccessible resources, validation failures |
| FR-03 | Membership administration | Applicable membership actions enforce the agreed role policy | Owner actions, manager add/remove/update rejection, removal/revocation, unchanged state after denied indirect changes |
| FR-04 | Projects | Permitted users can maintain project information within its workspace | Create/edit/delete, resource ancestry, persisted fields, affected summary refresh |
| FR-05 | Boards and visibility | Users see and act on boards allowed by membership and visibility | Workspace/private boards, creator/owner/manager access, ordinary member restrictions |
| FR-06 | Columns and WIP | Permitted users maintain ordered workflow columns and applicable limits | Creation/deletion ordering, capacity rejection, isolated contention where relevant |
| FR-07 | Task information | Permitted users maintain task descriptions, priority, due dates, assignments, and completion | Valid/invalid changes, assignment access, persistence, rejected unauthorized mutation |
| FR-08 | Task movement | Accepted moves preserve valid source/destination state and ordering | Keyboard movement, reload persistence, WIP rejection, rollback, stale operation |
| FR-09 | Comments | Permitted users inspect and perform applicable comment actions | Private-board scope, author permissions, removed-member edit/delete rejection |
| FR-10 | Activity | Activity information respects permitted resources | Direct and nested reads, private task visibility, unavailable resource handling |
| FR-11 | Database notifications | Relevant recorded assignment notifications are available through permitted access | Correct recipient/data scope and observed state behavior |
| FR-12 | Analytics | Permitted summaries reflect accepted changes within the tested scope | Private data exclusion, project mutation invalidation, refreshed displayed totals |
| FR-13 | Resource discovery | Workspace/project/board search provides meaningful results and empty feedback | Accessible resources only, result counts, ordering restrictions while filtered |
| FR-14 | Interface preferences and navigation | Users can navigate and select Light, Dark, or System appearance | Browser-local preference persistence, tab synchronization, route/error recovery |

![Functional requirement acceptance workflow](Diagrams/functional-requirements.png)

*Evidence/decision workflow; actual tested outcome and pending acceptance are stated separately in this section.* [Editable PlantUML source](Diagrams/functional-requirements.puml).

## Non-functional requirements — full active catalog

| ID | Quality concern | Observable criterion to specify | Evidence boundary |
| --- | --- | --- | --- |
| NFR-01 | Keyboard accessibility | Affected controls can be reached and operated with visible focus and appropriate recovery | Recorded journeys; no full accessibility certification inferred |
| NFR-02 | Accessible feedback | Relevant fields, labels, validation, and failures provide understandable feedback | Inspect affected states and semantics |
| NFR-03 | Responsive readability | Content and controls remain usable at agreed viewports and theme states | Record browser, viewport, and state |
| NFR-04 | Data integrity | Accepted operations preserve applicable ordering, WIP limits, and resource consistency | Sequential regressions plus relevant contention checks |
| NFR-05 | Failure recovery | Rejected operations do not present false success or leave misleading cached state | Observe rejection and persisted state after reload |
| NFR-06 | Access protection | Roles, membership, and visibility restrict relevant data/actions | Direct, nested, and aggregate scenarios |
| NFR-07 | Performance | Agreed journey/workload meets a defined metric under recorded conditions | Reproducible measurements; target pending until agreed |
| NFR-08 | Availability | An actual operational service meets its agreed availability expectation | Deployment monitoring and defined measurement window |
| NFR-09 | Backup and restoration | Required recovery is demonstrated under an agreed recovery scenario | Actual restore evidence; source rollback is insufficient |
| NFR-10 | Compatibility | The agreed runtime/browser/configuration combination supports affected behavior | Tested combinations and explicit exclusions |
| NFR-11 | Maintainability | Changes remain scoped, understandable, and linked to relevant evidence | Actual review and meaningful regression checks |
| NFR-12 | Documentation quality | Owning guidance, relative links, diagram source, and previews remain consistent | Content/link/render/visual checks |

## Security and privacy requirements — full active catalog

| ID | Concern | Required outcome to specify | Verification focus |
| --- | --- | --- | --- |
| SP-01 | Protected access | Unauthenticated or expired sessions cannot access protected work | Direct requests and useful session recovery feedback |
| SP-02 | Session/origin boundary | Actual cookie, CSRF, and stateful-origin configuration supports authorized sessions | Sign-in/out and state-changing requests in the relevant environment |
| SP-03 | Membership and roles | Actions use current membership and applicable role policy | Removed/changed membership and stale client state |
| SP-04 | Resource ancestry | Requested nested resources belong to the expected access context | Cross-workspace/project/board identifiers rejected |
| SP-05 | Private visibility | Restricted board data stays within permitted access | Listings, tasks/comments, activity, and analytics |
| SP-06 | Mutation integrity | Invalid, unauthorized, or conflicting changes do not produce accepted persisted results | Rejection, stale operations, and relevant data consistency |
| SP-07 | Abuse feedback | Applicable request limits reject excess requests with structured feedback | Isolated limit scenarios; no unrestricted load testing inferred |
| SP-08 | Sensitive evidence | Records and screenshots exclude credentials and unnecessary personal data | Evidence and commit review |
| SP-09 | Privacy lifecycle | Any collection, retention, export, and deletion rule is explicitly agreed | Actual data flows and implemented behavior, or pending policy |
| SP-10 | Delivery configuration | Environment-specific security assumptions and recovery risks are assessed | Actual configuration review without exposing secrets |

## Acceptance criteria and persisted outcomes

| Requirement IDs | Given / when / then | Verification scope |
| --- | --- | --- |
| FR-01; SC-01/06 | Guest uses valid login; established session allows protected lookup. Invalid sign-in rejected; confirmed 401 redirects, unavailable API shows recovery. | Real SPA session + backend. |
| FR-02/03; SC-03 | Current owner may add/remove/change role subject to guards. Manager direct update and indirect remove/re-add rejected, membership unchanged. Former member cannot reuse protected URL. | WorkspaceMemberApiTest; DEC-003/PB-001. |
| FR-04/05; SC-01/03 | Eligible user creates/updates scoped project/board; wrong ancestry rejected. Non-permitted member cannot view another private board or leak it through child/aggregate routes. | ProjectApiTest, BoardApiTest, ReviewRegressionTest. |
| FR-06/08; SC-02/04 | Active destination at WIP limit rejects active move/reopen; completed tasks do not consume WIP. Accepted move persists correct position and source/destination ordering after reload. | Task/Column API, actual MySQL contention, real browser rollback. |
| FR-07; SC-02 | Permitted task edit saves fields/assignment/completion; invalid or unauthorized input rejected; stale operation not declared success. | Task API and real editing journey. |
| FR-09/10/11; SC-03/05 | Comment/activities/assignment notifications scoped to eligible actor; removed author cannot mutate old comment; wrong recipient excluded. | Comment/Activity/Notification API and bounded browser. |
| FR-12/13; SC-05/06 | Permitted aggregate/list/search data excludes restricted resources; project mutation refreshes affected summary; empty or filtered states not mistaken for universal totals. | WorkspaceAnalyticsApiTest, client inspection/browser relevant scope. |
| FR-14; SC-07 | Browser-local theme choice persists and syncs across tabs as supported; keyboard and narrow views remain usable; no account-wide preference claim. | Current UI source, browser journey, not full accessibility certification. |

## Contract boundaries and change verification

All protected activity follows actual auth/session, resource ancestry and visibility. Account session is not an API token displayed to browser users. Field validation, exact request/response codes, physical schema and index declarations are detailed in LLD. Declared policy helper methods do not establish routes for undocumented features. Distinguish current implementation, proposed behavior and actual execution results in the RTM; acceptance for a changed relevant FR requires the correct environment (e.g. actual MySQL for lock behavior) and candidate. Preserve existing source IDs; scope new requirements through decisions/backlog rather than inventing acceptance or priorities.

## Source and verification references

- [SRS](Reference/Evidence-Summaries/01-Specification/SRS.md)
- [functional requirements](Reference/functional-requirements.md)
- [ACCEPTANCE CRITERIA](Reference/Evidence-Summaries/03-Acceptance/ACCEPTANCE-CRITERIA.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

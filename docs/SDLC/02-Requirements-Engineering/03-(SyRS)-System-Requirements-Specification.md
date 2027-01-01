# System Requirements Specification (SyRS)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

**Baseline:** repository main b1e53e637462. Historical check evidence pertains to its exact assessed revision, not this new documentation revision. No production deployment, staffing/budget approval or fresh execution is inferred.

## System context and external interfaces

The actual software is a React/TypeScript browser SPA talking to a Laravel API using Sanctum's stateful session mechanism and a relational database. In development the frontend and backend may use distinct trusted origins; CORS, cookies and CSRF must match actual host setup. A real user is the principal; external infrastructure provider and production topology are not selected here. The health endpoint is public; application resources and notifications require authenticated routes. Database notification records are not a promise of email, push or external provider delivery.

| Interface | Contract and boundary |
| --- | --- |
| Browser → auth endpoints | Register/login/logout; session lifecycle, CSRF, validation, throttled login and protected user lookup. |
| SPA → authenticated API | JSON workspaces/members/projects/boards/columns/tasks/comments, activity, notification and analytics routes; current authorization server-side. |
| App → relational database | Store hierarchy and membership; transactional positioning/WIP; enforce FK and validated state. |
| Browser-local theme/preferences | Light/Dark/System and tab synchronization; not shared account persistence or authorization. |
| Operators → configuration | Environment, database, secret/session/origin settings; no production secret, SLA or target claims. |

[Detailed related diagram](../01-Project-Planning/Reference/Project-Definition/diagrams/project-context-diagram.png) · [Canonical inline context](../03-System-Analysis/02-%28CSA%29-Current-System-Analysis.md).

## System behavior and quality constraints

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

Numerical workload, latency, throughput, availability, RPO/RTO and broad browser matrix targets are not agreed. Requirements NFR-07–09 should be scoped with reproducible environment, metric, load and measured threshold before operational acceptance. Historical isolated restore is relevant evidence only, not a production audit. Build/lint success confirms engineering checks, not usability or deployed session behavior.

## System security and privacy constraints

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

Use current membership, nested ancestry, visibility and action-specific authorization; check direct requests and aggregate feeds. Server validates, not client trust. The documented actual scope excludes universal external sharing/file export/password recovery and operational promises.

## Acceptance and compatibility boundaries

Source CI runtime is PHP 8.4 with SQLite tests; previous candidate also ran MySQL 8.4.13 isolated contention/restore and real Chromium browser paths (not a universal compatibility proof). Node/React dependencies must match manifests and locks; target versions and browser support policy need review. Candidate evidence is identified by exact SHA/run; see [RTM](05-%28RTM%29-Requirements-Traceability-Matrix.md). Production host, cookie/TLS policy and recovery criteria remain target-specific.

## Source and verification references

- [non functional requirements](Reference/non-functional-requirements.md)
- [security and privacy requirements](Reference/security-and-privacy-requirements.md)
- [local setup](../07-Deployment-Release/Reference/local-setup.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

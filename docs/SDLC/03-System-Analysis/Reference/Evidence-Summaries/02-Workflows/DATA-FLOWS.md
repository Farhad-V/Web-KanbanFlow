# Data and workflow analysis

**Evidence status:** Conceptual flows derived from implemented client, API and database boundaries; not a network deployment map.

## Primary flows
1. Identity: browser obtains Sanctum CSRF cookie → login/register → authenticated current-user API → permitted workspace data.
2. Task operation: UI collects input/parent IDs → Axios JSON request → Laravel authentication, authorization, ancestry and validation → transaction/persistence → response and affected query refresh.
3. WIP rejection: server checks active count and destination; rejected move leaves authoritative state unchanged; client rollback/refetch and reload assess visible recovery separately.
4. Derived data: permitted task activity, notifications and scoped analytics originate from relevant server operation; browser theme preference remains local.

## Boundaries
- Do not infer universal side effects or streaming; actual endpoints and service calls own operation details.
- A timeout or lost response may leave the outcome uncertain; inspect authoritative server state before retrying. Do not copy secrets into evidence.

Source: [DFD and diagram](../../data-flow-diagram.md) · [Data classification](../../data-classification-and-lifecycle.md) · [Editor interaction](../../../../04-System-Design/Reference/editor-interaction-flow.md) · [API client](../../../../../../frontend/src/api/client.ts).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

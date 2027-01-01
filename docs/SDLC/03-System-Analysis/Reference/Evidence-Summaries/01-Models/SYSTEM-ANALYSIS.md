# System analysis

**Evidence status:** Source-backed domain and rule summary; diagrams remain the owning conceptual models.

## Domain model
- User identity differs from workspace ownership and many-to-many membership roles.
- Workspace → Project → Board → Column → Task → Comment is the principal resource hierarchy; activity and notifications have separate scope/recipient boundaries.
- Board visibility depends on current membership plus private-board creator/owner/manager rules; removed access revokes applicable comment actions.

## Rules requiring engineering controls
- BR-01–BR-07: owner and membership authority, nested ancestry, board visibility and task permissions.
- BR-08–BR-10: active tasks have null completed_at; optional WIP, ordered positions and transaction/lock-aware mutations.
- BR-11–BR-12: current comment access and scoped analytics; state refresh does not imply real-time synchronization.
- Residual gaps include MySQL concurrency, full browser journeys and defined operational recovery scenarios.

Source: [Domain model](../../domain-model.md) · [Business rules](../../business-rules-catalog.md) · [Threat model](../../security-threat-model-and-risk-analysis.md).

[Phase guide](../../../README.md) · [Deliverables index](../../../../DELIVERABLES.md)

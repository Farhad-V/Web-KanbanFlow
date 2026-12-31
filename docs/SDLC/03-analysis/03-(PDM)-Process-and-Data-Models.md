# Process and Data Models (PDM)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

## Engineering output

The primary data flow is authenticated user → workspace membership → project → board → column → ordered task. Completion affects active WIP; comments/assignment records and activity summaries must not leak invisible tasks. Preserve ancestry/order under movement and deletion. Use the linked editable diagrams for domain and process details.

## Source and verification references

- [domain model](domain-model.md)
- [data flow diagram](data-flow-diagram.md)
- [DATA FLOWS](Deliverables/02-Workflows/DATA-FLOWS.md)
- [resume state diagram](resume-state-diagram.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

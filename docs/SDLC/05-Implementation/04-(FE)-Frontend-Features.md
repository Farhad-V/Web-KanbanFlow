# Frontend Features (FE)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

## Engineering output

The React routes separate public/auth, dashboard, workspace, project and board screens. Resource lists, member controls, task editors, drag/order interactions and notifications call the API with TanStack Query; invalid/denied requests must recover without falsely showing success. The separate preview uses only fixtures.

## Source and verification references

- [implementation status](Reference/implementation-status.md)
- [BUILD AND VERIFICATION](Reference/Evidence-Summaries/02-Verification/BUILD-AND-VERIFICATION.md)
- [ColumnList](../../../frontend/src/features/columns/components/ColumnList.tsx)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

# Current System Analysis (CSA)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

## Engineering output

Browser session requests flow through Sanctum to nested resource controllers and authority checks, with MySQL as the documented local store. Current scope includes workspace/project/board/column/task, comments, activities, notifications and scoped analytics. Access must be current membership; private visibility depends on creator/owner/manager rules.

## Source and verification references

- [analysis](Reference/analysis.md)
- [business rules catalog](Reference/business-rules-catalog.md)
- [security threat model and risk analysis](Reference/security-threat-model-and-risk-analysis.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

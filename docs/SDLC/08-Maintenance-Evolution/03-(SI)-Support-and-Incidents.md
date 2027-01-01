# Support and Incidents (SI)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Incident handling and proposed severity criteria

No real production incident register, on-call roster, support SLA, or deployed service is established. This is a proposed triage guide for an identified target; it may be rehearsed on synthetic fixtures only. Determine actor, membership, resource ancestry and authoritative persisted data. Escalate confidentiality or integrity risk even if page appears to function.

| Proposed classification | Examples (illustrative, not observed incidents) | Initial response within authorized scope |
| --- | --- | --- |
| Critical integrity/confidentiality | Unauthorized private-board data returned, cross-workspace mutation, wrong-user notification access, suspected exposure | Escalate to authorized owner; preserve minimal sanitized evidence; stop risky changes; assess scope and temporary containment with operator |
| Major availability/integrity | Sign-in for intended users fails, API/DB unavailable, WIP/ordering corruption, failed release | Identify actual target/source and impacted flows; avoid retries causing additional writes; review compatible recovery |
| Degraded experience | Slow board loads, optimistic state does not reset visibly, notification read feedback, unreachable control at viewport | Reproduce and inspect actual server state; distinguish client-only issue from persisted defect |
| Minor/documentation | Inaccurate guidance or visual mismatch without unsafe runtime effect | Correct and test relevant docs/UI; retain prior evidence |

## Triage and response workflow

1. Obtain time, target, running version/source/assets, caller/actor scope, request/route and safe symptoms; do not request credentials, dump real messages or share private data.
2. Determine expected authoritative behavior from current policy/requirements; verify relevant allowed and denied control using only authorized synthetic fixtures or approved safe observations.
3. Identify impact and spread: private exposure, unintended writes, role changes, failed sign-in, availability/resource failure or presentation. Preserve actual response and safe state evidence; record if target access unavailable.
4. Escalate material risk, establish authorized incident owner and containment scope. No service restart, account change, rollback, restore or external communication without corresponding authority.
5. Diagnose actual runtime config, DB locks, resource state, controller/policy, session and client; assess recent changes. Distinguish stale optimistic client state from accepted transaction.
6. Apply reviewed fix or compatible recovery when authorized; recheck allowed/denied requests and persisted state, session and relevant activity, notifications and summaries.
7. Record recovery time, actual result, residual risk and preventive regression. Reopen if invariant fails or evidence is incomplete.

![Incident triage and closure evidence](diagrams/incident-triage.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/incident-triage.puml).

## Illustrative incident walkthroughs — not actual recorded incidents

| Scenario | Investigation | Recovery verification |
| --- | --- | --- |
| Member sees private board title in analytics | Check current role, board visibility and filters, direct API authorization and downstream aggregate/activity paths; record sanitized exposure | Verify owner allowed, ordinary member/outsider denied or excluded, no leaked counts/metadata; if exposure actual, assess impact with owner |
| Task move appears successful but WIP rejection occurs | Inspect real response (possible 422), current destination WIP and source position after refresh, activity and client optimistic rollback | Persisted rejected task stays source, no phantom move activity, honest feedback and accepted move after slot frees |
| API unavailable while navigating protected route | Differentiate network failure from authenticated 401; inspect effective host/origin/session / DB and actual API readiness, avoid clearing valid session solely from transient outage | Real successful retry restores permitted route; guest/logged-out access denied; verify correct assets |
| Failed release migration or DB corruption | Freeze additional modifications, compare actual schema/change log and recovery point, establish compatible fix/rollback operator | Separate destination restore and integrity/authorization checks, approved recovery plan; account for writes after backup |

Existing isolated evidence supports but does not prove those target responses: [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470), [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536). No incident has been generated by this documentation, and no notification has been sent.

## Incident record and review outputs (template)

ID, reported UTC, reporter/contact (if authorized), target/version, actor/scope and affected resources, severity, expected/observed behavior, exposure/persistence impact, sanitized reproduction, authorized owner, containment and recovery action, actual observed validation, elapsed timeline, unresolved risk and future backlog/regression. Keep unverified fields unknown. Retain the original failing evidence with access controls; preserve distinction between illustrative runbook and actual incident records.

## Source and verification references

- [incident triage](Reference/incident-triage.md)
- [monitoring and incident response](Reference/monitoring-and-incident-response.md)
- [backup and recovery runbook](../07-Deployment-Release/Reference/backup-and-recovery-runbook.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

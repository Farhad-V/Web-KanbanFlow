# KanbanFlow Release Verification Record Template

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Earlier open-policy text and diagrams below describe the preceding state. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

## Purpose and use

Use this template to record actual checks against a specific source candidate. It supports release review without turning historical counts, linked test files, or an unexecuted checklist into fresh evidence.

Replace placeholders with observations. Pending or unobserved checks remain BLOCKED; explicitly omitted/not-run checks remain SKIPPED with justification. No reviewer, approval, date, environment, result, or deployment is inferred from the template itself.

## Copyable record

````markdown
# Verification — KanbanFlow <candidate/version>

## Identity
- Status: <Draft / In progress / Complete with stated scope>
- Candidate full SHA: <Exact tested commit>
- Baseline/tag: <Actual reference>
- Proposed release tag: <Actual value or not selected>
- Verification date/time: <Actual value and timezone>
- Tester/reviewer: <Actual identity when recorded>

## Scope
- Acceptance criteria: <IDs and observable outcomes>
- Affected journeys/resources: <Actual scope>
- Exclusions: <Explicit boundaries>
- Known policy dependencies: <Open or resolved with evidence>

## Environment
| Field | Observed value |
| --- | --- |
| OS and host context | <Actual setup; avoid secrets> |
| PHP/Node and relevant tooling | <Observed versions> |
| Database and isolation | <Engine/version, isolated dataset> |
| Browser and viewport | <Actual browser/version/layout when checked> |
| Configuration assumptions | <Hosts/origins and relevant non-secret settings> |

## Check results
| ID | Criterion/scenario or command | Tested SHA/environment | State | Evidence | Gap/next action |
| --- | --- | --- | --- | --- | --- |
| CHECK-001 | <Actual check> | <Exact identity> | <PASSED/FAILED/SKIPPED/BLOCKED> | <Log/link/observation> | <Reason/action> |

## Persisted-state and failure observations
<Accepted state, rejected actions, refresh behavior, relevant concurrency observations.>

## CI
- Run/job links: <Actual references>
- Head SHA: <Exact run commit>
- Result: <Observed status/conclusion>
- Coverage limits: <What the workflow does not exercise>

## Residual issues
| Issue | Impact | State | Required action |
| --- | --- | --- | --- |
| <Actual issue> | <Observed/assessed consequence> | <Open/resolved with evidence> | <Next step> |

## Review outcome
- Demonstrated criteria: <Evidence-backed list>
- Failed/unverified criteria: <Explicit list>
- Readiness decision: <Actual recorded outcome, or pending>
- Publication/deployment authorization: <Actual scope, or not recorded>
- Follow-up: <Actual agreed action/owner when available>

## Delivery verification when performed
- Remote tag resolves to: <Full SHA>
- Published release URL/state: <Actual result>
- Source/notes match: <Observed result>
- Deployment evidence: <Separate actual record, or not performed>
````

## Result states

| State | Meaning |
| --- | --- |
| PASSED | Expected behavior demonstrated for the recorded scope/environment. |
| FAILED | Observed result contradicts the criterion or check. |
| SKIPPED | Explicitly skipped, not run by decision, or outside this scope; state the reason and relevance. |
| BLOCKED | Required policy, evidence, prerequisite, environment, or successful run is missing, incomplete, unverified, or cancelled. |

Do not label a skipped check PASSED. Record flaky or inconsistent observations explicitly rather than hiding them through retries.

## Exact identity and reproducibility

Record full candidate SHA, actual environment, check command/scenario, and supporting artifacts. CI head identity must match the relevant candidate; results from earlier source do not automatically validate later metadata/code changes.

A dirty working tree can differ from its recorded commit. Identify relevant pending changes instead of implying the commit alone describes what was tested. Preserve unrelated work and keep secrets out of logs.

## Repeatable exact-candidate collection

Use [the read-only collector](../../../../scripts/collect_release_evidence.py) with Python 3.10+ and Git in a complete clone, after the intended integrated commit and its main push CI have completed. Run from the repository root; replace the placeholders with the actual full source SHA and previous published stable tag. Fetch complete history first if the clone is shallow.

```sh
git fetch --tags origin
git rev-parse origin/main
python -B -m unittest discover -s scripts -p 'test_*.py'
python scripts/collect_release_evidence.py --candidate FULL_SOURCE_SHA --baseline vX.Y.Z
```

If a new version/tag has genuinely been selected, supply `--proposed-tag vX.Y.Z` as a read-only comparison. The script does not create, move, push, or publish tags, alter releases, or deploy. It checks observed local/remote tags and visible releases; an authorized owner must confirm non-public draft reservations separately. It reads pinned Git objects (rather than potentially dirty worktree files), verifies baseline ancestry and its identity as the latest observed stable release, records exact lockfile/source identities and version alignment, checks remote main and stable publication identity, and obtains exact main push run, attempt, job, and step states from the public GitHub REST API. Browser evidence retention additionally requires observed nonempty, unexpired artifact metadata from the matching run; a successful upload step alone is insufficient. It does not silently substitute an earlier success or a PR run. A local `GITHUB_TOKEN` may be supplied for rate limits; do not paste it into notes or commit it. An unavailable query yields a BLOCKED observation, not a presumed pass. No secrets or dependencies need be downloaded by this collector.

Capture its Markdown output in an explicitly dated [candidate record](README.md) if a record is needed, then add manual scope/compatibility, approval, and target environment assessments. A nonzero exit indicates missing/failed collection checks or invalid inputs; zero establishes only the specified automatic evidence, never release approval. A stored record refers to the source SHA tested **before** its own later documentation commit. Rerun against the exact integrated source to be published if any changes follow. Update the collector's explicit workflow/job/step mappings when actual CI definitions change; absent expected steps fail closed.

## Automated check evidence

| Area | Typical KanbanFlow evidence | Limit |
| --- | --- | --- |
| Backend | php artisan test, counts, result, relevant assertions. | [SQLite test configuration](../../../../backend/phpunit.xml) does not prove MySQL contention. |
| Frontend lint and session regression | npm run lint and npm test results. | Static and controlled session checks do not establish runtime behavior. |
| Type/build | npm run build result and relevant output. | Build success does not prove accessibility or production operation. |
| CI | Exact main push run, attempt, job and critical step states. | [Application workflow](../../../../.github/workflows/ci.yml), [isolated MySQL workflow](../../../../.github/workflows/mysql-isolated-verification.yml), [browser acceptance workflow](../../../../.github/workflows/browser-acceptance.yml) and [documentation workflow](../../../../.github/workflows/docs.yml) cover separate boundaries; none proves production deployment. |

Counts are context rather than complete requirement coverage. Historical results in [release records](README.md) must stay identified as historical.

## Runtime evidence

Select affected journeys and failure boundaries:

- Authentication, expired sessions, and configured origins/cookies.
- Direct/nested-resource permission denials and private visibility.
- Task creation, assignment, movement, WIP rejection, and state after refresh.
- Failed optimistic mutations, rollback, and retry feedback.
- Keyboard focus/dialogs/movement, narrow layouts, and themes.
- Comments, notifications, activity, and analytics refresh.

Record steps, expected/actual results, browser/environment, and evidence. Screenshots are useful for visual claims but do not establish persistence or authorization alone.

## Concurrency and recovery evidence

Use isolated authorized data for MySQL contention, stale-state, and recovery experiments. Record competing operations, accepted/rejected results, final stored invariants, and cleanup boundaries.

Do not perform unapproved production writes or destructive restore tests to fill a record. Build/SQLite checks cannot substitute for database contention or restore evidence.

## Documentation verification

Check relative links, moved paths, claim accuracy, inline/standalone PlantUML equality, successful rendering, and preview readability. Link validation proves references exist, not that their claims are semantically correct.

Use [documentation traceability](../../01-Project-Planning/Reference/Project-Management/documentation-traceability.md).

## Known issues and review decisions

The dated DEC-003/PB-001 correction records the owner-only enforcement and closes the historical remove/re-add loophole; verify relevant authorization behavior for any later candidate. A general passing suite does not by itself prove absence of a new regression.

Record residual security, integrity, operational, and usability risks with impact and next action. Review decisions must be actual decisions; do not fabricate acceptance of a gap.

Use the [quality plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md) and [risk criteria](../../01-Project-Planning/Reference/Project-Definition/risks-and-success-criteria.md).

## Publication and deployment boundaries

Verification completion does not automatically authorize tag publication or deployment. Follow the [release checklist](release-checklist.md) and [pipeline](../../01-Project-Planning/Reference/Project-Management/release-pipeline.md).

When publication occurs, verify tag identity, release notes/state, and actual remote results. Deployment and recovery evidence remain separate environment-specific records.

## Maintenance

Update this template when tooling, evidence practices, or release criteria change. Keep actual verification records attached to their exact source/environment and preserve historical outcomes. Synchronize PlantUML source and preview.

## PlantUML diagram

![KanbanFlow verification evidence record](diagrams/verification-template.png)

[Editable source](diagrams/verification-template.puml)

```plantuml
@startuml
title KanbanFlow Verification Evidence Record
start
:Record exact candidate and environment;
:Map acceptance criteria to relevant checks;
:Execute authorized checks and capture results;
:Classify pass, fail, blocked, not run, or not applicable;
:Record evidence links and residual risks;
if (Required criteria demonstrated?) then (yes)
 :Record readiness review outcome;
else (no)
 :Keep verification incomplete;
 :Record next action and rerun affected checks;
endif
stop
@enduml
```
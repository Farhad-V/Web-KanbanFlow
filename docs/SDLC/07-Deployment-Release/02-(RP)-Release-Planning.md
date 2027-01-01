# Release Planning (RP)

[Phase index](README.md) · [SDLC map](../DELIVERABLES.md)

> **Verified source baseline:** main commit [b1e53e6374622572c3009f4534f10ee61318c069](https://github.com/Farhad-V/Web-KanbanFlow/commit/b1e53e6374622572c3009f4534f10ee61318c069), January 1, 2027. Evidence refers to that exact historical execution; this document specifies work and does not itself execute tests or authorize deployment.

## Release scope, version and exact evidence

The published historical stable baseline documented in [v1.2.0](Release-History/v1.2.0.md) was a compatible interface release. [Candidate evidence 469791aa9689](Release-History/candidates/469791aa9689.md) records December 31 exact previous CI, version/tag observations and unresolved new tag/version or target. It is not the current main SHA. The current frontend package version is 1.2.0; source publication, Git tag, GitHub Release and production rollout are distinct actions. The documentation revision does not choose a new version, create tags or publish an application release.

| Required check | Current exact source baseline |
| --- | --- |
| CI source suite | [Continuous Integration](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533): backend 164 passed/473 assertions, frontend 13 tests plus lint/build |
| MySQL contention / recovery | [Isolated MySQL Verification](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470): six true contention schedules, exact 19 restored tables and application assertions |
| Browser acceptance | [Isolated browser acceptance](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536): one protected Chromium/MySQL sequential journey passed |
| Documentation | [Documentation checks](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198502): local links/preview source and published-release references checked |
| Product release approval, target upgrade, live endpoint verification | Not established; separate authorized gate |

## Candidate definition and dependencies

Select exact candidate SHA after PR CI and compare final main SHA/CI separately. Compare against intended previous release: change inventory must include backend routes/policies, migrations, data compatibility, configuration, client/public build artifacts, dependency manifests and lockfiles, documentation and tests. Verify actual selected tag and package/lockfile/changelog metadata alignment (do not silently change versions to resolve a conflict). For a planned release, build from committed dependencies, retain source/build artifact digest and review notes with scope and known limitations. No SBOM/advisory assessment or compatibility conclusion follows from lockfile presence alone.

## Proposed go/no-go release gates

| Gate | Required evidence | Decision if unmet |
| --- | --- | --- |
| Scope and version | Approved changes and known exclusions; exact candidate; lockfile/version consistency; unused proposed tag confirmed | Block publication |
| Verification | Exact candidate checks accepted by risk; pre/postmerge runs distinguish source identity | Investigate failure/blocked/skip; do not substitute historical pass |
| Migration/target | Approved target, effective config, migration status/diff, upgrade strategy and impact assessment | Block deployment; require separate authorization |
| Recovery | Compatible backup/restore, key/config and known-good previous source/assets, tested isolated recovery | Block live mutation where recovery unresolved |
| User and security | Target session, actual role/ancestry/WIP, private boundaries, responsive functionality, defects disposition | Block material integrity/security or severe usability problems |
| Sign-off | Release owner/operator, planned window, communication, verification and rollback authority | No implicit approval |

CI and published source may be green while target is blocked. Release approval records candidate, target, impact, actual tests, skipped cases, owner, residual risks, decision date and follow-up. Do not invent dates, deadlines, commitments, stakeholder approvals or operational contacts.

![Release and upgrade readiness gates](diagrams/release-and-upgrade-runbook.png)

*Planning or operational procedure; production execution and approval are not asserted.* [Editable PlantUML source](diagrams/release-and-upgrade-runbook.puml).

## Release artifact and rollback planning

Preserve prior compatible source and frontend build output, actual environment configuration (secret values held privately), protected key and database backup at a known recovery point. Check migration compatibility in both directions; code rollback is not data rollback. For breaking schema/data changes, rehearse a compatible restore/migration strategy on a disposable target and obtain separate approval for destructive recovery. No routine rollback of production database may be assumed.

## Release communication draft data (not sent)

Planned release record should contain product version/tag (unselected), candidate SHA, change summary, changed dependencies/data/permissions and affected users, exact verification links, known limitations, target/window (not selected), operator/approval (unassigned), backup and rollback reference, smoke result and post-release next action. Historical published release notes must remain immutable evidence rather than being retroactively rewritten as new production results.

## Source and verification references

- [RELEASE READINESS](Reference/Evidence-Summaries/01-Release/RELEASE-READINESS.md)
- [release checklist](Release-History/release-checklist.md)
- [469791aa9689](Release-History/candidates/469791aa9689.md)

**Status:** source-grounded consolidated deliverable. Referenced historical evidence applies to its exact candidate and environment; the document itself is neither new execution evidence nor release authorization.

# KanbanFlow Business Rules Catalog

> **Policy amendment (2026-10-10):** Membership mutations are now owner-only; DEC-003/PB-001's bypass is fixed. Current guidance below reflects this rule; historical records retain their original scope. See [QA corrections](../../06-Testing/Reference/qa-corrections-2026-10-10.md) for the selected rule and regression evidence.

This catalog organizes documented domain rules and open policy boundaries. It is not a complete endpoint matrix or proof that every rule has fresh runtime evidence.

| Rule area | Documented boundary | Analysis focus |
| --- | --- | --- |
| Workspace access | Current membership defines the viewing context | Removal, role changes, and direct requests |
| Private boards | Creator/current owner/manager access additionally requires membership | Nested tasks/comments and aggregate exposure |
| Member-role updates | Direct role changes use owner-only policy | Add/remove operations also enforce owner-only authority |
| Task movement | Valid ancestry, authorization, ordering, and applicable WIP constraints | Rejection, persistence, and stale state |
| Ordered resources | Allocation/movement/deletion preserve applicable ordered positions | Locking and database contention |
| Comments | Authorship does not override revoked board/workspace access | Combined controller and policy guards |
| Analytics | Accepted affected mutations refresh scoped summaries | Private-data filtering and cache invalidation |

## Rule record

```text
Rule identifier and requirement:
Current implementation/source revision:
Actor and preconditions:
Accepted/rejected behavior:
Policy decision or unresolved question:
Affected records and operations:
Verification evidence or pending:
```

Use actual source and [roles requirements](../../02-Requirements-Engineering/Reference/roles-and-use-cases.md) before expanding permission claims. Rules for restore/force-delete in a policy do not prove a corresponding user-facing endpoint exists.

## Rule catalog and sources

BR references are local documentation identifiers, not issue numbers or completed verification. Source inspection supports the descriptions below; runtime acceptance still needs candidate evidence. Read policies with controller/request guards rather than treating any single method as the entire endpoint rule.

| ID | Rule | Source/context | Relevant edge case |
| --- | --- | --- | --- |
| BR-01 | Workspace viewing checks current membership | [WorkspacePolicy](../../../../backend/app/Policies/WorkspacePolicy.php) | Removed membership and direct resource requests |
| BR-02 | Workspace update/delete policy checks ownership | WorkspacePolicy | Ownership differs from merely having a manager role |
| BR-03 | Member additions/removals and role changes are owner-only | WorkspacePolicy and [member controller](../../../../backend/app/Http/Controllers/Api/WorkspaceMemberController.php) | Manager add/remove rejected under DEC-003 |
| BR-04 | Project viewing checks membership; update/delete policy allows owner/manager | [ProjectPolicy](../../../../backend/app/Policies/ProjectPolicy.php) | Cross-workspace ancestry and surrounding guards |
| BR-05 | Board access uses current membership and visibility; private access adds creator/owner/manager conditions | [Board model](../../../../backend/app/Models/Board.php) and [BoardPolicy](../../../../backend/app/Policies/BoardPolicy.php) | Former creator membership revoked; ordinary private-board access rejected |
| BR-06 | Board update/delete policy first requires visibility, then owner/manager authorization | BoardPolicy | A role does not override missing view access |
| BR-07 | Nested task operations validate resource context and applicable board authorization | [TaskController](../../../../backend/app/Http/Controllers/Api/TaskController.php) | Mismatched ancestry and stale resource state |
| BR-08 | WIP enforcement concerns active tasks where `completed_at` is null | TaskController acceptance helper | Null limit disables this helper's limit check; completed task bypasses its active-task acceptance check |
| BR-09 | Ordered task allocation/movement uses relevant parent/task locks and rechecks state | TaskController | Stale movement/update/delete and competing requests |
| BR-10 | Ordered columns and deletion normalization need scoped integrity | [ColumnController](../../../../backend/app/Http/Controllers/Api/ColumnController.php) | Interior deletion and concurrent allocation |
| BR-11 | Comment actions require combined ancestry, board access, and action rules | [CommentController](../../../../backend/app/Http/Controllers/Api/TaskCommentController.php) and [comment policy](../../../../backend/app/Policies/TaskCommentPolicy.php) | Authorship does not bypass revoked endpoint access |
| BR-12 | Analytics must respect permitted resources; affected project mutations refresh cached summaries | [AnalyticsController](../../../../backend/app/Http/Controllers/Api/WorkspaceAnalyticsController.php) and documented frontend behavior | Restricted data and stale visible totals |

Policy restore/force-delete methods do not establish available routes or UI actions. Do not infer a complete permission matrix, numerical field limits, or deletion cascades from this summary.

## WIP and ordering interpretation

The inspected task acceptance helper counts active tasks using null `completed_at`, returns without a WIP check when the limit is null, and returns for a completed task. A change must assess each calling path, including creation, movement, and completion changes; the helper alone does not describe every route's behavior.

Specify the accepted destination, position, relevant capacity state, and persisted result. Check rejected movement and visible rollback separately from reload persistence. A correctly restored card does not by itself prove correct stored ordering.

Locking source indicates intended serialization boundaries, not proof of all database interleavings. SQLite regressions do not establish MySQL contention behavior. Use relevant isolated checks and record the tested revision and limitations.

## Distinguish rule status from evidence

| Record type | Meaning |
| --- | --- |
| Current source rule | Inspected implementation at its stated scope |
| Intended policy | Agreed rule with an owning decision reference |
| Proposed change | Candidate rule requiring agreement/refinement |
| Known defect | Current behavior conflicts with an intended boundary |
| Verification result | Actual check at an identified candidate/environment |

Membership additions, removals, and role changes are owner-only under DEC-003/PB-001; the 2026-10-10 correction closes the manager remove/re-add bypass. Owner-only add/remove enforcement also rejects the indirect path.

## Detailed rule and exception record

```text
BR reference and owning requirement:
Inspected source revision and references:
Rule status and actual decision reference:
Actor, membership, visibility, and resource ancestry:
Trigger and accepted persisted outcome:
Rejected conditions and recovery:
Exceptions and their source/rationale:
Dependencies and known defects:
Acceptance criteria and verification approach:
Actual result/evidence or pending:
Next action and agreed owner, or unassigned:
```

Record exceptions explicitly rather than treating them as universal permissions. Unknown rule details remain questions. Local identifiers do not imply a scheduled implementation item or performed check.

## Rule-to-check matrix

| Rule/criterion | Scenario | Expected result | Candidate/environment | Evidence state and gap |
| --- | --- | --- | --- | --- |
| Actual BR/criterion | Specific actor/input/resource condition | Observable accepted/rejected result | Exact revision or pending | Pass / Fail / Blocked / Not run / justified Not applicable |

Use the [verification template](../../07-Deployment-Release/Release-History/verification-template.md) and [quality plan](../../01-Project-Planning/Reference/Project-Management/quality-and-risk-plan.md). Include direct requests, nested/aggregate data exposure, removal, stale state, and contention where relevant. Historical tests do not verify a new candidate.

## Change impact and handoff

When changing a rule, assess affected actors, UI affordances, server guards, data integrity, failure feedback, and compatibility. Link the actual policy decision and acceptance criteria before dependent implementation. A bounded investigation can clarify options without choosing policy silently.

Keep [domain model](domain-model.md), [data flow](data-flow-diagram.md), and [lifecycle analysis](data-classification-and-lifecycle.md) consistent with their owning sources. Use [traceability](../../01-Project-Planning/Reference/Project-Management/traceability.md) to connect needs, decisions, implementation, and checks.

## Maintenance checklist

- Rules identify source or actual policy rather than inferred actor responsibilities.
- Accepted, rejected, and exception paths are explicit.
- Known loopholes and unresolved decisions remain visible.
- Source descriptions and runtime evidence are distinguished.
- Changes preserve decision context and superseded references.
- Required gaps prevent false completion claims.

Record material changes and their impact; repair source links when files move. Keep secrets and unnecessary personal data out of examples. Rule agreement, implementation completion, release publication, and deployment remain separate events.

## Review

Record proposed changes separately from current rules. Keep DEC-003/PB-001 visible for membership enforcement. Link criteria to [acceptance guidance](../../02-Requirements-Engineering/Reference/validation-and-acceptance-criteria.md), and preserve superseded rules with decision context.

## Related guidance

See the [analysis index](../README.md), [requirements](../../02-Requirements-Engineering/README.md), [design](../../04-System-Design/README.md), and [diagram guide](../../../diagram-guide.md). Keep proposed behavior, inspected source, and actual check results distinct.

## PlantUML diagram

![KanbanFlow Business Rules Catalog](../Diagrams/business-rules-catalog.png)

[PlantUML source](../Diagrams/business-rules-catalog.puml)

```plantuml
@startuml
skinparam backgroundColor #0B1422
skinparam defaultFontName SansSerif
skinparam defaultFontColor #E8F3FF
skinparam defaultFontSize 14
skinparam shadowing false
skinparam ArrowColor #7DD3FC
skinparam ArrowFontColor #DCEBFA
skinparam lineColor #7DD3FC
skinparam stereotypeFontColor #E8F3FF
skinparam TitleFontColor #67E8F9
skinparam CaptionFontColor #A5C3DF
skinparam noteBackgroundColor #24384F
skinparam noteBorderColor #FBBF24
skinparam noteFontColor #F1F7FF
skinparam packageBackgroundColor #122237
skinparam packageBorderColor #60A5FA
skinparam packageFontColor #93C5FD
skinparam actorBorderColor #67E8F9
skinparam actorFontColor #E7F5FF
skinparam usecaseBackgroundColor #163C4A
skinparam usecaseBorderColor #67E8F9
skinparam usecaseFontColor #F3FAFF
skinparam classBackgroundColor #18364F
skinparam classBorderColor #60A5FA
skinparam classFontColor #F1F7FF
skinparam classAttributeFontColor #D9EAFE
skinparam classStereotypeFontColor #93C5FD
skinparam classFontStyle bold
skinparam componentBackgroundColor #173E4A
skinparam componentBorderColor #67E8F9
skinparam componentFontColor #F2F9FF
skinparam rectangleBackgroundColor #1A344D
skinparam rectangleBorderColor #60A5FA
skinparam rectangleFontColor #EAF6FF
skinparam databaseBackgroundColor #40304D
skinparam databaseBorderColor #C084FC
skinparam databaseFontColor #F6EAFE
skinparam nodeBackgroundColor #18364F
skinparam nodeBorderColor #60A5FA
skinparam nodeFontColor #EAF6FF
skinparam artifactBackgroundColor #174A43
skinparam artifactBorderColor #5EEAD4
skinparam artifactFontColor #F0FDFA
skinparam activityBackgroundColor #163C4A
skinparam activityBorderColor #67E8F9
skinparam activityFontColor #F0FAFF
skinparam activityDiamondBackgroundColor #4B3651
skinparam activityDiamondBorderColor #C084FC
skinparam activityDiamondFontColor #FAF0FF
skinparam activityStartColor #5EEAD4
skinparam activityEndColor #5EEAD4
skinparam stateBackgroundColor #1B3C52
skinparam stateBorderColor #7DD3FC
skinparam stateFontColor #EAF6FF
skinparam stateStartColor #5EEAD4
skinparam stateEndColor #5EEAD4
skinparam sequenceParticipantBorderColor #7DD3FC
skinparam sequenceParticipantBackgroundColor #163C4A
skinparam sequenceParticipantFontColor #F3FAFF
skinparam sequenceLifeLineBorderColor #5D85AA
skinparam sequenceArrowColor #7DD3FC
skinparam sequenceArrowFontColor #E8F3FF
skinparam sequenceGroupBorderColor #A78BFA
skinparam sequenceGroupHeaderFontColor #E9D5FF
skinparam sequenceGroupBackgroundColor #20324B
skinparam sequenceDividerBackgroundColor #24384F
skinparam sequenceDividerFontColor #E8F3FF
skinparam responseMessageBelowArrow true
skinparam entityBackgroundColor #18364F
skinparam entityBorderColor #60A5FA
skinparam entityFontColor #EAF6FF
skinparam interfaceBackgroundColor #174A43
skinparam interfaceBorderColor #5EEAD4
skinparam interfaceFontColor #E8F3FF
skinparam legendBackgroundColor #20324B
skinparam legendBorderColor #A78BFA
skinparam legendFontColor #F1F7FF

title KanbanFlow Business Rule Analysis and Verification
start
:Identify rule, owning need, and source baseline; <<#1D4060>>
:Assess actor, resource, accepted and rejected paths; <<#51402C>>
:Record exceptions and known policy gaps; <<#40345C>>
if (Required policy agreed?) then (yes)
 :Link change impact and acceptance checks; <<#1D4060>>
 :Record candidate evidence when executed; <<#174A43>>
else (no)
 :Record next decision or bounded investigation; <<#174A43>>
 :Keep dependent enforcement blocked; <<#51402C>>
endif
:Preserve superseded rules and residual gaps; <<#1D4060>>
stop
@enduml
```

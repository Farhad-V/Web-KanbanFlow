# SDLC expansion and contextual diagram verification

**Verified baseline:** b1e53e6374622572c3009f4534f10ee61318c069, January 1, 2027. This record verifies the documentation revision, not deployment or new product behavior.

## Canonical deliverables

Word counts are whitespace-based including Markdown table cells; section counts count level-two headings. These measures establish completeness coverage, not independent product approval.

| Deliverable | Previous words | Revised words | Revised sections |
|---|---:|---:|---:|
| [Project Charter (PC)](../../01-Project-Planning/01-%28PC%29-Project-Charter.md) | 104 | 807 | 6 |
| [Scope Statement and Work Breakdown Structure (SS-WBS)](../../01-Project-Planning/02-%28SS-WBS%29-Scope-Statement-and-Work-Breakdown-Structure.md) | 104 | 640 | 5 |
| [Schedule and Budget Plan (SBP)](../../01-Project-Planning/03-%28SBP%29-Schedule-and-Budget-Plan.md) | 99 | 552 | 5 |
| [Risk Quality and Communication Plan (RQCP)](../../01-Project-Planning/04-%28RQCP%29-Risk-Quality-and-Communication-Plan.md) | 105 | 875 | 4 |
| [Business Requirements Specification (BRS)](../../02-Requirements-Engineering/01-%28BRS%29-Business-Requirements-Specification.md) | 94 | 449 | 4 |
| [Stakeholder Requirements Specification (StRS)](../../02-Requirements-Engineering/02-%28StRS%29-Stakeholder-Requirements-Specification.md) | 95 | 825 | 6 |
| [System Requirements Specification (SyRS)](../../02-Requirements-Engineering/03-%28SyRS%29-System-Requirements-Specification.md) | 100 | 988 | 5 |
| [Software Requirements Specification (SRS)](../../02-Requirements-Engineering/04-%28SRS%29-Software-Requirements-Specification.md) | 96 | 1478 | 7 |
| [Requirements Traceability Matrix (RTM)](../../02-Requirements-Engineering/05-%28RTM%29-Requirements-Traceability-Matrix.md) | 97 | 747 | 5 |
| [Product Backlog (PB)](../../02-Requirements-Engineering/06-%28PB%29-Product-Backlog.md) | 92 | 546 | 4 |
| [Feasibility Study (FS)](../../03-System-Analysis/01-%28FS%29-Feasibility-Study.md) | 106 | 488 | 4 |
| [Current System Analysis (CSA)](../../03-System-Analysis/02-%28CSA%29-Current-System-Analysis.md) | 97 | 574 | 5 |
| [Process and Data Models (PDM)](../../03-System-Analysis/03-%28PDM%29-Process-and-Data-Models.md) | 107 | 931 | 6 |
| [System Proposal (SP)](../../03-System-Analysis/04-%28SP%29-System-Proposal.md) | 96 | 514 | 5 |
| [High-Level Design (HLD)](../../04-System-Design/01-%28HLD%29-High-Level-Design.md) | 92 | 1393 | 7 |
| [Low-Level Design (LLD)](../../04-System-Design/02-%28LLD%29-Low-Level-Design.md) | 99 | 1758 | 6 |
| [User Experience Design (UX)](../../04-System-Design/03-%28UX%29-User-Experience-Design.md) | 98 | 1134 | 6 |
| [User Interface Design (UI)](../../04-System-Design/04-%28UI%29-User-Interface-Design.md) | 91 | 1096 | 5 |
| [Backend Foundation and Data (BFD)](../../05-Implementation/01-%28BFD%29-Backend-Foundation-and-Data.md) | 96 | 1040 | 5 |
| [Backend Features (BE)](../../05-Implementation/02-%28BE%29-Backend-Features.md) | 81 | 1269 | 6 |
| [UI Foundation (UIF)](../../05-Implementation/03-%28UIF%29-UI-Foundation.md) | 90 | 969 | 5 |
| [Frontend Features (FE)](../../05-Implementation/04-%28FE%29-Frontend-Features.md) | 92 | 1133 | 6 |
| [Planning and Integration (PI)](../01-%28PI%29-Planning-and-Integration.md) | 92 | 985 | 6 |
| [System and Acceptance (SA)](../02-%28SA%29-System-and-Acceptance.md) | 102 | 1277 | 6 |
| [Performance and Security (PS)](../03-%28PS%29-Performance-and-Security.md) | 93 | 1490 | 6 |
| [User Experience (UX)](../04-%28UX%29-User-Experience.md) | 88 | 846 | 7 |
| [Production Preparation (PP)](../../07-Deployment-Release/01-%28PP%29-Production-Preparation.md) | 134 | 780 | 4 |
| [Release Planning (RP)](../../07-Deployment-Release/02-%28RP%29-Release-Planning.md) | 99 | 683 | 6 |
| [Production Release (PR)](../../07-Deployment-Release/03-%28PR%29-Production-Release.md) | 107 | 889 | 4 |
| [Go Live and Handover (GLH)](../../07-Deployment-Release/04-%28GLH%29-Go-Live-and-Handover.md) | 111 | 686 | 4 |
| [Monitoring and Reliability (MR)](../../08-Maintenance-Evolution/01-%28MR%29-Monitoring-and-Reliability.md) | 97 | 752 | 4 |
| [Corrective and Preventive (CP)](../../08-Maintenance-Evolution/02-%28CP%29-Corrective-and-Preventive.md) | 95 | 657 | 4 |
| [Support and Incidents (SI)](../../08-Maintenance-Evolution/03-%28SI%29-Support-and-Incidents.md) | 100 | 768 | 5 |
| [Adaptive and Improvements (AI)](../../08-Maintenance-Evolution/04-%28AI%29-Adaptive-and-Improvements.md) | 93 | 712 | 4 |

Overall: 3,342 → 30,731 words across the exact 34 numbered deliverables.

## Requirements and verified behavior

- Preserved catalog rows: FR 14, NFR 12, SP 10, SC 10, R 9, UC 9, ST 6, BR 12 and PB 4; acceptance/traceability distinguishes implementation, historical results and pending decisions. Test documents retain 14 MA, 15 SEC and 6 UI case IDs.

- Exact pre-expansion main candidate: [CI run 53062198533](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198533) 164 backend tests/473 assertions, 13 frontend session tests, lint and build; [isolated MySQL 53062198470](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198470) six genuine contention schedules and 19-table backup/restore; [browser 53062198536](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198536) one sequential protected Chromium journey; [documentation 53062198502](https://github.com/Farhad-V/Web-KanbanFlow/actions/runs/53062198502) checks passed. These exact historical candidate runs are not production sign-off, real-user acceptance, or performance/load certification.

## Source and visual consistency

- 125 existing PlantUML sources and original matched previews restyled and rendered at original paths. All 125 model statements match original after stripping only style parameters and visual color annotations. 122 PNG source-freshness checks and 3 formal SVGs retain real renderer metadata; 122 preexisting embedded source blocks synchronized with the standalone source. All non-PlantUML visual assets retained unchanged.

- Three new diagrams are source-backed actor use cases, task state and explicitly proposed system evolution. Total 128 editable diagram/preview pairs. Modern PlantUML 1.2026.10 source metadata is validated by the document checker (legacy support retained, stale-source test added).

- 41 contextual inline models in the numbered deliverables: 38 relocated from their previous preview owner with links retained and 3 new. 130 total PNG/SVG inline occurrences across root README and docs; 130 distinct assets, zero repeated inline asset paths. No separate diagram gallery in numbered deliverables. Supporting reference diagrams remain where they are and remain accessible by links.

| Model | Canonical inline owner | Relevant section |
|---|---|---|
| [project-problem-statement](../../01-Project-Planning/Reference/Project-Definition/diagrams/project-problem-statement.png) | [01-(PC)-Project-Charter](../../01-Project-Planning/01-%28PC%29-Project-Charter.md) | Product need, outcome and scope |
| [scope-boundary-diagram](../../01-Project-Planning/Reference/Project-Definition/diagrams/scope-boundary-diagram.png) | [02-(SS-WBS)-Scope-Statement-and-Work-Breakdown-Structure](../../01-Project-Planning/02-%28SS-WBS%29-Scope-Statement-and-Work-Breakdown-Structure.md) | Scope baseline |
| [milestones](../../01-Project-Planning/Reference/Project-Management/diagrams/milestones.png) | [03-(SBP)-Schedule-and-Budget-Plan](../../01-Project-Planning/03-%28SBP%29-Schedule-and-Budget-Plan.md) | Historical milestone gates |
| [quality-and-risk-plan](../../01-Project-Planning/Reference/Project-Management/diagrams/quality-and-risk-plan.png) | [04-(RQCP)-Risk-Quality-and-Communication-Plan](../../01-Project-Planning/04-%28RQCP%29-Risk-Quality-and-Communication-Plan.md) | Quality gates and communication plan |
| [overview-and-goals](../../01-Project-Planning/Reference/Project-Definition/diagrams/overview-and-goals.png) | [01-(BRS)-Business-Requirements-Specification](../../02-Requirements-Engineering/01-%28BRS%29-Business-Requirements-Specification.md) | Business problem and service outcomes |
| [current-role-use-cases-dark](../../02-Requirements-Engineering/Diagrams/current-role-use-cases-dark.svg) | [02-(StRS)-Stakeholder-Requirements-Specification](../../02-Requirements-Engineering/02-%28StRS%29-Stakeholder-Requirements-Specification.md) | Stakeholder actors and access boundaries |
| [functional-requirements](../../02-Requirements-Engineering/Diagrams/functional-requirements.png) | [04-(SRS)-Software-Requirements-Specification](../../02-Requirements-Engineering/04-%28SRS%29-Software-Requirements-Specification.md) | Functional requirements — full active catalog |
| [traceability](../../01-Project-Planning/Reference/Project-Management/diagrams/traceability.png) | [05-(RTM)-Requirements-Traceability-Matrix](../../02-Requirements-Engineering/05-%28RTM%29-Requirements-Traceability-Matrix.md) | Traceability mechanics and evidence codes |
| [product-backlog](../../01-Project-Planning/Reference/Project-Management/diagrams/product-backlog.png) | [06-(PB)-Product-Backlog](../../02-Requirements-Engineering/06-%28PB%29-Product-Backlog.md) | Existing product backlog and item state |
| [analysis](../../03-System-Analysis/Diagrams/analysis.png) | [01-(FS)-Feasibility-Study](../../03-System-Analysis/01-%28FS%29-Feasibility-Study.md) | Go/no-go logic |
| [project-context-diagram](../../01-Project-Planning/Reference/Project-Definition/diagrams/project-context-diagram.png) | [02-(CSA)-Current-System-Analysis](../../03-System-Analysis/02-%28CSA%29-Current-System-Analysis.md) | Current system context and actors |
| [data-flow-diagram](../../03-System-Analysis/Diagrams/data-flow-diagram.png) | [03-(PDM)-Process-and-Data-Models](../../03-System-Analysis/03-%28PDM%29-Process-and-Data-Models.md) | Logical data flow and hierarchy |
| [domain-model](../../03-System-Analysis/Diagrams/domain-model.png) | [03-(PDM)-Process-and-Data-Models](../../03-System-Analysis/03-%28PDM%29-Process-and-Data-Models.md) | Current domain model and state constraints |
| [current-task-state-dark](../../03-System-Analysis/Diagrams/current-task-state-dark.svg) | [03-(PDM)-Process-and-Data-Models](../../03-System-Analysis/03-%28PDM%29-Process-and-Data-Models.md) | Workflow and task movement process |
| [proposed-system-evolution-dark](../../03-System-Analysis/Diagrams/proposed-system-evolution-dark.svg) | [04-(SP)-System-Proposal](../../03-System-Analysis/04-%28SP%29-System-Proposal.md) | Target proposal and alternatives |
| [uml-component](../../04-System-Design/Diagrams/uml-component.svg) | [01-(HLD)-High-Level-Design](../../04-System-Design/01-%28HLD%29-High-Level-Design.md) | System context and architectural components |
| [uml-deployment](../../04-System-Design/Diagrams/uml-deployment.svg) | [01-(HLD)-High-Level-Design](../../04-System-Design/01-%28HLD%29-High-Level-Design.md) | Execution environments and deployment boundary |
| [authentication-and-authorization](../../04-System-Design/Diagrams/authentication-and-authorization.png) | [02-(LLD)-Low-Level-Design](../../04-System-Design/02-%28LLD%29-Low-Level-Design.md) | Authentication and authorization request contract |
| [data-model-and-erd](../../04-System-Design/Diagrams/data-model-and-erd.png) | [02-(LLD)-Low-Level-Design](../../04-System-Design/02-%28LLD%29-Low-Level-Design.md) | Physical data model and relational invariants |
| [uml-sequence](../../04-System-Design/Diagrams/uml-sequence.svg) | [02-(LLD)-Low-Level-Design](../../04-System-Design/02-%28LLD%29-Low-Level-Design.md) | Ordering and WIP transaction design |
| [resume-update-sequence-diagram](../../04-System-Design/Diagrams/resume-update-sequence-diagram.png) | [02-(LLD)-Low-Level-Design](../../04-System-Design/02-%28LLD%29-Low-Level-Design.md) | REST interface inventory |
| [site-map](../../04-System-Design/Diagrams/site-map.png) | [03-(UX)-User-Experience-Design](../../04-System-Design/03-%28UX%29-User-Experience-Design.md) | Navigation and feedback design |
| [editor-interaction-flow](../../04-System-Design/Diagrams/editor-interaction-flow.png) | [03-(UX)-User-Experience-Design](../../04-System-Design/03-%28UX%29-User-Experience-Design.md) | Board interaction and accessibility |
| [development-workflow](../../05-Implementation/Diagrams/development-workflow.png) | [01-(BFD)-Backend-Foundation-and-Data](../../05-Implementation/01-%28BFD%29-Backend-Foundation-and-Data.md) | Reproducible local developer commands |
| [authorization-decision-flow](../../04-System-Design/Diagrams/authorization-decision-flow.png) | [02-(BE)-Backend-Features](../../05-Implementation/02-%28BE%29-Backend-Features.md) | Authentication and access-control implementation |
| [repository-layout](../../04-System-Design/Diagrams/repository-layout.png) | [03-(UIF)-UI-Foundation](../../05-Implementation/03-%28UIF%29-UI-Foundation.md) | Dependency and module foundation |
| [error-handling-design](../../04-System-Design/Diagrams/error-handling-design.png) | [04-(FE)-Frontend-Features](../../05-Implementation/04-%28FE%29-Frontend-Features.md) | UX/error acceptance matrix |
| [verification-layers](../Diagrams/verification-layers.png) | [01-(PI)-Planning-and-Integration](../01-%28PI%29-Planning-and-Integration.md) | Test planning and STLC gates |
| [automated-test-inventory](../Diagrams/automated-test-inventory.png) | [01-(PI)-Planning-and-Integration](../01-%28PI%29-Planning-and-Integration.md) | Exact baseline automated execution evidence |
| [manual-acceptance-checklist](../Diagrams/manual-acceptance-checklist.png) | [02-(SA)-System-and-Acceptance](../02-%28SA%29-System-and-Acceptance.md) | Proposed acceptance protocol for a release target |
| [security-regression-matrix](../Diagrams/security-regression-matrix.png) | [03-(PS)-Performance-and-Security](../03-%28PS%29-Performance-and-Security.md) | Security scope and regression case catalogue |
| [ui-and-accessibility-design](../../04-System-Design/Diagrams/ui-and-accessibility-design.png) | [04-(UX)-User-Experience](../04-%28UX%29-User-Experience.md) | Proposed contextual UI verification plan |
| [deployment-architecture](../../07-Deployment-Release/diagrams/deployment-architecture.png) | [01-(PP)-Production-Preparation](../../07-Deployment-Release/01-%28PP%29-Production-Preparation.md) | Environment prerequisites and deployment topology |
| [release-and-upgrade-runbook](../../07-Deployment-Release/diagrams/release-and-upgrade-runbook.png) | [02-(RP)-Release-Planning](../../07-Deployment-Release/02-%28RP%29-Release-Planning.md) | Proposed go/no-go release gates |
| [upgrade-activity](../../07-Deployment-Release/diagrams/upgrade-activity.png) | [03-(PR)-Production-Release](../../07-Deployment-Release/03-%28PR%29-Production-Release.md) | Proposed controlled production runbook (not executed) |
| [backup-recovery-activity](../../07-Deployment-Release/diagrams/backup-recovery-activity.png) | [03-(PR)-Production-Release](../../07-Deployment-Release/03-%28PR%29-Production-Release.md) | Backup and recovery decision |
| [workflow](../../07-Deployment-Release/diagrams/workflow.png) | [04-(GLH)-Go-Live-and-Handover](../../07-Deployment-Release/04-%28GLH%29-Go-Live-and-Handover.md) | Go-live readiness and handover package (proposed) |
| [monitoring-and-incident-response](../../08-Maintenance-Evolution/diagrams/monitoring-and-incident-response.png) | [01-(MR)-Monitoring-and-Reliability](../../08-Maintenance-Evolution/01-%28MR%29-Monitoring-and-Reliability.md) | Proposed monitoring catalogue and signal boundaries |
| [maintenance](../../08-Maintenance-Evolution/diagrams/maintenance.png) | [02-(CP)-Corrective-and-Preventive](../../08-Maintenance-Evolution/02-%28CP%29-Corrective-and-Preventive.md) | Corrective maintenance and defect lifecycle |
| [incident-triage](../../08-Maintenance-Evolution/diagrams/incident-triage.png) | [03-(SI)-Support-and-Incidents](../../08-Maintenance-Evolution/03-%28SI%29-Support-and-Incidents.md) | Triage and response workflow |
| [dependency-and-change-management](../../08-Maintenance-Evolution/diagrams/dependency-and-change-management.png) | [04-(AI)-Adaptive-and-Improvements](../../08-Maintenance-Evolution/04-%28AI%29-Adaptive-and-Improvements.md) | Adaptive change triggers and assessment |

## Scope and reproducibility

The maintained documentation checker validates links, heading anchors, inline PlantUML source parity, all matched preview metadata, exact numbered layout and release navigation. Current rendering uses official PlantUML 1.2026.10, Smetana for retained pairs; new SVG models use the default engine. No application, prototype, CI workflow, production host, provider, or original reference/evidence path was removed or altered except the visual style/source blocks and contextual links described above.

[Deliverables map](../../DELIVERABLES.md) · [Diagram catalogue](../../../diagram-guide.md)

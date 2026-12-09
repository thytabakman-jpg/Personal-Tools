# Personal Tools Knowledge Web

Version: 1.23 | Status: Goal dependency-interface registry refreshed; full registry reconciliation and semantic architecture qualification remains OPEN.

## 1. Purpose and scope

Make the repository navigable as a connected system: identify every maintained file, its responsibility, its relationships, and the consequences of changing it. This web is an architectural index, not a second specification, research archive, execution controller or proof of tool qualification. Follow the linked owner for substantive definitions, implementation and verification evidence.

The [repository goal](../README.md) governs the system: independently usable reasoning and mathematical tools executable in ordinary ChatGPT Python for compatible tasks. The [Tool Documentation Standard](Tool%20Documentation%20Standard.md) governs information ownership and stable paths.

## 2. Relationship types

Treat the web as a directed, labelled graph. A node is a maintained file; an edge is a typed relationship from a source to a target. Distinct edge types must not be conflated.

| Type | Meaning of source → target |
|---|---|
| Runtime | Source imports or invokes target code. Conditional imports are marked. |
| Specification | Source defines the intended contract of target implementation. |
| Verification | Source contains tests of target implementation; coverage may be partial. |
| Governance | Source establishes an organizational or design constraint for target. |
| Navigation | Source indexes or links to target. |
| Semantic | Source uses, supplies or relates a conceptual contract to target, with direction explained explicitly. This does not imply a Python import. |
| Provenance | Source cites historical evidence; it does not require that evidence at runtime. |

File-level adjacency is not evidence of causal or result-sensitive dependence. The source of a runtime edge requires the target for the applicable operation; a specification change can affect code and tests even when no import changes. Keep semantic proposals distinct from realized interfaces.

## 3. Repository-wide map

```mermaid
flowchart TD
    R["README: repository goal"]
    S["Tool Documentation Standard"]
    I["Documentation index"]
    W["Knowledge Web"]
    C["Core specification"]
    CS["Core/core.py"]
    G["GOAL specification"]
    GP["Tools/goal.py"]
    A["Architect specification"]
    AP["Tools/architect.py"]
    M["MultiObject specification"]
    MP["Tools/multiobject.py"]
    P["PD/PDAudit specification"]
    PP["Tools/pd.py"]
    H["Show Me The Math specification"]
    HP["Tools/show_me_the_math.py"]
    RCE["Raise the Ceiling specification"]
    RCP["Tools/raise_the_ceiling.py"]
    RCS["Root Cause specification"]
    RSP["Tools/root_cause.py"]
    INS["Integrity specification"]
    INP["Tools/integrity.py"]
    CON["Consolidate specification"]
    CONP["Tools/consolidate.py"]
    NAM["Name specification"]
    NAMP["Tools/name.py"]
    NAM -->|specifies| NAMP
    T -->|tests| NAMP
    ICCS["ICC specification"]
    ICCP["ICC/icc.py"]
    ICCS -->|specifies| ICCP
    S -->|governance| ICCS
    T -->|tests| ICCP
    REP["Repair specification"]
    REPP["Tools/repair.py"]
    T["Tests: one module per implementation"]
    R -->|governs purpose| S
    R -->|navigation| I
    I -->|navigation| W
    S -->|governance| C
    S -->|governance| G
    S -->|governance| A
    S -->|governance| M
    S -->|governance| P
    S -->|governance| H
    C -->|specifies| CS
    G -->|specifies| GP
    A -->|specifies| AP
    M -->|specifies| MP
    P -->|specifies| PP
    H -->|specifies| HP
    S -->|governance| RCE
    RCE -->|specifies| RCP
    T -->|tests| RCP
    S -->|governance| RCS
    RCS -->|specifies| RSP
    T -->|tests| RSP
    S -->|governance| INS
    INS -->|specifies| INP
    T -->|tests| INP
    GP -->|imports profile constant| CS
    GP -->|conditional FrozenObject adapter import| MP
    MP -->|conditional cycle helper import| AP
    T -->|tests| CS
    T -->|tests| GP
    T -->|tests| AP
    T -->|tests| MP
    T -->|tests| PP
    T -->|tests| HP
    S -->|governance| CON
    S -->|governance| REP
    CON -->|specifies| CONP
    REP -->|specifies| REPP
```

The diagram is a grouped overview. Section 4 resolves every individual file, including all current test modules and the repository configuration. The overview is illustrative; the registry is the complete file inventory.

## 4. Complete file registry and primary connections

| File | Responsibility | Primary relationships |
|---|---|---|
| [Maintenance/README.md](../Maintenance/README.md) | Host-side repository maintenance policy, execution boundaries and utility navigation | Governs local inventory and GitHub maintenance utilities; outside portable runtime distribution. |
| [Maintenance/yaml_inventory.py](../Maintenance/yaml_inventory.py) | Read-only local YAML/YML inventory, literal metadata extraction, path-reference candidates, dynamic-loader signals and independent per-file work queue | Uses Python standard library and read-only Git metadata; no network, YAML execution, source mutation or portable runtime imports. |
| [Maintenance/YAML Inventory Specification.md](../Maintenance/YAML%20Inventory%20Specification.md) | Contract, safety boundary, inventory fields, evidence strengths, outputs and local invocation | Governs yaml_inventory.py; documents candidate-only classification and explicit scan limits. |
| [Maintenance/test_yaml_inventory.py](../Maintenance/test_yaml_inventory.py) | Inventory, classification, reference, dynamic-loader, output and read-only boundary tests | Verifies yaml_inventory.py outside portable runtime distribution. |
| [Maintenance/github_maintenance.py](../Maintenance/github_maintenance.py) | Pure branch eligibility and bounded public-runner workflow generation | Governed by maintenance README; no runtime imports. |
| [Maintenance/test_github_maintenance.py](../Maintenance/test_github_maintenance.py) | Focused adapter regression tests | Verifies GitHub maintenance adapter outside portable scope. |
| [README.md](../README.md) | Repository goal, structure, development and status | Governs all components; navigates to Core, Documentation, Tools, Tests and the documentation standard. |
| [.gitignore](../.gitignore) | Excludes Python caches, compiled files and virtual environments from tracking | Repository-wide Git configuration; no runtime dependency. |
| [Documentation/README.md](README.md) | Documentation index and migration status | Links the standard, Core, current tool specifications and this web. |
| [Documentation/Tool Documentation Standard.md](Tool%20Documentation%20Standard.md) | Aligned thirteen-section tool/Core outlines, ten executable responsibilities, ownership and stable-path rules | Governs Core and every tool specification, implementation and test family; governs maintenance of this web. |
| [Documentation/Knowledge Web.md](Knowledge%20Web.md) | Cross-file architecture, dependency and change-impact index | Navigates to all maintained files; derives relationships from actual source and specifications; owns no tool semantics. |
| [Documentation/Capability Knowledge Base.md](Capability%20Knowledge%20Base.md) | Canonical cross-system route and capability evidence | Informs host route selection and Plan, Architect, ICC and Mission Control; owns neither tool semantics nor live availability. |
| [Documentation/Core.md](Core.md) | Admission rules and contract for genuinely shared operations | Specifies Core/core.py; references test_core.py and the documentation standard. |
| [Core/core.py](../Core/core.py) | Profile identities and recurrence-engine selection | Implements Core.md; supplies FULL_INVOCATION_PROFILE to goal.py; imported by test_core.py. Does not implement recurrence itself. |
| [Tests/test_core.py](../Tests/test_core.py) | Recurrence identity selection check | Imports recurrence_engine_for from core.py; witnesses part of Core.md. |
| [Documentation/Tool Specifications/Goal Specification.md](Tool%20Specifications/Goal%20Specification.md) | Goal recovery, protected behaviour, mathematical contract and host boundary | Specifies goal.py and GoalFrame; references Core, the four Goal test modules and bounded dependency/relationship/alignment interfaces; describes conceptual pairing with Architect. |
| [Tools/goal.py](../Tools/goal.py) | Candidate admission, governing-goal recovery, configured receipt gate, multi-root GoalFrame and independent goal-relative dependency assessment | Implements Goal contract; imports FULL_INVOCATION_PROFILE from core.py and conditionally FrozenObject from multiobject.py; tested by test_goal.py, test_goal_frame.py, test_goal_frame_domains.py and test_goal_dependencies.py. |
| [Tests/test_goal.py](../Tests/test_goal.py) | No-evidence and missing-MT OPEN checks | Imports recover_goal and recover_goal_configured from goal.py; partial evidence for Goal specification. |
| [Documentation/Tool Specifications/Architect Specification.md](Tool%20Specifications/Architect%20Specification.md) | Contract-relative architecture analysis and improvement | Specifies architect.py; references test_architect.py; conceptually consumes a recovered GOAL contract when applicable. |
| [Tools/architect.py](../Tools/architect.py) | Architecture analysis core, declared graph paths, cycles, static relationships and rooted hierarchy review coverage | Implements bounded Architect behaviour; supplies unchanged cyclic_components to multiobject.py; imported by test_architect.py. |
| [Tests/test_architect.py](../Tests/test_architect.py) | Graph, ownership, unit-job, closure and hierarchy coverage checks | Imports Architect's bounded interfaces; verification evidence is recorded in the Architect specification. |
| [Documentation/Tool Specifications/Multi-Object Specification.md](Tool%20Specifications/Multi-Object%20Specification.md) | Independent joint and pair routes, residuals and reconciliation | Specifies multiobject.py; references test_multiobject.py; documents Architect cycle-helper reuse and PD conceptual mathematics. |
| [Tools/multiobject.py](../Tools/multiobject.py) | Multi-object orchestration, declared-reference, finite projection-rank and evidence-rule providers | Implements bounded MultiObject behaviour; provider methods conditionally import cyclic_components from architect.py; imported by test_multiobject.py. |
| [Tests/test_multiobject.py](../Tests/test_multiobject.py) | Bounded Multi-Object regression, finite projection and signed-rule proof-replay tests | Exercises the orchestration and three admitted providers; full semantic qualification remains OPEN. |
| [Documentation/Tool Specifications/PD Specification.md](Tool%20Specifications/PD%20Specification.md) | PD and PDAudit fixed-frame mathematical contracts | Specifies both operations in pd.py; references test_pd.py. |
| [Tools/pd.py](../Tools/pd.py) | Fixed-frame result partitions and minimal sensitive supports; audit extension | Implements candidate PD and PDAudit; run_pd_audit calls run_pd internally; imported by test_pd.py. |
| [Tests/test_pd.py](../Tests/test_pd.py) | Minimal support, collapse, invalid frame and audit preservation checks | Imports run_pd and run_pd_audit from pd.py; partial evidence for PD specification. |
| [Documentation/Tool Specifications/Show Me The Math Specification.md](Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md) | Mathematical discovery, formalization and verification methodology | Specifies show_me_the_math.py and its dedicated tests; applies conceptually to other tool specifications without owning their mathematics. |
| [Tools/show_me_the_math.py](../Tools/show_me_the_math.py) | Bounded exact discovery and separate predecessor structural diagnostics | Implements part of SMTM specification; imported by test_show_me_the_math.py; no local runtime imports. |
| [Tests/test_show_me_the_math.py](../Tests/test_show_me_the_math.py) | Bounded discovery and minimax checks, polynomial oracle and negative cases | Imports show_me_the_math from Tools; partial evidence for the SMTM specification. |
| [Documentation/Tool Specifications/Raise the Ceiling Specification.md](Tool%20Specifications/Raise%20the%20Ceiling%20Specification.md) | Strict same-frame successor frontier contract | Specifies raise_the_ceiling.py; references test_raise_the_ceiling.py. |
| [Tools/raise_the_ceiling.py](../Tools/raise_the_ceiling.py) | Strict same-frame successor frontier bounded candidate | Standard library only; imported by test_raise_the_ceiling.py. |
| [Tests/test_raise_the_ceiling.py](../Tests/test_raise_the_ceiling.py) | Focused positive and negative contract cases | Tests raise_the_ceiling.py; scoped tests passed in the bounded bootstrap. |
| [Documentation/Tool Specifications/Root Cause Specification.md](Tool%20Specifications/Root%20Cause%20Specification.md) | Evidence-relative causal discrimination contract | Specifies root_cause.py; references test_root_cause.py. |
| [Tools/root_cause.py](../Tools/root_cause.py) | Evidence-relative causal discrimination bounded candidate | Standard library only; imported by test_root_cause.py. |
| [Tests/test_root_cause.py](../Tests/test_root_cause.py) | Focused positive and negative contract cases | Tests root_cause.py; included in the verified v1.10 suite. |
| [Documentation/Tool Specifications/Integrity Specification.md](Tool%20Specifications/Integrity%20Specification.md) | Directional support certificates and dependent reachability contract | Specifies integrity.py; references test_integrity.py. |
| [Tools/integrity.py](../Tools/integrity.py) | Directional support certificates and dependent reachability bounded candidate | Standard library only; imported by test_integrity.py. |
| [Tests/test_integrity.py](../Tests/test_integrity.py) | Focused positive and negative contract cases | Tests integrity.py; included in the verified v1.10 suite. |
| [Consolidate Specification.md](Tool%20Specifications/Consolidate%20Specification.md) | Redundancy removal, synthesis and preservation accounting | Specifies bounded consolidate.py; conceptual collaboration with Repair, Architect and Goal. |
| [Tools/consolidate.py](../Tools/consolidate.py) | Bounded exact grouping and preservation mapping | Standard library only; tested by test_consolidate.py. |
| [Tests/test_consolidate.py](../Tests/test_consolidate.py) | Bounded consolidation contract tests | Three tests passed in ordinary Python; broader semantic qualification OPEN. |
| [Repair Specification.md](Tool%20Specifications/Repair%20Specification.md) | Defect correction and independent verification | Specifies bounded repair.py; conceptual collaboration with Consolidate and other analysis tools. |
| [Tools/repair.py](../Tools/repair.py) | Bounded predicate-based repair evaluation | Standard library only; tested by test_repair.py. |
| [Tests/test_repair.py](../Tests/test_repair.py) | Bounded repair contract tests | Four tests passed in ordinary Python; broader semantic qualification OPEN. |
| [Name Specification.md](Tool%20Specifications/Name%20Specification.md) | Evidence-relative identity-first naming contract | Specifies name.py; optional semantic providers, external mutation separate. |
| [Question specification](Tool%20Specifications/Question%20Specification.md) | Evaluate worthwhile questions against evidence-grounded benefits and burden. | [Implementation](../Tools/question.py); [tests](../Tests/test_question.py); no inter-tool import. |
| [Tools/question.py](../Tools/question.py) | Bounded Question realization | Standard library only. |
| [Tests/test_question.py](../Tests/test_question.py) | Independent Question tests | Imports its own implementation. |
| [Observe specification](Tool%20Specifications/Observe%20Specification.md) | Capture observations on isolated copies of a frozen target before reconciliation. | [Implementation](../Tools/observe.py); [tests](../Tests/test_observe.py); no inter-tool import. |
| [Tools/observe.py](../Tools/observe.py) | Isolated observation capture and bounded admitted feature-coverage sample selection | Standard library only; cross-language behavioural contract with File Sorter, not a runtime import. |
| [Tests/test_observe.py](../Tests/test_observe.py) | Independent Observe and coverage-selection regression tests | Imports its own implementation; shared fixture and finite cross-language coverage comparisons. |
| [Requirements specification](Tool%20Specifications/Requirements%20Specification.md) | Recover attributed requirements and preferences on declared coordinates. | [Implementation](../Tools/requirements.py); [tests](../Tests/test_requirements.py); no inter-tool import. |
| [Tools/requirements.py](../Tools/requirements.py) | Bounded Requirements realization | Standard library only. |
| [Tests/test_requirements.py](../Tests/test_requirements.py) | Independent Requirements tests | Imports its own implementation. |
| [Currentness specification](Tool%20Specifications/Currentness%20Specification.md) | Assess whether a built object's identified generation and content remain current on an admitted basis. | [Implementation](../Tools/currentness.py); [tests](../Tests/test_currentness.py); no inter-tool import. |
| [Tools/currentness.py](../Tools/currentness.py) | Bounded Currentness realization | Standard library only. |
| [Tests/test_currentness.py](../Tests/test_currentness.py) | Independent Currentness tests | Imports its own implementation. |
| [Search specification](Tool%20Specifications/Search%20Specification.md) | Retrieve relevant evidence from a declared corpus. | [Implementation](../Tools/search.py); [tests](../Tests/test_search.py); no inter-tool import. |
| [Tools/search.py](../Tools/search.py) | Bounded Search realization | Standard library only. |
| [Tests/test_search.py](../Tests/test_search.py) | Independent Search tests | Imports its own implementation. |
| [Solve specification](Tool%20Specifications/Solve%20Specification.md) | Evaluate problem-solution alternatives against required effects and protections. | [Implementation](../Tools/solve.py); [tests](../Tests/test_solve.py); no inter-tool import. |
| [Tools/solve.py](../Tools/solve.py) | Bounded Solve realization | Standard library only. |
| [Tests/test_solve.py](../Tests/test_solve.py) | Independent Solve tests | Imports its own implementation. |
| [Prose specification](Tool%20Specifications/Prose%20Specification.md) | Evaluate reader-facing prose against frozen constraints, communication goals and a provisional genre-specific authorial voice profile without silent rewriting. | [Implementation](../Tools/prose.py); [tests](../Tests/test_prose.py); standard-library-only; no inter-tool import. |
| [Tools/prose.py](../Tools/prose.py) | Bounded Prose realization: legacy acceptance, exact weighted coverage, conservative interval comparison, opt-in writing diagnostics, genre-specific voice profiles, descriptive diagnostics and candidate-bound semantic evidence. | Standard library only; excludes assistant drafts, peer posts and quoted material from voice samples; no automatic rewriting or author identification. |
| [Tests/test_prose.py](../Tests/test_prose.py) | Independent Prose tests covering legacy acceptance, communication mathematics, historical diagnostics and author-voice evidence binding. | Imports its own implementation; current full-suite qualification remains OPEN. |
| [Project Manager specification](Tool%20Specifications/Project%20Manager%20Specification.md) | Identify the observer-only executable work frontier of a declared project. | [Implementation](../Tools/project_manager.py); [tests](../Tests/test_project_manager.py); no inter-tool import. |
| [Tools/project_manager.py](../Tools/project_manager.py) | Bounded Project Manager realization | Standard library only. |
| [Tests/test_project_manager.py](../Tests/test_project_manager.py) | Independent Project Manager tests | Imports its own implementation. |
| [Reconcile specification](Tool%20Specifications/Reconcile%20Specification.md) | Produce a coherent attributed state candidate from admitted prior and incoming assertions. | [Implementation](../Tools/reconcile.py); [tests](../Tests/test_reconcile.py); no inter-tool import. |
| [Tools/reconcile.py](../Tools/reconcile.py) | Bounded Reconcile realization | Standard library only. |
| [Tests/test_reconcile.py](../Tests/test_reconcile.py) | Independent Reconcile tests | Imports its own implementation. |
| [Verify specification](Tool%20Specifications/Verify%20Specification.md) | Assess claim-relative witness conjunction, declared hierarchical closure and completion residual coverage. | [Implementation](../Tools/verify.py); [tests](../Tests/test_verify.py); no inter-tool import. |
| [Knowledge Web Explorer specification](Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md) | Arbitrary-entry navigation, typed reference closure and candidate repairs on a frozen corpus. | [Implementation](../Tools/knowledge_web_explorer.py); [focused tests](../Tests/test_knowledge_web_explorer.py); standard library only. |
| [Local AI specification](Tool%20Specifications/Local%20AI%20Specification.md) | Bounded local model proposal transport and structural admission, never certification. | [Implementation](../Tools/local_ai.py); [focused tests](../Tests/test_local_ai.py); standard library; external explicitly admitted loopback model is optional. |
| [Tools/local_ai.py](../Tools/local_ai.py) | Local proposal transport, input/output admission and smoke fixture | No inter-tool production import; no install, server launch or fallback. |
| [Tests/test_local_ai.py](../Tests/test_local_ai.py) | Controlled transport and failure fixtures | Imports its own implementation; no actual model qualification. |
| [Navigation composition test](../Tests/test_navigation_integration.py) | Actual ICC audit/candidate/Verify composition and source-preservation witness. | Test-only imports of ICC, Explorer and Verify; no new production import edge. |
| [Tools/verify.py](../Tools/verify.py) | Bounded Verify realization | Standard library only. |
| [Tests/test_verify.py](../Tests/test_verify.py) | Independent Verify tests | Imports its own implementation. |
| [Transfer specification](Tool%20Specifications/Transfer%20Specification.md) | Evaluate a proposed knowledge transfer for target-relative applicability, license, effect and preservation. | [Implementation](../Tools/transfer.py); [tests](../Tests/test_transfer.py); no inter-tool import. |
| [Tools/transfer.py](../Tools/transfer.py) | Bounded Transfer realization | Standard library only. |
| [Tests/test_transfer.py](../Tests/test_transfer.py) | Independent Transfer tests | Imports its own implementation. |
| [Tools/name.py](../Tools/name.py) | Bounded name selection | Standard library only; tested by test_name.py. |
| [Tests/test_name.py](../Tests/test_name.py) | Focused naming contract tests | Ten passed in ordinary Python; full semantic qualification OPEN. |
| [Tests/test_integration.py](../Tests/test_integration.py) | Bounded cross-tool verification on actual source inventory | Executes nine in-scope families and existing Core dependency; two tests passed. No runtime consumer or central controller. |
| [ICC/ICC Specification.md](../ICC/ICC%20Specification.md) | Optional controller contract, selection, continuation and completion | Specifies ICC/icc.py; governs the separate host interface, optional goal-relative obligation introduction, independent completion challenge, isolated receipts, transition ledger, evidence-basis reentry and qualification. |
| [ICC/icc.py](../ICC/icc.py) | Bounded repertoire-independent controller | Standard library only; no fixed tool imports; invokes trusted host-supplied callable bindings. |
| [Tests/test_icc.py](../Tests/test_icc.py) | Controller verification | Imports ICC.icc, Name, Architect and Verify for native composed cases; 23 controller tests in the 187-test source suite. |
| [.github/workflows/clean-integrated-branches.yml](../.github/workflows/clean-integrated-branches.yml) | Manually dispatched, ancestry-checked integrated branch cleanup | Repository administration; guarded public main push on its own workflow path and manual dispatch; no runtime dependency. |
| [Tests/test_name_shared.py](../Tests/test_name_shared.py) | Shared Name contract verification fixtures | Tests the Name implementation; no production dependency. |
| [.github/workflows/goal-frame-tests.yml](../.github/workflows/goal-frame-tests.yml) | GoalFrame and Multi-Object regression workflow | Main/path-filtered push and pull-request triggers; manual dispatch. Runs Python 3.12/3.13 tests; not a production dependency or execution authorization. |
| [Documentation/Goal Frame Cross-Domain Qualification v1.6.md](Goal%20Frame%20Cross-Domain%20Qualification%20v1.6.md) | Historical GoalFrame qualification at candidate v1.7 | Records synthetic provider and regression evidence; superseded in qualification scope by v1.7, retained for provenance. |
| [Documentation/Goal Frame Cross-Domain Qualification v1.7.md](Goal%20Frame%20Cross-Domain%20Qualification%20v1.7.md) | Source-backed GoalFrame qualification evidence | Records six domain fixtures and bounded tool composition; historical receipt, not a second Goal specification. |
| [Documentation/Goal Frame Source-Backed Domain Fixtures v1.0.md](Goal%20Frame%20Source-Backed%20Domain%20Fixtures%20v1.0.md) | Pinned source excerpts and six GoalFrame domain fixture records | Supports Tests/test_goal_frame_domains.py; host semantic judgments remain distinct from finite verification. |
| [Documentation/Goal Reconceptualization Candidate v1.7.md](Goal%20Reconceptualization%20Candidate%20v1.7.md) | Historical additive GoalFrame design candidate | Records earlier candidate and synthetic qualification; Goal Specification owns the current contract. |
| [Documentation/Goal Reconceptualization Candidate v1.8.md](Goal%20Reconceptualization%20Candidate%20v1.8.md) | Additive GoalFrame candidate and source-backed qualification rationale | Records design and remaining open boundaries; Goal Specification owns the current contract. |
| [Tests/test_goal_frame.py](../Tests/test_goal_frame.py) | GoalFrame root recovery, topology, receipt and relation-handoff regressions | Verifies the bounded GoalFrame extension in Tools/goal.py and its optional Multi-Object adapter. |
| [Tests/test_goal_frame_domains.py](../Tests/test_goal_frame_domains.py) | Source-backed GoalFrame fixtures and bounded cross-tool qualification | Verifies six distinct domains and admitted native compositions; semantic completeness remains OPEN. |
| [Tests/test_goal_dependencies.py](../Tests/test_goal_dependencies.py) | Goal dependency assessment and integration regressions | Verifies typed prerequisite admission, direct and indirect paths, missing targets, cyclic components, scoped readiness, configured gate, legacy warnings and host-mediated Plan dependency review. |
| [Tests/test_knowledge_web_explorer.py](../Tests/test_knowledge_web_explorer.py) | Independent frozen-corpus navigation and repair tests | Verifies Tools/knowledge_web_explorer.py; no production dependency. |
| [Tools/knowledge_web_explorer.py](../Tools/knowledge_web_explorer.py) | Frozen-corpus navigation, reference diagnostics, closure and repair candidate evaluation | Implements Knowledge Web Explorer specification; standard library only; no external mutation. |

| [.github/workflows/persistent-native-execution.yml](../.github/workflows/persistent-native-execution.yml) | Bounded public persistent native execution | Path-scoped public Linux jobs; execution-state receipts; no semantic generation or private dispatch. |
| [.github/workflows/portable-source-export.yml](../.github/workflows/portable-source-export.yml) | Public commit-pinned runtime export and regression | Produces transport candidates for independent ChatGPT verification and publication; no Library mutation. |
| [Documentation/Portable Refresh Reconciliation v1.md](Portable%20Refresh%20Reconciliation%20v1.md) | Historical reconciliation and portable refresh receipts | Records drift, repair and actual verification; current release authority remains the documentation index. |
| [Documentation/Tool Specifications/Pedagogy Specification.md](Tool%20Specifications/Pedagogy%20Specification.md) | Evidence-relative instructional communication and perceptual design | Governs pedagogy.py and focused/package tests; portable test-support file. |
| [Documentation/Tool Specifications/Plan Specification.md](Tool%20Specifications/Plan%20Specification.md) | Strategy evaluation, route fit, synthesis assessment and plan construction | Governs plan.py and test_plan.py; host supplies semantic generation, current evidence and persistence. |
| [Maintenance/Persistent Native Execution.md](../Maintenance/Persistent%20Native%20Execution.md) | Bounded durable execution host policy and receipts | Governs portfolio_runner.py and public workflow; does not own tool semantics. |
| [Maintenance/portfolio_runner.py](../Maintenance/portfolio_runner.py) | Finite persistent public job execution and state receipt handling | Host-side adapter; separate from portable scope. |
| [Maintenance/test_portfolio_runner.py](../Maintenance/test_portfolio_runner.py) | Host queue and restart-deduplication regression tests | Verifies portfolio_runner.py; separate from portable scope. |
| [Tests/test_pedagogy.py](../Tests/test_pedagogy.py) | Instructional design and colour mathematics verification | Tests pedagogy.py; empirical learning effectiveness remains OPEN. |
| [Tests/test_pedagogy_package.py](../Tests/test_pedagogy_package.py) | Cross-artifact Pedagogy contract checks | Reads the exact Pedagogy specification; portable support dependency. |
| [Tests/test_plan.py](../Tests/test_plan.py) | 50 native Plan contract and adversarial regressions | Imports Tools.plan; tests only, no production import dependency. |
| [Tools/pedagogy.py](../Tools/pedagogy.py) | Instructional evidence, perceptual colour and comparison primitives | Standard library only; governed by Pedagogy specification. |
| [Tools/plan.py](../Tools/plan.py) | Bounded strategy assessment, capability fit and missing-information audit | Standard library only; governed by Plan specification; host-owned semantic providers and mutation. |

Earlier inventory receipt: 115 tracked files, including this web; 68 tracked Python files, six host-maintenance Python files and two deferred PD/PDAudit files outside the portable scope, leaving 60 scoped Python files. The independently retrieved v1.22 release contains all 60 scoped Python files. All 115 registry entries match the tracked paths on the integrated source. Historical counts below remain historical receipts. The source tree at dfcd218 contained 122 tracked files, 74 Python files, ten host-maintenance Python files and two deferred PD/PDAudit Python files, leaving 62 scoped Python files. The Goal dependency change adds one scoped test path (123 tracked files and 63 scoped Python files on that base). Full registry-to-tree reconciliation and portable distribution refresh remain OPEN.



## 5. Actual runtime dependency graph

Arrow direction: importing or calling module → required module.

```mermaid
flowchart LR
    G["goal.py"] -->|FULL_INVOCATION_PROFILE| C["core.py"]
    G -->|FrozenObject: conditional adapter| M["multiobject.py"]
    M -->|cyclic_components: conditional| A["architect.py"]
    P["pd.py: run_pd_audit"] -->|internal call| D["pd.py: run_pd"]
    H["show_me_the_math.py: standalone"]
    RCE["raise_the_ceiling.py: standalone"]
    RC["root_cause.py: standalone"]
    IN["integrity.py: standalone"]
    CON["consolidate.py: standalone"]
    NAM["name.py: standalone"]
    REP["repair.py: standalone"]
    ICCP["icc.py: standalone controller"]
```

The prior v1.10 static analysis detected two cross-file production Python import edges. The inspected GoalFrame source adds a third: Goal conditionally imports FrozenObject from Multi-Object within to_multiobject_frozen_objects. Native Architect reproduced the three distinct edges in the retrieved v1.20 runtime with the byte-identical current Goal implementation. Multi-Object's edge occurs in DeclaredReferenceProvider.joint and DeclaredReferenceProvider.challenge_reducibility; neither conditional edge is an unconditional import at initialization. PDAudit → PD is an internal call, not an extra file dependency. The deferred PD/PDAudit files remain outside the established portable execution scope. The current tree adds two GoalFrame test modules relative to the retrieved v1.20 distribution. The graph excludes standard-library imports; a complete current-tree dependency scan remains OPEN.

For ordinary execution, load the selected module and its applicable transitive local dependencies. Goal needs Core; its optional GoalFrame object adapter needs Multi-Object. Multi-Object's declared-reference cycle analysis needs Architect. Preserve the Core/ and Tools/ import paths for these modules. No runtime import of a Markdown file or external research repository was observed. This describes source-level dependencies, not successful installation or execution.

## 6. Semantic and intended relationships

All conceptual collaborations below are optional unless an operation-specific prerequisite is explicitly established. A valid input can come from any admitted provider. See the [collective tool boundary rule](Tool%20Documentation%20Standard.md#collective-tool-boundaries-and-optional-composition) and [selection map](README.md#tool-selection-and-boundaries). This web records relationships; it neither prescribes a tool sequence nor assigns competing semantic ownership.

| Relationship | Meaning | Realization boundary |
|---|---|---|
| GOAL → Architect | GOAL supplies the governing target and success conditions against which Architect evaluates structure. | Documented conceptual composition; no direct Python import; ICC is an optional host-bound coordinator, not a mandatory dependency. |
| Architect → MultiObject | Architect provides static relationships and cycle analysis that can support multi-object analysis. | Cycle helper reuse exists; a general integrated architecture/interaction analysis is not established. |
| PD → PDAudit | PDAudit extends PD's result with coverage and audit controls. | Direct call inside pd.py; full audit qualification remains open. |
| PD ↔ MultiObject | MultiObject's intended joint/pair mathematics invokes the PD concept. | Specification-level relationship; current multiobject.py does not import pd.py. |
| SMTM → each tool specification | SMTM can discover, reconstruct and verify mathematical contracts for tools, including GOAL, Architect, MultiObject and PD. | Methodological applicability, not a mandatory runtime dependency or completed formalization. The target specification owns its mathematics. |
| Core → tool families | Shared functionality may support multiple tools after satisfying Core's admission rules. | Only GOAL currently imports Core; recurrence execution and additional shared abstractions are not established. |
| Architect ↔ SMTM | Both include dependency-graph reasoning, but over distinct contracts. | Possible common primitive for investigation; no existing shared implementation or established semantic equivalence. |

The arrows in this table describe the stated relationship, not necessarily the runtime dependency direction in section 5. Host-provided semantic evidence, analyzers, providers and configured prerequisites are explicit execution boundaries, not missing local imports to silently invent.

| ICC → available capabilities | Optional host-discovered execution and result consumption. | Runtime callable binding supplied by host, not a fixed import edge. |

## 7. Change-impact guide

Guarded collaboration refinement: Goal owns structural goal retention and typed outcome/constraint/intermediate accounting; Architect owns admitted route dominance over user interventions, operations and added structures; Verify owns current-basis actual-outcome witnesses; ICC owns optional guarded review, selection, continuation and closure. The host may compose these providers; no production import or mandatory sequence is introduced. Existing `Tests/test_integration.py` covers the four bounded regression cases. Refresh their specifications and implementations, this map and the documentation index; preserve Core and all unrelated tool contracts. Portable distribution follows the root protocol.

| Change begins in | Re-examine |
|---|---|
| Repository goal | Documentation standard, all specifications, implementation boundaries and verification criteria. |
| Documentation standard | All governed documentation, executable responsibility maps, mathematical-to-code correspondence, source ownership, paths, tests where affected, and this web. |
| Any tool specification | Its implementation, its tests, and any affected semantic or runtime consumers in sections 5–6. |
| Core/core.py | Core.md, test_core.py, goal.py and test_goal.py if the imported constant or its meaning changes. |
| Tools/goal.py | Goal specification, test_goal.py, test_goal_frame.py, test_goal_frame_domains.py, test_goal_dependencies.py and documented Goal–Architect, GoalFrame–Multi-Object and Goal–Plan dependency interfaces if the contract changes. |
| Tools/architect.py | Architect specification, test_architect.py; multiobject.py and test_multiobject.py if cyclic_components or its meaning changes. |
| Tools/multiobject.py | Multi-Object specification, test_multiobject.py, and any affected Architect/PD conceptual interfaces. |
| Tools/pd.py | PD specification, test_pd.py, both PD and PDAudit operations; reconsider MultiObject's intended mathematics when relevant. |
| Tools/show_me_the_math.py | SMTM specification and test_show_me_the_math.py; reconsider affected methodological contracts, not unrelated implementations by default. |
| Tools/raise_the_ceiling.py | Raise the Ceiling specification and test_raise_the_ceiling.py; no local runtime consumers currently declared. |
| Tools/root_cause.py | Root Cause specification and test_root_cause.py; no local runtime consumers currently declared. |
| Tools/integrity.py | Integrity specification and test_integrity.py; no local runtime consumers currently declared. |
| Any test module | Its tested implementation and specification; update coverage claims if the evidence changes. |
| Any path, import or cross-file contract | Documentation index, affected local links, consumers and this web. |

Impact candidates are not automatic edit instructions. Check whether a changed operation or contract is actually used before expanding scope.

### Outline obligation traceability

The [role-specific profiles and completeness matrix](Tool%20Documentation%20Standard.md#role-specific-obligation-profiles) extend documentation governance, not runtime dependency or semantic ownership. The standard owns the profile register and review gate; each specification owns its actual obligation locations, implementation and evidence crosswalk; the documentation index owns review status. All 25 registered object specifications now contain their declared profile obligation inventories in §10 (198 total IDs; 9 retained, 189 added); see the [rollout receipt](README.md#repository-wide-profile-rollout-receipt). Row-level semantic and evidence qualification remains OPEN. The existing file registry, Python dependency edges, test ownership and stable file paths remain unchanged. Changes to this standard trigger review of affected specification obligations, not automatic rewriting of Python or duplication of authoritative semantics.

## 8. Maintenance and verification

- Maintain this one stable path; increment the internal version for substantive changes. Git history preserves prior states.
- When a file is added, removed, renamed or given a different responsibility, update its registry row and affected typed edges in the same change where practical.
- When imports, public interfaces or semantic contracts change, inspect affected consumers and tests. Keep declared, realized and verified relationships distinct.
- Compare the registry with the recursive tracked-file inventory; resolve all local links and compare the runtime graph against Python imports, including function-local imports. Record unresolved dynamic dependencies separately if discovered.
- Use Architect's static-source relationship and cycle helpers as optional analysis aids; their output is not proof of causality. Do not add runtime machinery solely to maintain this document.
- Keep status and proof detail with the relevant specification and documentation index; link rather than duplicate.

Initial evidence: complete recursive main-tree inventory (not truncated), inspection of all six production Python modules for imports and interfaces, six test modules, nine pre-existing Markdown files and .gitignore. Expansion evidence: three new specifications, three standard-library-only modules and three test modules; historical initial test execution was not recorded. The 28-test receipt is historical. The v1.4 scoped runtime receipt reports 74 passing tests; v1.5 includes Name and verifies 84/84 tests after persistent retrieval; see the [current status](README.md#current-status). This map records observed source relationships and documented intent. It is not a test run, a full causal dependency analysis, or a qualification of any tool.

## 9. Tool responsibility map and candidate dispositions

This is a derived navigation and design projection, not a second governing specification or a fixed repertoire. Current ownership is linked to the authoritative [selection map](README.md#tool-selection-and-boundaries) and individual specifications. Proposed names, integrations and placements below are OPEN: they are hypotheses for comparison, not admissions, renames, deletions, job changes or claims of executable availability. A tool may perform many integrated operations for one governing job. Classify by the job and output, not by whether the implementation writes to disk. Generating a candidate transformation and committing a mutation are different responsibilities; external mutation requires separate authority.

| Classification | Current admitted or maintained identity | Governing job / protected obligation | Boundary |
|---|---|---|---|
| Information | Goal | Recover the intended target and satisfaction contract; preserve ambiguity, evidence and separate goal-relative dependency assessment. | No method selection or achievement certification. |
| Information | Architect | Evaluate organization relative to a job; preserve job and structural obligations in alternatives. | No causal conclusion or mutation authorization. |
| Information | Root Cause | Discriminate causal generators of failure; retain unsupported alternatives. | No repair execution. |
| Information | Integrity | Assess required realization and reverse grounding; retain OPEN support. | No automatic correction or proof from links. |
| Information | Multi-Object | Recover pairwise and higher-order interactions on a declared basis; preserve independent routes. | No source mutation; current scope at least three objects. |
| Information | PD/PDAudit (deferred) | Evaluate result sensitivity and scoped coverage. | No universal coverage inference; excluded from current portable scope. |
| Information | Show Me The Math | Discover, formalize and verify mathematical structures. | Target owns domain mathematics; verification is evidence-relative. |
| Information | Raise the Ceiling | Evaluate strict same-job gain and nondominated candidates. | No mandatory outer optimization or mutation. |
| Transformation candidate | Repair | Produce a verified correction preserving obligations. | No unrestricted optimization; external mutation separately authorized. |
| Transformation candidate | Consolidate | Reduce redundancy and synthesize complementary material without loss. | No deletion of distinct protected content or truth certification. |
| Transformation candidate | Name | Select an identity-first label under declared constraints. | Native result is a name recommendation, not a rename operation. |
| Control (separate) | ICC | Coordinate host-admitted capabilities toward verified goal obligations; reinvoke Plan at authorized phase boundaries. | Optional; no fixed repertoire, specialized semantic ownership or unauthorized writes. |

The following candidates are retained from the cross-repository inventory and preliminary architecture discussion. Their source contracts govern historical meaning; candidate destinations are not yet authoritative. Resolve overlap at the level of obligations, inputs, outputs and success conditions before deciding whether an independent tool, integrated operation, Core contract, external utility or workflow is appropriate.

| Candidate label / source | Proposed job and obligations | Boundary / disposition to investigate |
|---|---|---|
| Connect / Multi-Object | Discover supported relations and irreducible joint effects. | Possible rename of existing Multi-Object; preserve its current scope unless separately changed. |
| Differentiate / PD, PDAudit | Identify result-changing distinctions and audit coverage. | Possible rename; PD research versus tool and portable exclusion remain OPEN. |
| Discriminate / Discriminator | Filter rival possibilities against explicit evidence/predicate; preserve plural and empty results. | Compare general predicate operation against specialized diagnostic and selection obligations. |
| Observe / GDOS | Capture independent observations on a frozen target before intervention. | Bias Perturbation tests irrelevant variations against result invariance; distinct job may warrant independent placement, not automatic absorption. |
| Currentness / CurrentnessAudit | Resolve identity and determine staleness, updates and affected consumers. | Distinct from repair; compare shared lineage/currentness contracts. |
| Question / QuestionWorthAsking | Identify valuable unresolved questions with evidence and cost constraints. | No forced single winner or automatic inquiry execution. |
| Search / Repository Search, Discovery | Locate relevant information and record coverage, provenance and unresolved scope. | Repository access/indexing separate from semantic discovery; compare general and external utilities. |
| Compile / RecursiveCompiler | Assemble or validate hierarchical products with local/global closure distinguished. | Historical implementation validates closure, not necessarily assembly; compare against Consolidate and Repair before expansion. |
| Reconcile / Reconciler | Integrate admitted results with conflicts and revisions explicit. | Compare Multi-Object reconciliation and Consolidate synthesis; no automatic external mutation. |
| Prose / Prose | Assess prose against protected meaning, communication requirements and an optional provisional genre-specific authorial voice profile. | Historical and current tool remain evaluators; rewriting and authorship identification are outside scope. |
| Transfer / TransferCore and transfer research | Recover candidate transfer obligations, source/destination relations and provenance. | TRC is Tool Run Closure, not TransferCore; transfer identity and ownership remain OPEN. |
| File Sorter / Folder Refinery | Organize file locations with preservation, collision and authority safeguards. | External application; Observe's finite coverage-selection contract has a separately tested Go source candidate in [PR 25](https://github.com/thytabakman-jpg/Local-File-Renamer/pull/25). No runtime dependency or mutation authority transfer. |
| Project Manager | Maintain evidenced project state, frontier and safe handoffs. | Historical native run is observer-only; actual state mutation requires independent authority. |
| MTA, MT, LambdaMath | Recover structural models, transformation/semantic contracts and entry-state candidates respectively. | Compare Architect, Goal and SMTM; preserve distinct historical jobs until equivalence is established. |
| Solution to My Problem | Evaluate candidate solutions against actual problem and protected effects. | Compare Repair and Raise the Ceiling; do not reduce general problem solving to defect correction without evidence. |
| Historical Reconstruction, ProofCore | Compare predecessor behavior and evaluate claim-relative reconstruction obligations. | Historical reconstruction and ProofCore proof obligations may differ from mathematical formalization or regression verification; ProofCore not runtime-promoted. |
| Capability Foundry, ASSERT, Semantic Resolution Pipeline | Generate capability proposals, verify compound results, or compose semantic resolution stages. | Compare specialized tools, workflow and ICC; no self-authorization or compulsory composition. |
| Desired Jane, learning operators, C01–C49 | Recover user requirements, learning and atomic capability contracts. | Individual disposition OPEN; no assumption that every registered capability is an independent tool or already recovered. |

Historical evidence: [Take-5 configured registry](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_run_registry.py), [Take-5 recovery ledger](https://github.com/thytabakman-jpg/Take-5/blob/main/FUNCTIONALITY_RECOVERY_LEDGER.md), [legacy transfer staging](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tool%20Research%20Transfer%20v1.md), [Take-2 search interface](https://github.com/thytabakman-jpg/Take-2/blob/main/SEARCH_INTERFACE.md). Source inventory is a bounded candidate collection, not an exhaustive semantic census. No candidate additions, removals, renames or integrations are authorized by this map.

Refresh this projection only when a material ownership, job, scope, status or boundary changes; use the [change-triggered system refresh](Tool%20Documentation%20Standard.md#change-triggered-system-refresh). Unaffected rows remain untouched. No runtime code reads this map as a prerequisite.

### 9.1 First responsibility resolution pass

Basis: repository commit `2b480d72c2d167fa85cbd6f05b8f1238971fa374`, current standalone contracts, Take-5 named registry and selected predecessor source contracts. The following are recommended design dispositions, not implemented tools, approved job changes or proof of historical equivalence. Retain all eleven existing tools pending separate evidence and approval. Classify information by its intended result, transformation by its produced changed object, and control by work/state coordination; actual writes remain independently authorized.

**Independent development candidates (seven):**

| Candidate | Accountable job, input and output | Success and boundary |
|---|---|---|
| Question | Given unresolved questions, evidence and cost constraints, evaluate a worthwhile question frontier. | Evidenced value and burden comparison; preserve ties and blocked questions. Does not execute inquiry or redefine Goal. |
| Observe | Given a frozen target and independent observation routes, produce attributed observations and an explicit reconciliation record. | Preserve target identity, independent observation and unknowns. Does not optimize the target or itself establish bias. |
| Currentness | Given identified object, built basis and latest admitted basis, determine currentness and affected update obligations. | Evidence-relative current/patch/replace/superseded/open disposition; declared dependency maps additionally support stale/open/current classification. Does not perform repair or release. |
| Search | Given an inquiry and declared corpus/access basis, discover and retrieve relevant material with provenance and coverage limits. | Relevant evidence, search trace and unresolved scope; no truth claim from retrieval. Repository indexing and connector access are separate utilities/providers. |
| Solve | Given a problem, required effects, protections and candidate actions, evaluate solution alternatives. | Evidence-supported effect and preservation assessment; not merely correction of an existing defect, and no claim of execution from a proposal. |
| Prose | Given text, a frozen writing contract and a genre-specific voice profile, return bounded lexical, numerical, diagnostic and evidence-bound assessments. | Preserve semantic commitments and earned claim strength; voice profile remains provisional; no rewriting, truth certification or author identification. |
| Project Manager | Given project identity, authority, obligations, dependencies and state, evaluate a work frontier and safe state handoffs. | Evidence-bearing state/priority disposition without false closure. Separate control job from ICC execution coordination; observer-only predecessor does not authorize mutation. |

**Boundaries and integration decisions:**

| Overlap | Recommended disposition |
|---|---|
| Goal / LambdaMath / Desired Jane | Goal owns governing-target recovery. LambdaMath reconstructs entry-state equivalence classes including non-goal coordinates; Desired Jane recovers role requirements. Recover relevant goal/constraint mathematics into Goal; retain broader requirement and state reconstruction as OPEN rather than declaring equivalence. |
| Architect / MTA / MT | Architect owns structural evaluation and same-job structural alternatives, not every reconstruction or change. MTA's structural hypothesis/model reconstruction and MT's transformation semantics are candidate supporting research. Distinct model reconstruction remains OPEN. |
| Root Cause / Diagnosis / Discriminator | Diagnosis and C17 are relevant to the existing Root Cause diagnostic job; preserve distinction between failure mechanism and established recurrent root. Generic predicate filtering does not establish causal sufficiency; compare independent demand and Core admission before extracting a separate operation. |
| Integrity / OrphanScan / Ghost / ConsequenceClosure | Orphan and Ghost already belong to Integrity's directional support job. ConsequenceClosure may concern changed effects rather than mere grounding; examine with Repair and Currentness. Do not expand Integrity into general verification. |
| Multi-Object / Reconciler | Multi-Object owns relation discovery and scoped reconciliation for multiple objects. General reconciliation of admitted state/results may differ; compare Consolidate, control-state reconciliation and independent general use. No compulsory shared implementation. |
| PD/PDAudit / Bias Perturbation / Observe | PD and PDAudit already share a semantic home. Bias Perturbation tests result changes under semantically irrelevant perturbations, not merely independent observation. Recover its sensitivity mathematics as candidate PD research without reopening the deferred runtime scope; distinct bias-audit admission remains OPEN. |
| Raise the Ceiling / Solve / Architect / Repair | General strict same-job gain belongs to Raise the Ceiling; structural improvement to Architect; correction to Repair; general required-effect solution selection to Solve candidate. Domain-specific comparison does not require a call to Raise the Ceiling. |
| Consolidate / Decompiler / Compile / RecursiveCompiler | Consolidate owns lossless redundancy reduction and synthesis. Recover relevant decompiler and preservation operations there. RecursiveCompiler verifies hierarchical closure, which is not itself assembly or consolidation. Independent Compile job and closure ownership remain OPEN; distinguish workflow from tool. |
| Show Me The Math / ProofCore / HistoricalReconstruction | SMTM owns mathematical discovery and verification, not all historical equivalence or execution fidelity. ProofCore classifies full-tool proof obligations; HistoricalReconstruction compares predecessor behavior. Preserve distinct claim types; independent verification ownership remains OPEN. |
| Transfer / TransferCore / TRC | Correct historical identity: Take-5 TRC is Tool Run Closure, not TransferCore. Recover TRC in controller/local closure context, without making it a mandatory wrapper. TransferCore and C37–C43 concern distinct transfer questions; proposed Transfer job, authorization and placement remain OPEN. |
| ICC / ImprovementCore / ICC128 / HF001 / HF002 / ToolConductor / DelegatedExecutor / ZeroRequest | Controller, local recurrence, delegation and intake research are candidates for ICC or external intake providers. No wholesale legacy wrapper migration, no fixed repertoire and no mandatory recurrence for independent tools. |
| ASSERT / SemanticResolutionPipeline / CapabilityFoundry / EmergentAdmission | Composed evidence/closure workflow, semantic pipeline, capability proposal/admission guards respectively. Preserve stage order where applicable and distinguish proposal from authorization. Compare ICC and specialized owners; no independent promotion on name alone. |
| File Sorter / Folder Refinery / legacy Knowledge Web Explorer renderer | External file/graph applications; maintain separate execution boundaries and refresh only actual shared source consumers. Portable [Knowledge Web Explorer](Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md) owns bounded navigation and candidate link operations; no dependency on external applications. |
| Naming | Connect (Multi-Object), Differentiate (PD/PDAudit), Question, Observe, Currentness, Search and Solve are provisional labels. Existing stable paths and call interfaces remain unchanged. Name selection and rename execution are separate. |

### 9.2 Atomic capability and learning-operator disposition index

Every C01–C49 identity from the [Take-5 registry](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_run_registry.py) receives an initial recovery destination or explicit OPEN boundary below. The ranges account for registry identities, not complete semantics or admitted shared operations. Source-to-destination equivalence, preservation witnesses and implementation are later work.

| Candidate recovery destination | Registry IDs and responsibility |
|---|---|
| Goal | C01 task/object typing; C05 target/job freeze. |
| Currentness / identity boundary OPEN | C02 referent continuity; C03 history supersession; C04 source result freeze. Source freeze also constrains any transfer or comparison. |
| Architect | C06 external dependence; C07 hidden dependency; C08 dependency spine; C09 layer/control mapping; C26–C31 architectural improvement by scope; C36 affected architecture recomputation. |
| PD/PDAudit (deferred) | C10 representation attack; C11 result sensitivity; C12 invariant localization. Compare evidence and applicability before integration. |
| Integrity / verification boundary OPEN | C13 attribution separation; C14 hostile review; C40 existing coverage; C44 regression verification; C45 holdout; C47 relative closure. These are not automatically Integrity's directional support judgment; each tool owns local verification and control owns run closure. |
| Raise the Ceiling / Solve | C15 novelty comparator; C21 successor generation; C22 improvement frontier; C33 strict gain; C35 incomparable successors; C48 raise ceiling. Novelty alone is not improvement; Solve owns proposed problem effect only if admitted. |
| Currentness / Architect | C16 change frontier; compare impact of changed basis against structural change. |
| Root Cause | C17 failure diagnosis; C18 root cause escalation; C20 rival reconstruction in causal context; C46 ablation with causal evidence. General rival reconstruction remains OPEN. |
| Search | C19 recursive discovery; C49 corpus navigation. Recurrence is not compulsory; corpus access remains provider-bound. |
| Transfer boundary OPEN | C23 source-target relation; C37 provenance; C38 transfer license; C39 target effect; C41 downstream rescue; C42 transfer disposition; C43 consequence handoff. Separate evidence, authority and execution. |
| Repair | C24 defect repair; C34 regression check as repair-local obligation. |
| Consolidate | C25 behavior compression with protected equivalence; no unlicensed lossy compression. |
| ICC | C32 leverage routing; no forced invocation or fixed tool dependencies. |

The eleven [learning operators](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/learning_tool_bridge.py) are separately preserved for research: L-D6 and L-D8 (grounded state composition), L-KOLB (experiential learning), L-DIKW (data-to-action model), L-PP (prediction-error revision), L-BAYES (belief update), L-ACTIVE-INFERENCE (policy selection), L-ACTOR-CRITIC (reward-driven updates), L-RATE-DISTORTION (fidelity-constrained compression), L-OODA (feedback action), L-FUNCTIONAL-STACK (coupled layer updates). Compare controller and domain-tool uses, with rate-distortion compared to Consolidate only under its protected-preservation criterion. Keep all eleven as OPEN mathematical/learning research; no mandatory Core or ICC dependency, no assumption that distinct learning models are interchangeable.

### 9.3 Bounded verification and remaining decisions

Native Architect `audit_declared_ownership` executed using source blob `4de60231f1b4f4606b3f00dfc8af2726f001ca0b` (verified against the frozen main tree and materialized v1.6 archive). The supplied proposal contained 28 obligations: 20 had one declared owner, 8 had no owner, zero had competing owner declarations. Six optional provider declarations were separately distinguished. Result OPEN; authority and inventory completeness OPEN. All 15 focused Architect regression tests passed. This checks supplied declarations, not semantic validity, historical equivalence, complete corpus coverage or implementation of a proposed tool.

Eight remaining owner decisions: general discrimination primitive; general reconciliation; hierarchical closure; historical equivalence/full identity proof; learning policy; structural model reconstruction; transfer authorization and placement; user requirement recovery. Do not create files for these solely to eliminate OPEN. Resolve each with source-level obligation comparison and independent use cases. Seven independent candidates are recommended for staged specification work, not yet admitted. The proposed inventory remains extensible and no runtime consumer reads this map.

This pass corrects the TRC label using the [Take-5 source map](https://github.com/thytabakman-jpg/Take-5/blob/main/projects/tool-system/SOURCE_MAP.md); learning obligations are from the bridge above. The 49 capability destinations are a finite registry disposition check; the broader legacy corpus and full behavioral witnesses remain OPEN. No historical source or runtime file was modified.

### 9.4 Second responsibility resolution pass

Basis: Personal-Tools commit `21d5f2a999a96ae55424e5e849a4fc5a40b93e1c`; the current Core admission rule and tool specifications; selected Take-5 source contracts and legacy TransferCore/ProofCore research. The following dispositions resolve the eight *design questions* in §9.3 at a proposed-job level, not historical equivalence, implementation, qualification or final admission. No existing tool's protected job is replaced. The recommended model adds four specification-development candidates to the previous seven. No new runtime dependency or Core operation is admitted.

| Previously open responsibility | Proposed accountable job and placement | Distinguishing case and obligations |
|---|---|---|
| General discrimination | Local mathematical operation; optional Core candidate only after demonstrated equivalent use by at least two actual consumers and independent verification. No additional tool now. | A predicate filters a finite candidate set; preserve unique, plural or empty dispositions. It supplies neither predicate validity nor causal evidence. Root Cause, Goal, Name and other domain tools retain their respective judgments and may use local operations. |
| General reconciliation | **Reconcile**, independent information/state-transformation candidate. | Given independently admitted results and current state, determine their joint implications and a coherent successor representation, or retain conflicts/OPEN. Preserve attribution, supersession, subsumption and alternative states; do not infer truth or admission from agreement. Unlike Consolidate it does not require redundancy reduction; unlike Multi-Object it does not require discovery of higher-order interactions among three objects. Actual commit authority remains external. |
| Hierarchical closure | **Verify** candidate for independent claim-relative verification; each tool still owns its own success criteria and local tests. ICC may consume closure evidence for execution control. | Given a claimed completed hierarchy, declared required nodes/edges, local evidence and affected scope, test global satisfaction rather than infer it from local passes. Retain stale/open/conflicting obligations and scope. Recover RecursiveCompiler's closure semantics without treating the historical 36-cell wrapper or HF2 as universal prerequisites. The distinct assembly job of Compile is not established by this source. |
| Historical equivalence and full identity proof | **Verify** candidate, integrated with the preceding claim-relative verification job, not a separate ProofCore or HistoricalReconstruction tool by default. | Given claim, protected requirements, predecessor/successor or canonical representation and independent witnesses, assess whether evidence supports the claim; distinguish coverage, matched cases, mathematical proof and execution truth. A matching output does not establish full equivalence. Preserve counterexamples, lineage and unsupported claims. SMTM owns mathematical construction and mathematical verification; Integrity owns directional grounding; Verify does not supersede either domain contract. A generic verification model and its adequacy across the two cases remain to be developed. |
| Learning policy | ICC research for controller learning/selection where applicable; local tool research for domain-specific mathematical use. No independent Learn tool or mandatory Core service now. | Bayesian belief updates, experiential cycles, rate-distortion, policy selection and coupled updates do not share one demonstrated standalone target merely because they are labelled learning. Recover each under its actual input/output, assumptions and consumer; retain unplaced general learning research. Do not silently admit the eleven historical operators or assume a neutral cost prior is calibrated. |
| Structural model reconstruction | Architect for architecture-relative modelling; SMTM for mathematical formalization; retain the broader model-reconstruction question as research rather than creating a generic Model tool now. | Architect already needs a representation of structure to evaluate organization. MTA generates structural hypotheses, selects an analysis package and reconstructs a protected model using host providers; recover only relevant structural operations, not the assumption that all modelling is architecture. If a concrete independent non-architectural/non-mathematical model-reconstruction job is established, reopen this disposition. |
| Transfer authorization and placement | **Transfer**, independent candidate for evaluating and producing a licensed, provenance-preserving transfer plan or candidate target integration. | Given source knowledge, candidate destinations, target jobs, bridge evidence and ownership, determine transferable content, applicability, duplication, target effect and disposition; preserve provenance, existing authority and source functionality. Unlike Consolidate, a transfer can be valuable without redundancy reduction or source deletion; unlike File Sorter, semantic applicability is central. Mutation, retirement and cross-repository writes require separately authorized execution and independent verification. Legacy TransferCore full identity remains OPEN. TRC is Tool Run Closure and remains separate. |
| User requirement recovery | **Requirements**, independent information candidate. | Given attributed statements/evidence and a declared subject, recover requirements, prohibitions, preferences, uncertainties and conflicts without treating recency or repetition as authority. A user may have an unchanged Goal while imposing a new constraint or conflicting preference; neither is necessarily a goal-bearing target. Goal retains goal recovery and may accept requirements as typed attachments. Recover Desired Jane's polarity/evidence semantics and relevant LambdaMath entry-state uncertainty without presuming they cover the entire requirements job. No mutation, unsupported inference or activation authority. |

The proposed new Verify job evaluates whether the available evidence licenses a specific claim under a declared contract. It does not become a mandatory reviewer of every other tool. Reconcile produces a justified state candidate, Transfer produces a licensed target-relative candidate, and Requirements produces an evidence-grounded requirement contract. Any operation-specific handoff may be supplied by an alternative admitted provider; a combined workflow is optional. Do not admit a tool until its own specification, preservation/limitation obligations, independent use cases, mathematical and runtime qualification are addressed.

**Candidate inventory after the pass:** eleven existing tools (including deferred PD/PDAudit), eleven proposed independent additions (Question, Observe, Currentness, Search, Solve, Prose, Project Manager, Reconcile, Verify, Transfer, Requirements), and ICC as separate optional controller. The resulting count of 22 prospective tools excludes ICC and external applications; it is not a target or current executable count. No proposed name is an approved rename. Compile, Model, Learn and Discriminate are not recommended as additional independent tools on the inspected basis; the historical obligations and explicit reopening conditions above preserve their possible contributions.

Source anchors: [Discriminator](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/discriminator.py), [Reconciler](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/reconcile.py), [RecursiveCompiler](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/recursive_compiler.py), [HistoricalReconstruction](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/historical_reconstruction.py), [ProofCore](https://github.com/thytabakman-jpg/Reaserch/blob/main/Shared%20Tool%20System/Tool%20Design%20and%20Evolution/Tool%20Lineage/PROOFCORE_FULL_TOOL_001_2026-09-26.md), [learning operators](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/learning_operator_tools.py), [MTA](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/mta.py), [TransferCore vNext](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Projects/Project%20and%20Information%20Management/Project%20Anatomy/TRANSFERCORE_VNEXT_CANDIDATE.md), [Desired Jane](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/desired_jane.py), [LambdaMath](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/lambda_math.py). These are source-level comparisons; no native Architect run or new runtime test is claimed for this pass.

**Refresh disposition:** this is a documentation-only proposal refinement. Existing source authority, executable interfaces, portable membership and tests are unchanged. No release is triggered by this change alone. Next development work is to recover and qualify source mathematics in the existing specifications and stage candidate specifications independently, preserving source provenance and testing each bounded implementation before distribution. The previous OPEN verification receipt remains historical and is not superseded by a declaration of global closure.

### 9.5 Bounded development batch 1

Goal native recovery CLOSED_RELATIVE; Architect declared ownership RESOLVED_IN_DECLARATIONS for eleven candidate jobs, zero cycles in the proposed independent-module graph, semantic adequacy OPEN. Source Goal and Architect blobs matched the frozen main tree. Four candidates implemented: Question, Observe, Requirements, Currentness. Their specifications and independent tests now govern bounded scope; all four are standard-library-only. 94 baseline tests and 17 new tests passed (111 total). Existing source modules and tests unchanged. Seven independent candidates remain to develop: Search, Solve, Prose, Project Manager, Reconcile, Verify, Transfer. Full semantic recovery and qualification remain OPEN. Portable synchronization pending; no change to controller or Core required.

### 9.6 Bounded development batch 2

All eleven proposed independent jobs now have native modules, governing specifications and focused tests. The seven additional modules are Search, Solve, Prose, Project Manager, Reconcile, Verify and Transfer. All are standard-library-only with no cross-tool imports or mandatory ICC. 94 baseline and 42 added tests passed (136 total). The historical proposed inventory in §9.4 is now realized at bounded initial scope, not full historical equivalence. PD/PDAudit remains deferred. Existing tools, Core and ICC source unchanged in both batches. Their broader mathematical integration, further semantic qualification and persistent distribution refresh remain separate work. No new tool invokes an external mutation or authorizes one.

### 9.7 Portable refresh disposition

All eleven new independently callable tools are available in the verified v1.8 portable distribution. See the [release receipt](README.md#personal-tools-v18-portable-release-receipt). All 47 scoped Python identities and 136 tests verified after persistent Library retrieval. Fresh-chat discovery, full semantic qualification, historical research integration into both existing and new tools, and retirement of prior releases remain OPEN. No new runtime import edges were introduced.

## Navigation recovery disposition

The historical candidate rows above retain their original research context; this current disposition supersedes their OPEN placement for the bounded navigation and hierarchical closure jobs only. Compile Dependency's reference indexing, path checking and explicit mapped candidate repairs enter Knowledge Web Explorer; RecursiveCompiler's hierarchical closure enters Verify. General defect correction stays with Repair, structural judgment with Architect, optional coordination with ICC. Legacy renderer, inventory rewriting, cross-repository/code/configuration scanning, advanced parsing, typed semantic prerequisite recovery, cache rechecks and configured historical closure remain separate or OPEN. No new Core abstraction, production dependency or compulsory workflow. A change to Explorer affects its specification, implementation, focused test, navigation composition test, documentation index and this map; Verify changes affect its specification, implementation, focused and composition tests. All unrelated runtime modules remain unchanged. At the time of navigation recovery, root scope and portable distribution required refresh. That refresh was completed in v1.9 and superseded by verified v1.10. Prior source is retained pending fidelity and dependency review. 156 candidate tests passed in the v1.9 scope. See [release receipt](README.md#personal-tools-v19-portable-release-receipt).

### ICC mathematical recovery refresh

ICC 1.2 changes only its optional controller contract and implementation plus focused/composition tests and these derived documentation claims. See [recovery dispositions](../ICC/ICC%20Specification.md#historical-mathematical-recovery-disposition). Goal, Architect, Transfer, Question, Observe, Reconcile, Verify, Raise the Ceiling and other independent implementations and contracts are unchanged; no new import or mandatory tool sequence. Existing fixed-inventory callers need no callback; opt-in callers use current state.required for closure. Native regression and composition suite: 174 passed. Unknown external or dynamic consumers remain OPEN; portable release refresh is required because two scoped source blobs changed. Historical source retirement is not authorized by this change.

### ICC118 completion enforcement refresh

ICC 1.3 owns continuation and optional independent completion challenge; Verify 1.2 owns claim-relative residual and coverage verification. Both implementations remain independently callable with no new production import edge. Update ICC and Verify specifications, implementations, focused tests (including composed challenge), this map and documentation index; root version and portable receipt follow verified distribution refresh. Goal, Architect, Transfer, Question, Observe, Reconcile, Core and other scoped tools retain their governing jobs and unchanged code. Host-supplied witness truth, independent coverage adequacy, live action discovery, external authority and unknown dynamic consumers remain OPEN. Native 187-test suite passes. Do not infer complete historical recovery or retire sources.

### Local AI source integration and responsibility boundary

[Local AI](Tool%20Specifications/Local%20AI%20Specification.md) owns optional local proposal transport and structural admission; host owns server/model admission, resource allocation and execution authority; Verify and the actual consumer own independent evaluation. No Core or ICC dependency or mandatory workflow is introduced. [Source integration](https://github.com/thytabakman-jpg/Personal-Tools/commit/72b9572ee442453fd8f124f54e9bcfdd8a58a21b) adds three files, preserving all prior runtime inputs. [Desktop evidence](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47713577415): 12 focused controlled transport tests, 275 full-suite tests, real inference NOT_RUN. External engine/model availability and portable synchronization remain OPEN. This refresh changes the affected source inventory and navigation only, not historical candidate dispositions.

### Pedagogy initial source addition

- [Pedagogy specification](Tool%20Specifications/Pedagogy%20Specification.md) owns instructional communication fitness and the design-dimension atlas; [module](../Tools/pedagogy.py) realizes bounded declared coverage, hue geometry, contrast, protection and outcome comparison; [tests](../Tests/test_pedagogy.py) independently cover these operations.
- Independent standard-library implementation; no Core, ICC, existing tool or workflow modifications. Goal, Architect, Prose, Raise the Ceiling and other tools remain optional providers with distinct jobs. No competing tool authority or runtime dependency introduced. Current-main full regression, portable refresh, dynamic consumer discovery and semantic/empirical qualification OPEN. Earlier inventory counts are historical or pre-addition.

## Bounded continuity refinement crosswalk

| Source | Governing evidence and impact |
|---|---|
| [Reconcile](../Tools/reconcile.py) | Explicit absence and common-base candidate; [specification](Tool%20Specifications/Reconcile%20Specification.md). |
| [Currentness](../Tools/currentness.py) | Manifest coverage; [specification](Tool%20Specifications/Currentness%20Specification.md). |
| [Observe](../Tools/observe.py) | Receipt scope and conflicts; [specification](Tool%20Specifications/Observe%20Specification.md). |
| [Architect](../Tools/architect.py) | Declared provider and handoff coverage; [specification](Tool%20Specifications/Architect%20Specification.md). |
| [Plan](../Tools/plan.py) | Pinned route eligibility and dependency-ready adaptive phases; [specification](Tool%20Specifications/Plan%20Specification.md). |
| [Continuity resource tests](../Tests/test_continuity_resource.py), [individual ICC regressions](../Tests/test_continuity_icc.py) | Test-only imports across five tools; no new production dependency, authority, or mandatory composition. |

### Plan dependency-discovery refinement

Plan owns the actionability assessment, including independently discovered prerequisites, missing work and missing transitive precedence. Semantic providers supply scope and evidence; Architect, Integrity and other relevant tools remain optional contributors, not new runtime prerequisites. Structural graph validity alone is not a dependency coverage certificate. See [Plan 1.3](Tool%20Specifications/Plan%20Specification.md#dependency-discovery-and-actionability-refinement). No production import edges changed; 448 local tests passed on the updated portable-scope candidate. External semantic qualification and portable distribution refresh remain OPEN.

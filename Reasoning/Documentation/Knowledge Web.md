# Personal Tools Knowledge Web

Version: 1.27 | The registry and its counts are a historical bounded snapshot, not a verified inventory of current `main`. Relationship, inventory-currentness and semantic qualification remain OPEN.


## Navigation acceptance test

For a real change request, identify the owning README from [Find what you need](#2-find-what-you-need), locate the exact editable source, and follow one downstream consumer or deployment boundary. Record separately: **verified current source**, **historical registry claim**, and **not yet checked**. A reachable link is not evidence that a file is the canonical owner. If a registry row conflicts with a current subsystem README, use the owner and investigate the registry entry before editing. A successful navigation test ends with the right source, a concrete verification method and the correct publication destination, not merely an opened document.

## Registry versus task route

**Navigation rule:** use the short task route to select the correct owner; inspect the registry only to trace a specific dependency or locate an unfamiliar file. The registry is not a mandate to read every file before editing. Relationship entries describe potential change impact, not proof of runtime invocation. Check actual source, manifest, callers and tests before claiming a dependency is active. Current public visual ownership is defined by the [Triangles](../../Applications/Triangles/README.md), [Gallery](../../Applications/Triangle%20Gallery/README.md) and [Library](../../docs/README.md) entry points.

## Navigation layers

1. **Choose the task:** use [Find what you need](#2-find-what-you-need) for a direct owner and implementation route.
2. **Trace dependencies:** use [Explicit local source relationships](#5-explicit-local-source-relationships) and [Change-impact guide](#6-change-impact-guide) before moving code or editing consumers.
3. **Browse exhaustively only when needed:** [File registry](#4-file-registry) is an inventory, not a prerequisite to every task.
4. **Read historical and specialised notes last:** later research sections preserve evidence but do not override the current owner, tests or live deployment.

## 1. Purpose and scope

Find the maintained file that owns a job, understand its relationships and identify what may be affected by a change. This is the repository's architectural navigation index, not a second specification, research archive, execution controller or proof of tool qualification.

The [repository goal](../../README.md) and [Tool Documentation Standard](Tool%20Documentation%20Standard.md) govern the system. Use the linked authority for definitions, code, tests and evidence. Do not infer a mandatory workflow from an optional collaboration.

## 2. Find what you need

For public visual systems, the [Triangles README](../../Applications/Triangles/README.md) and [Drawing Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md) provide task-specific paths; this repository-wide registry does not replace their implementation links.

| Task | Start here |
|---|---|
| Review educational transitions and distinguish related visual symbols | [Learning journeys and visual distinctions](Tool%20Specifications/Pedagogy%20Specification.md#learning-journeys-and-visual-distinctions-v110); existing tool owners retain their distinct jobs. |
| Find public Triangles 3D terminal implementation | [Triangles README](../../Applications/Triangles/README.md) → [native camera and projector](../../Applications/Triangles/src/components/runtime/geometry.js) → [terminal dispatch](../../Applications/Triangles/src/components/runtime/object-definitions.js) → [Gallery camera adapter](../../Applications/Triangles/src/component-gallery-adapter.js) → [terminal semantics](../../Applications/Triangles/Documentation/Terminal%20Object%20Audit.md); private Study Guide publication remains separate. |
| Understand the system's purpose | [Repository README](../../README.md) |
| Find a tool's governing contract | [Tool specifications](#tool-specifications-26) or [documentation index](README.md) |
| Locate the current portable runtime | [Stable Library discovery and refresh](Operations.md#portable-release-synchronization); use the Operations Map's current runtime folder and source-equivalent manifests, not a numbered release pointer. |
| Find executable code | [Tools directory](../Tools/) and [file registry](#4-file-registry) |
| Discover available native operations and package scope | [Activation](../Core/activation.py), [Tool Continuity](Tool%20Continuity.md) and [GitHub integration](Integration/README%20GitHub%20Integration.md) |
| Find verification or test evidence | [Tests directory](../Tests/), the governing specification and actual receipts |
| Inspect dependencies or change impact | [Relationship types](#3-relationship-types), [explicit source relationships](#5-explicit-local-source-relationships), [change-impact guide](#6-change-impact-guide) |
| Locate host execution or maintenance routes | [Capability Knowledge Base](Capability%20Knowledge%20Base.md), [Maintenance](../../Infrastructure/Maintenance/README.md) |
| Recover earlier decisions or candidate dispositions | [Previous complete web revision](https://github.com/thytabakman-jpg/Personal-Tools/blob/890502181835dab9dd8ec8af550ff7a7381af0a7/Documentation/Knowledge%20Web.md) and the linked owner specifications |

A useful route is: **question → authoritative file → relevant relationship → verification evidence**.

## 3. Relationship types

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

## 4. File registry

The registry covers every tracked file in the inspected main tree, including this document. Paths are the stable identities; headings group the same registry rather than create additional indexes.

The registry preserves the earlier navigation content and includes all paths on the current inspected source tree. A path-derived subject is not an independently verified semantic or runtime relationship. Use §5 for the bounded explicit import evidence.

### Root files (8)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [.gitignore](../../.gitignore) | Excludes Python caches, compiled files and virtual environments from tracking | Repository-wide Git configuration; no runtime dependency. |
| [CLAUDE.md](../../CLAUDE.md) | Claude Code repository onboarding entry | Routes agents to this Knowledge Web, governing documentation and scoped verification without replacing them. |
| [Batch Execution v1.py](../../Infrastructure/Execution/Batch%20Execution%20v1.py) | Original local batch adapter | Reads a profile and JSON arguments for a private packet. |
| [Batch Execution v1.1.py](../../Infrastructure/Execution/Batch%20Execution%20v1.1.py) | Revised local batch adapter | Check compatibility with the extracted tool release before use. |
| [Private Batch v1.py](../../Infrastructure/Execution/Private%20Batch%20v1.py) | Local jobs processor | Reads jobs from standard input and writes to a new private output directory. |
| [Public Batch v1.json](../../Infrastructure/Execution/Public%20Batch%20v1.json) | Public batch request | Changing this on main triggers the public workflow. Keep private data out. |
| [README GitHub Integration.md](Integration/README%20GitHub%20Integration.md) | GitHub integration and portable execution guidance | Operational source for repository/host integration; distinct from native tool semantics. |
| [README.md](../../README.md) | Repository goal, structure, development and status | Governs all components; navigates to Core, Documentation, Tools, Tests and the documentation standard. |

### Documentation (22)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Documentation/AI Research Discovery v1.md](AI%20Research%20Discovery%20v1.md) | AI Research Discovery v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Capability Knowledge Base.md](Capability%20Knowledge%20Base.md) | Canonical cross-system route and capability evidence | Informs host route selection and Plan, Architect, ICC and Mission Control; owns neither tool semantics nor live availability. |
| [Documentation/Core.md](Core.md) | Admission rules and contract for genuinely shared operations | Specifies Core/core.py; references test_core.py and the documentation standard. |
| [Documentation/Goal AI Evaluation Protocol v1.md](Goal%20AI%20Evaluation%20Protocol%20v1.md) | Goal AI Evaluation Protocol v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Goal Applications v1.md](Goal%20Applications%20v1.md) | Goal Applications v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Goal Frame Cross-Domain Qualification v1.6.md](Goal%20Frame%20Cross-Domain%20Qualification%20v1.6.md) | Historical GoalFrame qualification at candidate v1.7 | Records synthetic provider and regression evidence; superseded in qualification scope by v1.7, retained for provenance. |
| [Documentation/Goal Frame Cross-Domain Qualification v1.7.md](Goal%20Frame%20Cross-Domain%20Qualification%20v1.7.md) | Source-backed GoalFrame qualification evidence | Records six domain fixtures and bounded tool composition; historical receipt, not a second Goal specification. |
| [Documentation/Goal Frame Source-Backed Domain Fixtures v1.0.md](Goal%20Frame%20Source-Backed%20Domain%20Fixtures%20v1.0.md) | Pinned source excerpts and six GoalFrame domain fixture records | Supports Tests/test_goal_frame_domains.py; host semantic judgments remain distinct from finite verification. |
| [Documentation/Goal Reconceptualization Candidate v1.7.md](Goal%20Reconceptualization%20Candidate%20v1.7.md) | Historical additive GoalFrame design candidate | Records earlier candidate and synthetic qualification; Goal Specification owns the current contract. |
| [Documentation/Goal Reconceptualization Candidate v1.8.md](Goal%20Reconceptualization%20Candidate%20v1.8.md) | Additive GoalFrame candidate and source-backed qualification rationale | Records design and remaining open boundaries; Goal Specification owns the current contract. |
| [Documentation/Knowledge Web.md](Knowledge%20Web.md) | Cross-file navigation, relationship and change-impact index | Owns no runtime, specification or verification authority; one stable registry path. |
| [Documentation/PD Portable Restoration v1.md](PD%20Portable%20Restoration%20v1.md) | PD Portable Restoration v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Population Opportunity Extensions.md](Population%20Opportunity%20Extensions.md) | Population Opportunity Extensions | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Portable Refresh Reconciliation v1.md](Portable%20Refresh%20Reconciliation%20v1.md) | Historical reconciliation and portable refresh receipts | Records drift, repair and actual verification; current release authority remains the documentation index. |
| [Documentation/README.md](README.md) | Documentation index and migration status | Links the standard, Core, current tool specifications and this web. |
| [Documentation/Root Cause Applications v1.md](Root%20Cause%20Applications%20v1.md) | Root Cause Applications v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Tool Collaboration and Optimization v1.md](Tool%20Collaboration%20and%20Optimization%20v1.md) | Tool Collaboration and Optimization v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Tool Collaboration and Optimization v2.md](Tool%20Collaboration%20and%20Optimization%20v2.md) | Tool Collaboration and Optimization v2 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Tool Collaboration Strategies v1.md](Tool%20Collaboration%20Strategies%20v1.md) | Tool Collaboration Strategies v1 | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Tool Continuity.md](Tool%20Continuity.md) | Tool Continuity | Documentation or provenance entry; follow the file for authoritative scope and references. |
| [Documentation/Tool Documentation Standard.md](Tool%20Documentation%20Standard.md) | Aligned thirteen-section tool/Core outlines, ten executable responsibilities, ownership and stable-path rules | Governs Core and every tool specification, implementation and test family; governs maintenance of this web. |
| [Documentation/Visual Output Specification v1.0.md](Visual%20Output%20Specification%20v1.0.md) | Visual Output Specification v1.0 | Documentation or provenance entry; follow the file for authoritative scope and references. |

### Tool specifications (26)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Documentation/Tool Specifications/Architect Specification.md](Tool%20Specifications/Architect%20Specification.md) | Contract-relative architecture analysis and improvement | Specifies architect.py; references test_architect.py; conceptually consumes a recovered GOAL contract when applicable. |
| [Documentation/Tool Specifications/Consolidate Specification.md](Tool%20Specifications/Consolidate%20Specification.md) | Redundancy removal, synthesis and preservation accounting | Specifies bounded consolidate.py; conceptual collaboration with Repair, Architect and Goal. |
| [Documentation/Tool Specifications/Currentness Specification.md](Tool%20Specifications/Currentness%20Specification.md) | Assess whether a built object's identified generation and content remain current on an admitted basis. | [Implementation](../Tools/currentness.py); [tests](../Tests/test_currentness.py); no inter-tool import. |
| [Documentation/Tool Specifications/Goal Specification.md](Tool%20Specifications/Goal%20Specification.md) | Goal recovery, protected behaviour, mathematical contract and host boundary | Specifies goal.py and GoalFrame; references Core, the four Goal test modules and bounded dependency/relationship/alignment interfaces; describes conceptual pairing with Architect. |
| [Documentation/Tool Specifications/Integrity Specification.md](Tool%20Specifications/Integrity%20Specification.md) | Directional support certificates and dependent reachability contract | Specifies integrity.py; references test_integrity.py. |
| [Documentation/Tool Specifications/Knowledge Web Explorer Specification.md](Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md) | Arbitrary-entry navigation, lexical discoverability trials, typed reference closure and candidate repairs on a frozen corpus. | [Implementation](../Tools/knowledge_web_explorer.py); [focused tests](../Tests/test_knowledge_web_explorer.py); standard library only. |
| [Documentation/Tool Specifications/Local AI Specification.md](Tool%20Specifications/Local%20AI%20Specification.md) | Bounded local model proposal transport and structural admission, never certification. | [Implementation](../Tools/local_ai.py); [focused tests](../Tests/test_local_ai.py); standard library; external explicitly admitted loopback model is optional. |
| [Documentation/Tool Specifications/Multi-Object Specification.md](Tool%20Specifications/Multi-Object%20Specification.md) | Independent joint and pair routes, residuals and reconciliation | Specifies multiobject.py; references test_multiobject.py; documents Architect cycle-helper reuse and PD conceptual mathematics. |
| [Documentation/Tool Specifications/Name Specification.md](Tool%20Specifications/Name%20Specification.md) | Evidence-relative identity-first naming contract | Specifies name.py; optional semantic providers, external mutation separate. |
| [Documentation/Tool Specifications/Observe Specification.md](Tool%20Specifications/Observe%20Specification.md) | Capture observations on isolated copies of a frozen target before reconciliation. | [Implementation](../Tools/observe.py); [tests](../Tests/test_observe.py); no inter-tool import. |
| [Documentation/Tool Specifications/PD Specification.md](Tool%20Specifications/PD%20Specification.md) | PD and PDAudit fixed-frame mathematical contracts | Specifies both operations in pd.py; references test_pd.py. |
| [Documentation/Tool Specifications/Pedagogy Specification.md](Tool%20Specifications/Pedagogy%20Specification.md) | Evidence-relative instructional communication and perceptual design | Governs pedagogy.py and focused/package tests; portable test-support file. |
| [Documentation/Tool Specifications/Plan Specification.md](Tool%20Specifications/Plan%20Specification.md) | Strategy evaluation, route fit, synthesis assessment and plan construction | Governs plan.py and test_plan.py; host supplies semantic generation, current evidence and persistence. |
| [Documentation/Tool Specifications/Project Manager Specification.md](Tool%20Specifications/Project%20Manager%20Specification.md) | Identify the observer-only executable work frontier of a declared project. | [Implementation](../Tools/project_manager.py); [tests](../Tests/test_project_manager.py); no inter-tool import. |
| [Documentation/Tool Specifications/Prose Specification.md](Tool%20Specifications/Prose%20Specification.md) | Evaluate reader-facing prose against frozen constraints, communication goals and a provisional genre-specific authorial voice profile without silent rewriting. | [Implementation](../Tools/prose.py); [tests](../Tests/test_prose.py); standard-library-only; no inter-tool import. |
| [Documentation/Tool Specifications/Question Specification.md](Tool%20Specifications/Question%20Specification.md) | Evaluate worthwhile questions against evidence-grounded benefits and burden. | [Implementation](../Tools/question.py); [tests](../Tests/test_question.py); no inter-tool import. |
| [Documentation/Tool Specifications/Raise the Ceiling Specification.md](Tool%20Specifications/Raise%20the%20Ceiling%20Specification.md) | Strict same-frame successor frontier contract | Specifies raise_the_ceiling.py; references test_raise_the_ceiling.py. |
| [Documentation/Tool Specifications/Reconcile Specification.md](Tool%20Specifications/Reconcile%20Specification.md) | Produce a coherent attributed state candidate from admitted prior and incoming assertions. | [Implementation](../Tools/reconcile.py); [tests](../Tests/test_reconcile.py); no inter-tool import. |
| [Documentation/Tool Specifications/Repair Specification.md](Tool%20Specifications/Repair%20Specification.md) | Defect correction and independent verification | Specifies bounded repair.py; conceptual collaboration with Consolidate and other analysis tools. |
| [Documentation/Tool Specifications/Requirements Specification.md](Tool%20Specifications/Requirements%20Specification.md) | Recover attributed requirements and preferences on declared coordinates. | [Implementation](../Tools/requirements.py); [tests](../Tests/test_requirements.py); no inter-tool import. |
| [Documentation/Tool Specifications/Root Cause Specification.md](Tool%20Specifications/Root%20Cause%20Specification.md) | Evidence-relative causal discrimination contract | Specifies root_cause.py; references test_root_cause.py. |
| [Documentation/Tool Specifications/Search Specification.md](Tool%20Specifications/Search%20Specification.md) | Retrieve relevant evidence from a declared corpus. | [Implementation](../Tools/search.py); [tests](../Tests/test_search.py); no inter-tool import. |
| [Documentation/Tool Specifications/Show Me The Math Specification.md](Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md) | Mathematical discovery, formalization and verification methodology | Specifies show_me_the_math.py and its dedicated tests; applies conceptually to other tool specifications without owning their mathematics. |
| [Documentation/Tool Specifications/Solve Specification.md](Tool%20Specifications/Solve%20Specification.md) | Evaluate problem-solution alternatives against required effects and protections. | [Implementation](../Tools/solve.py); [tests](../Tests/test_solve.py); no inter-tool import. |
| [Documentation/Tool Specifications/Transfer Specification.md](Tool%20Specifications/Transfer%20Specification.md) | Evaluate a proposed knowledge transfer for target-relative applicability, license, effect and preservation. | [Implementation](../Tools/transfer.py); [tests](../Tests/test_transfer.py); no inter-tool import. |
| [Documentation/Tool Specifications/Verify Specification.md](Tool%20Specifications/Verify%20Specification.md) | Assess claim-relative witness conjunction, declared hierarchical closure and completion residual coverage. | [Implementation](../Tools/verify.py); [tests](../Tests/test_verify.py); no inter-tool import. |

### Core (10)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Core/activation.py](../Core/activation.py) | Portable package verification and native operation discovery | Checks the declared source manifest; see [Tool Continuity](Tool%20Continuity.md). |
| [Core/collaboration.py](../Core/collaboration.py) | Shared collaboration application interface | Imports Core/performance.py; connects admitted providers without assigning their governing jobs. |
| [Core/core.py](../Core/core.py) | Shared admitted core primitives, profiles and cycle engine | Imported by Architect, Goal and Plan; see Core specification. |
| [Core/evidence.py](../Core/evidence.py) | Shared evidence representation | Core support; inspect source for exact contracts. |
| [Core/performance.py](../Core/performance.py) | Shared performance support | Imported by Core/collaboration.py. |
| [Core/research_discovery.py](../Core/research_discovery.py) | Research discovery and capability selection support | Explicit imports of ICC and selected specialist modules; see §5. |
| [Core/semantic.py](../Core/semantic.py) | Source-bound semantic admission and review validation | Imported by Goal, Plan, Verify and ICC; does not certify independent semantic truth. |
| [Core/strategies.py](../Core/strategies.py) | Job-relative collaboration strategy support | Imports Core/collaboration.py; see [strategy documentation](Tool%20Collaboration%20Strategies%20v1.md). |
| [Core/finding_review.py](../Core/finding_review.py) | Shared finding review and evidence admission | Imports Core/semantic.py; consumed by ICC/icc.py; see focused finding review tests. |
| [Core/goal_host.py](../Core/goal_host.py) | Host-provided Goal referent discovery adapter | Imports Tools/goal.py; connector observations remain host-owned. |

### Tools (26)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Tools/architect.py](../Tools/architect.py) | Architecture analysis, declared graph paths, cycle, ownership and hierarchy diagnostics | Imports Core/core.py for cycle analysis; supplies cycle helper to Multi-Object; see §5 and focused tests. |
| [Tools/consolidate.py](../Tools/consolidate.py) | Bounded exact grouping and preservation mapping | Standard library only; tested by test_consolidate.py. |
| [Tools/currentness.py](../Tools/currentness.py) | Bounded Currentness realization | Standard library only. |
| [Tools/goal.py](../Tools/goal.py) | Goal recovery, source-bound semantic review, GoalFrame and goal-relative dependency assessment | Implements Goal contract; explicit local imports include Core/core.py, Core/semantic.py, Multi-Object, PD, Question and Show Me the Math; see §5. |
| [Tools/integrity.py](../Tools/integrity.py) | Directional support certificates and dependent reachability bounded candidate | Standard library only; imported by test_integrity.py. |
| [Tools/knowledge_web_explorer.py](../Tools/knowledge_web_explorer.py) | Frozen-corpus navigation, target-blind lexical discovery, reference diagnostics, closure and repair candidate evaluation | Implements Knowledge Web Explorer specification; standard library only; no external mutation. |
| [Tools/local_ai.py](../Tools/local_ai.py) | Local proposal transport, input/output admission and smoke fixture | No inter-tool production import; no install, server launch or fallback. |
| [Tools/multiobject.py](../Tools/multiobject.py) | Multi-object orchestration, declared-reference, finite projection-rank and evidence-rule providers | Implements bounded MultiObject behaviour; provider methods conditionally import cyclic_components from architect.py; imported by test_multiobject.py. |
| [Tools/name.py](../Tools/name.py) | Bounded name selection | Standard library only; tested by test_name.py. |
| [Tools/observe.py](../Tools/observe.py) | Isolated observation capture and bounded admitted feature-coverage sample selection | Standard library only; cross-language behavioural contract with File Sorter, not a runtime import. |
| [Tools/pd.py](../Tools/pd.py) | Fixed-frame result partitions and minimal sensitive supports; PDAudit extension | Portable PD/PDAudit restored; see [restoration](PD%20Portable%20Restoration%20v1.md) and test_pd.py. |
| [Tools/pedagogy.py](../Tools/pedagogy.py) | Instructional review, representations, perceptual colour and evidence-relative comparisons | Current source contains function-local imports of Show Me the Math, Prose and Name; see §5 and Pedagogy specification. |
| [Tools/plan.py](../Tools/plan.py) | Goal-relative planning, route and continuity analysis | Imports Core/core.py and Core/semantic.py; see Plan specification and tests. |
| [Tools/project_manager.py](../Tools/project_manager.py) | Bounded Project Manager realization | Standard library only. |
| [Tools/prose.py](../Tools/prose.py) | Bounded Prose realization: legacy acceptance, exact weighted coverage, conservative interval comparison, opt-in writing diagnostics, genre-specific voice profiles, descriptive diagnostics and candidate-bound semantic evidence. | Standard library only; excludes assistant drafts, peer posts and quoted material from voice samples; no automatic rewriting or author identification. |
| [Tools/question.py](../Tools/question.py) | Bounded Question realization | Standard library only. |
| [Tools/raise_the_ceiling.py](../Tools/raise_the_ceiling.py) | Strict same-frame successor frontier bounded candidate | Standard library only; imported by test_raise_the_ceiling.py. |
| [Tools/reconcile.py](../Tools/reconcile.py) | Bounded Reconcile realization | Standard library only. |
| [Tools/repair.py](../Tools/repair.py) | Bounded predicate-based repair evaluation | Standard library only; tested by test_repair.py. |
| [Tools/requirements.py](../Tools/requirements.py) | Bounded Requirements realization | Standard library only. |
| [Tools/root_cause.py](../Tools/root_cause.py) | Evidence-relative causal discrimination bounded candidate | Standard library only; imported by test_root_cause.py. |
| [Tools/search.py](../Tools/search.py) | Bounded Search realization | Standard library only. |
| [Tools/show_me_the_math.py](../Tools/show_me_the_math.py) | Bounded exact discovery, structural diagnostics and systematic source refinement | Implements part of SMTM specification; covered by test_show_me_the_math.py and test_math_source_refinement.py; no local runtime imports. |
| [Tools/solve.py](../Tools/solve.py) | Bounded Solve realization | Standard library only. |
| [Tools/transfer.py](../Tools/transfer.py) | Bounded Transfer realization | Standard library only. |
| [Tools/verify.py](../Tools/verify.py) | Claim-relative and grounded verification | Imports Core/semantic.py; see Verify specification and tests. |

### ICC (2)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [ICC/ICC Specification.md](../ICC/ICC%20Specification.md) | Optional controller contract, selection, continuation and completion | Specifies ICC/icc.py; governs the separate host interface, optional goal-relative obligation introduction, independent completion challenge, isolated receipts, transition ledger, evidence-basis reentry and qualification. |
| [ICC/icc.py](../ICC/icc.py) | Optional controller and admitted collaboration/closure orchestration | Imports Core/research_discovery.py and Core/semantic.py; this does not make ICC mandatory. |

### Tests (77)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Tests/test_activation_and_terminology.py](../Tests/test_activation_and_terminology.py) | Regression/verification entry: activation and terminology | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_adaptive_plan.py](../Tests/test_adaptive_plan.py) | Regression/verification entry: adaptive plan | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_algorithm_optimization.py](../Tests/test_algorithm_optimization.py) | Regression/verification entry: algorithm optimization | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_architect.py](../Tests/test_architect.py) | Graph, ownership, unit-job, closure and hierarchy coverage checks | Imports Architect's bounded interfaces; verification evidence is recorded in the Architect specification. |
| [Tests/test_collaboration.py](../Tests/test_collaboration.py) | Regression/verification entry: collaboration | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_consolidate.py](../Tests/test_consolidate.py) | Bounded consolidation contract tests | Three tests passed in ordinary Python; broader semantic qualification OPEN. |
| [Tests/test_continuity_icc.py](../Tests/test_continuity_icc.py) | Regression/verification entry: continuity icc | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_continuity_resource.py](../Tests/test_continuity_resource.py) | Regression/verification entry: continuity resource | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_core.py](../Tests/test_core.py) | Recurrence identity selection check | Imports recurrence_engine_for from core.py; witnesses part of Core.md. |
| [Tests/test_currentness.py](../Tests/test_currentness.py) | Independent Currentness tests | Imports its own implementation. |
| [Tests/test_full_collaboration.py](../Tests/test_full_collaboration.py) | Regression/verification entry: full collaboration | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal_applications.py](../Tests/test_goal_applications.py) | Regression/verification entry: goal applications | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal_dependencies.py](../Tests/test_goal_dependencies.py) | Goal dependency assessment and integration regressions | Verifies typed prerequisite admission, direct and indirect paths, missing targets, cyclic components, scoped readiness, configured gate, legacy warnings and host-mediated Plan dependency review. |
| [Tests/test_goal_evaluation.py](../Tests/test_goal_evaluation.py) | Regression/verification entry: goal evaluation | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal_frame_domains.py](../Tests/test_goal_frame_domains.py) | Source-backed GoalFrame fixtures and bounded cross-tool qualification | Verifies six distinct domains and admitted native compositions; semantic completeness remains OPEN. |
| [Tests/test_goal_frame.py](../Tests/test_goal_frame.py) | GoalFrame root recovery, topology, receipt and relation-handoff regressions | Verifies the bounded GoalFrame extension in Tools/goal.py and its optional Multi-Object adapter. |
| [Tests/test_goal_guide.py](../Tests/test_goal_guide.py) | Regression/verification entry: goal guide | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal_icc_campaign.py](../Tests/test_goal_icc_campaign.py) | Regression/verification entry: goal icc campaign | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal_plan_continuity.py](../Tests/test_goal_plan_continuity.py) | Regression/verification entry: goal plan continuity | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal_semantic_scenarios.py](../Tests/test_goal_semantic_scenarios.py) | Regression/verification entry: goal semantic scenarios | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_goal.py](../Tests/test_goal.py) | No-evidence and missing-MT OPEN checks | Imports recover_goal and recover_goal_configured from goal.py; partial evidence for Goal specification. |
| [Tests/test_grounded_semantics.py](../Tests/test_grounded_semantics.py) | Regression/verification entry: grounded semantics | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_icc_pedagogy.py](../Tests/test_icc_pedagogy.py) | Regression/verification entry: icc pedagogy | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_icc.py](../Tests/test_icc.py) | Controller verification | Imports ICC.icc, Name, Architect and Verify for native composed cases; 23 controller tests in the 187-test source suite. |
| [Tests/test_integration.py](../Tests/test_integration.py) | Bounded cross-tool verification on actual source inventory | Executes nine in-scope families and existing Core dependency; two tests passed. No runtime consumer or central controller. |
| [Tests/test_integrity.py](../Tests/test_integrity.py) | Focused positive and negative contract cases | Tests integrity.py; included in the verified v1.10 suite. |
| [Tests/test_knowledge_web_explorer.py](../Tests/test_knowledge_web_explorer.py) | Independent frozen-corpus navigation, lexical discoverability and repair tests | Verifies Tools/knowledge_web_explorer.py; no production dependency. |
| [Tests/test_local_ai.py](../Tests/test_local_ai.py) | Controlled transport and failure fixtures | Imports its own implementation; no actual model qualification. |
| [Tests/test_math_campaign.py](../Tests/test_math_campaign.py) | Regression/verification entry: math campaign | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_multiobject.py](../Tests/test_multiobject.py) | Bounded Multi-Object regression, finite projection and signed-rule proof-replay tests | Exercises the orchestration and three admitted providers; full semantic qualification remains OPEN. |
| [Tests/test_name_shared.py](../Tests/test_name_shared.py) | Shared Name contract verification fixtures | Tests the Name implementation; no production dependency. |
| [Tests/test_name.py](../Tests/test_name.py) | Focused naming contract tests | Ten passed in ordinary Python; full semantic qualification OPEN. |
| [Tests/test_navigation_integration.py](../Tests/test_navigation_integration.py) | Actual ICC audit/candidate/Verify composition and source-preservation witness. | Test-only imports of ICC, Explorer and Verify; no new production import edge. |
| [Tests/test_observe.py](../Tests/test_observe.py) | Independent Observe and coverage-selection regression tests | Imports its own implementation; shared fixture and finite cross-language coverage comparisons. |
| [Tests/test_opportunity_extensions.py](../Tests/test_opportunity_extensions.py) | Regression/verification entry: opportunity extensions | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pd.py](../Tests/test_pd.py) | Minimal support, collapse, invalid frame and audit preservation checks | Imports run_pd and run_pd_audit from pd.py; partial evidence for PD specification. |
| [Tests/test_pedagogy_ai_research.py](../Tests/test_pedagogy_ai_research.py) | Regression/verification entry: pedagogy ai research | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_cross_tool.py](../Tests/test_pedagogy_cross_tool.py) | Regression/verification entry: pedagogy cross tool | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_discriminating_probes.py](../Tests/test_pedagogy_discriminating_probes.py) | Regression/verification entry: pedagogy discriminating probes | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_extensions.py](../Tests/test_pedagogy_extensions.py) | Regression/verification entry: pedagogy extensions | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_math.py](../Tests/test_pedagogy_math.py) | Regression/verification entry: pedagogy math | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_operational.py](../Tests/test_pedagogy_operational.py) | Regression/verification entry: pedagogy operational | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_package.py](../Tests/test_pedagogy_package.py) | Cross-artifact Pedagogy contract checks | Reads the exact Pedagogy specification; portable support dependency. |
| [Tests/test_pedagogy_population.py](../Tests/test_pedagogy_population.py) | Regression/verification entry: pedagogy population | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy_self_review.py](../Tests/test_pedagogy_self_review.py) | Regression/verification entry: pedagogy self review | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_pedagogy.py](../Tests/test_pedagogy.py) | Instructional design and colour mathematics verification | Tests pedagogy.py; empirical learning effectiveness remains OPEN. |
| [Tests/test_performance.py](../Tests/test_performance.py) | Regression/verification entry: performance | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_plan_pedagogy.py](../Tests/test_plan_pedagogy.py) | Regression/verification entry: plan pedagogy | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_plan.py](../Tests/test_plan.py) | 50 native Plan contract and adversarial regressions | Imports Tools.plan; tests only, no production import dependency. |
| [Tests/test_project_manager.py](../Tests/test_project_manager.py) | Independent Project Manager tests | Imports its own implementation. |
| [Tests/test_prose_load_bearing.py](../Tests/test_prose_load_bearing.py) | Regression/verification entry: prose load bearing | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_prose_sense_links.py](../Tests/test_prose_sense_links.py) | Regression/verification entry: prose sense links | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_prose.py](../Tests/test_prose.py) | Independent Prose tests covering legacy acceptance, communication mathematics, historical diagnostics and author-voice evidence binding. | Imports its own implementation; current full-suite qualification remains OPEN. |
| [Tests/test_question.py](../Tests/test_question.py) | Independent Question tests | Imports its own implementation. |
| [Tests/test_raise_the_ceiling.py](../Tests/test_raise_the_ceiling.py) | Focused positive and negative contract cases | Tests raise_the_ceiling.py; scoped tests passed in the bounded bootstrap. |
| [Tests/test_reconcile.py](../Tests/test_reconcile.py) | Independent Reconcile tests | Imports its own implementation. |
| [Tests/test_relevance_recovery.py](../Tests/test_relevance_recovery.py) | Regression/verification entry: relevance recovery | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_repair.py](../Tests/test_repair.py) | Bounded repair contract tests | Four tests passed in ordinary Python; broader semantic qualification OPEN. |
| [Tests/test_requirements.py](../Tests/test_requirements.py) | Independent Requirements tests | Imports its own implementation. |
| [Tests/test_research_discovery.py](../Tests/test_research_discovery.py) | Regression/verification entry: research discovery | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_root_cause_applications.py](../Tests/test_root_cause_applications.py) | Regression/verification entry: root cause applications | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_root_cause.py](../Tests/test_root_cause.py) | Focused positive and negative contract cases | Tests root_cause.py; included in the verified v1.10 suite. |
| [Tests/test_search.py](../Tests/test_search.py) | Independent Search tests | Imports its own implementation. |
| [Tests/test_selection_review.py](../Tests/test_selection_review.py) | Regression/verification entry: selection review | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_show_me_the_math.py](../Tests/test_show_me_the_math.py) | Bounded discovery and minimax checks, polynomial oracle and negative cases | Imports show_me_the_math from Tools; partial evidence for the SMTM specification. |
| [Tests/test_solve.py](../Tests/test_solve.py) | Independent Solve tests | Imports its own implementation. |
| [Tests/test_system_pedagogy.py](../Tests/test_system_pedagogy.py) | Regression/verification entry: system pedagogy | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_tool_strategies.py](../Tests/test_tool_strategies.py) | Regression/verification entry: tool strategies | Test filename identifies review subject; exact exercised targets and coverage require source inspection. |
| [Tests/test_transfer.py](../Tests/test_transfer.py) | Independent Transfer tests | Imports its own implementation. |
| [Tests/test_verify.py](../Tests/test_verify.py) | Independent Verify tests | Imports its own implementation. |
| [Tests/test_finding_review.py](../Tests/test_finding_review.py) | Finding review regression tests | See Core/finding_review.py and the exact test assertions. |
| [Tests/test_goal_file_resolution.py](../Tests/test_goal_file_resolution.py) | Goal file-resolution regression tests | See Tools/goal.py; exact coverage is defined by the test. |
| [Tests/test_goal_host.py](../Tests/test_goal_host.py) | Goal host adapter regression tests | See Core/goal_host.py; exact coverage is defined by the test. |
| [Tests/test_goal_object_resolution.py](../Tests/test_goal_object_resolution.py) | Goal object-resolution regression tests | See Tools/goal.py; exact coverage is defined by the test. |
| [Tests/test_grounded_finding_evidence.py](../Tests/test_grounded_finding_evidence.py) | Grounded finding evidence regression tests | See Core/finding_review.py and ICC/icc.py; inspect exact test assertions. |
| [Tests/test_math_source_refinement.py](../Tests/test_math_source_refinement.py) | Systematic source refinement regression tests | Verifies bounded probes, review, counterexamples, alternatives, cycles and open coverage in Tools/show_me_the_math.py. |
| [Tests/test_receipt_delivery.py](../Tests/test_receipt_delivery.py) | Receipt delivery regression tests | Inspect exact assertions for delivery and receipt boundaries. |

### Benchmarks (2)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Benchmarks/__init__.py](../Benchmarks/__init__.py) | Benchmark package marker | Navigation only; not a specialist operation. |
| [Benchmarks/goal_evaluation.py](../Benchmarks/goal_evaluation.py) | Goal evaluation benchmark implementation | See [Goal AI Evaluation Protocol](Goal%20AI%20Evaluation%20Protocol%20v1.md). |

### Maintenance (21)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Maintenance/capability_inventory.py](../../Infrastructure/Maintenance/capability_inventory.py) | Host-side capability inventory utility | Host-maintenance scope; inspect module and focused tests for exact dependencies. |
| [Maintenance/github_maintenance.py](../../Infrastructure/Maintenance/github_maintenance.py) | Pure branch eligibility and bounded public-runner workflow generation | Governed by maintenance README; no runtime imports. |
| [Maintenance/goal_intake.py](../../Infrastructure/Maintenance/goal_intake.py) | Host-side goal intake utility | Host-maintenance scope; inspect module and focused tests for exact dependencies. |
| [Maintenance/library_release.py](../../Infrastructure/Maintenance/library_release.py) | Host-side library release utility | Host-maintenance scope; inspect module and focused tests for exact dependencies. |
| [Maintenance/pedagogy_campaign.py](../../Infrastructure/Maintenance/pedagogy_campaign.py) | Host-side Pedagogy campaign utility | Host-maintenance scope; inspect module and focused tests for exact dependencies. |
| [Maintenance/Persistent Native Execution.md](../../Infrastructure/Maintenance/Persistent%20Native%20Execution.md) | Bounded durable execution host policy and receipts | Governs portfolio_runner.py and public workflow; does not own tool semantics. |
| [Maintenance/portfolio_feedback.py](../../Infrastructure/Maintenance/portfolio_feedback.py) | Host-side portfolio feedback utility | Host-maintenance scope; inspect module and focused tests for exact dependencies. |
| [Maintenance/portfolio_jobs.json](../../Infrastructure/Maintenance/portfolio_jobs.json) | Host-side portfolio job configuration | Inspect configuration and portfolio runner before changing a job; no inferred authorization. |
| [Maintenance/portfolio_runner.py](../../Infrastructure/Maintenance/portfolio_runner.py) | Finite persistent public job execution and state receipt handling | Host-side adapter; separate from portable scope. |
| [Maintenance/README.md](../../Infrastructure/Maintenance/README.md) | Host-side repository maintenance policy, execution boundaries and utility navigation | Governs local inventory and GitHub maintenance utilities; outside portable runtime distribution. |
| [Maintenance/repository_terminology_audit.py](../../Infrastructure/Maintenance/repository_terminology_audit.py) | Host-side repository terminology audit utility | Host-maintenance scope; inspect module and focused tests for exact dependencies. |
| [Maintenance/test_capability_inventory.py](../../Infrastructure/Maintenance/test_capability_inventory.py) | Regression/verification entry: capability inventory | Inspect [Maintenance/capability_inventory.py](../../Infrastructure/Maintenance/capability_inventory.py) and this test for exact assertions and coverage. |
| [Maintenance/test_github_maintenance.py](../../Infrastructure/Maintenance/test_github_maintenance.py) | Focused adapter regression tests | Verifies GitHub maintenance adapter outside portable scope. |
| [Maintenance/test_goal_intake.py](../../Infrastructure/Maintenance/test_goal_intake.py) | Regression/verification entry: goal intake | Inspect [Maintenance/goal_intake.py](../../Infrastructure/Maintenance/goal_intake.py) and this test for exact assertions and coverage. |
| [Maintenance/test_library_release.py](../../Infrastructure/Maintenance/test_library_release.py) | Regression/verification entry: library release | Inspect [Maintenance/library_release.py](../../Infrastructure/Maintenance/library_release.py) and this test for exact assertions and coverage. |
| [Maintenance/test_pedagogy_campaign.py](../../Infrastructure/Maintenance/test_pedagogy_campaign.py) | Regression/verification entry: pedagogy campaign | Inspect [Maintenance/pedagogy_campaign.py](../../Infrastructure/Maintenance/pedagogy_campaign.py) and this test for exact assertions and coverage. |
| [Maintenance/test_portfolio_feedback.py](../../Infrastructure/Maintenance/test_portfolio_feedback.py) | Regression/verification entry: portfolio feedback | Inspect [Maintenance/portfolio_feedback.py](../../Infrastructure/Maintenance/portfolio_feedback.py) and this test for exact assertions and coverage. |
| [Maintenance/test_portfolio_runner.py](../../Infrastructure/Maintenance/test_portfolio_runner.py) | Host queue and restart-deduplication regression tests | Verifies portfolio_runner.py; separate from portable scope. |
| [Maintenance/test_yaml_inventory.py](../../Infrastructure/Maintenance/test_yaml_inventory.py) | Inventory, classification, reference, dynamic-loader, output and read-only boundary tests | Verifies yaml_inventory.py outside portable runtime distribution. |
| [Maintenance/YAML Inventory Specification.md](../../Infrastructure/Maintenance/YAML%20Inventory%20Specification.md) | Contract, safety boundary, inventory fields, evidence strengths, outputs and local invocation | Governs yaml_inventory.py; documents candidate-only classification and explicit scan limits. |
| [Maintenance/yaml_inventory.py](../../Infrastructure/Maintenance/yaml_inventory.py) | Read-only local YAML/YML inventory, literal metadata extraction, path-reference candidates, dynamic-loader signals and independent per-file work queue | Uses Python standard library and read-only Git metadata; no network, YAML execution, source mutation or portable runtime imports. |

### Workflows (5)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [.github/workflows/Public Batch v1.yml](../../.github/workflows/Public%20Batch%20v1.yml) | Public document batch | Reads Public Batch v1.json on a matching main push or manual dispatch. Restricted to the public repository and owner. |
| [.github/workflows/clean-integrated-branches.yml](../../.github/workflows/clean-integrated-branches.yml) | Manually dispatched, ancestry-checked integrated branch cleanup | Repository administration; guarded public main push on its own workflow path and manual dispatch; no runtime dependency. |
| [.github/workflows/goal-frame-tests.yml](../../.github/workflows/goal-frame-tests.yml) | GoalFrame and Multi-Object regression workflow | Main/path-filtered push and pull-request triggers; manual dispatch. Runs Python 3.12/3.13 tests; not a production dependency or execution authorization. |
| [.github/workflows/persistent-native-execution.yml](../../.github/workflows/persistent-native-execution.yml) | Bounded public persistent native execution | Path-scoped public Linux jobs; execution-state receipts; no semantic generation or private dispatch. |
| [.github/workflows/portable-source-export.yml](../../.github/workflows/portable-source-export.yml) | Public commit-pinned runtime export and regression | Produces transport candidates for independent ChatGPT verification and publication; no Library mutation. |

### Run receipts (2)

| File | Responsibility / navigation subject | Primary relationships or review route |
|---|---|---|
| [Documentation/Run Receipts/Population Review v2 Evidence.xz.b64](../../Archive/Reasoning%20Run%20Receipts/Population%20Review%20v2%20Evidence.xz.b64) | Encoded population review evidence | Provenance; not an executable dependency. |
| [Documentation/Run Receipts/Population Review v2 Integration.md](../../Archive/Reasoning%20Run%20Receipts/Population%20Review%20v2%20Integration.md) | Population review integration receipt | Provenance; see evidence alongside it. |

## 5. Explicit local source relationships

Read every arrow as **consumer → referenced module**. Function-local or conditional imports may not be needed for every operation. These are possible dependency channels, not proof of execution, authority, semantic reliance or causality.

The prior v1.54 scan remains historical. The verified v1.64 runtime pinned to 7eff8482c6d7ded8d44ee8fe34453287a0a86c0e was scanned with Python AST for absolute local import-name matches across 37 Core/Tools/ICC production modules. The resulting table records 27 distinct observed local source-to-target pairs. This is a static scan, not an exhaustive dynamic call graph.

| Consumer | Referenced local modules |
|---|---|
| [Core/collaboration.py](../Core/collaboration.py) | [Core/performance.py](../Core/performance.py) |
| [Core/finding_review.py](../Core/finding_review.py) | [Core/semantic.py](../Core/semantic.py) |
| [Core/goal_host.py](../Core/goal_host.py) | [Tools/goal.py](../Tools/goal.py) |
| [Core/research_discovery.py](../Core/research_discovery.py) | [ICC/icc.py](../ICC/icc.py), [Tools/architect.py](../Tools/architect.py), [Tools/multiobject.py](../Tools/multiobject.py), [Tools/pedagogy.py](../Tools/pedagogy.py), [Tools/raise_the_ceiling.py](../Tools/raise_the_ceiling.py), [Tools/show_me_the_math.py](../Tools/show_me_the_math.py) |
| [Core/strategies.py](../Core/strategies.py) | [Core/collaboration.py](../Core/collaboration.py) |
| [ICC/icc.py](../ICC/icc.py) | [Core/finding_review.py](../Core/finding_review.py), [Core/research_discovery.py](../Core/research_discovery.py), [Core/semantic.py](../Core/semantic.py) |
| [Tools/architect.py](../Tools/architect.py) | [Core/core.py](../Core/core.py) |
| [Tools/goal.py](../Tools/goal.py) | [Core/core.py](../Core/core.py), [Core/semantic.py](../Core/semantic.py), [Tools/multiobject.py](../Tools/multiobject.py), [Tools/pd.py](../Tools/pd.py), [Tools/question.py](../Tools/question.py), [Tools/show_me_the_math.py](../Tools/show_me_the_math.py) |
| [Tools/multiobject.py](../Tools/multiobject.py) | [Tools/architect.py](../Tools/architect.py) |
| [Tools/pedagogy.py](../Tools/pedagogy.py) | [Tools/show_me_the_math.py](../Tools/show_me_the_math.py), [Tools/prose.py](../Tools/prose.py), [Tools/name.py](../Tools/name.py) |
| [Tools/plan.py](../Tools/plan.py) | [Core/core.py](../Core/core.py), [Core/semantic.py](../Core/semantic.py) |
| [Tools/verify.py](../Tools/verify.py) | [Core/semantic.py](../Core/semantic.py) |

A production module not listed as a consumer had no explicit local import-name match in the bounded snapshot scan. Standard-library imports, host bindings, dynamic imports, and dependencies outside the selected production scope are not claimed complete. PDAudit's call to PD within the same module is not an extra file edge. The cyclic component is a static relationship finding, not evidence of an initialization failure.

## 6. Change-impact guide

| Change begins in | Re-examine |
|---|---|
| Repository goal or documentation standard | Governing specifications and their affected implementations, tests and navigation. |
| Tool contract | Its implementation, tests, and actual affected semantic or runtime consumers. |
| A module | Its governing specification, focused tests, reverse incoming edges in §5 and any dynamic or host consumers. |
| A shared Core operation | Actual consumers of the changed interface, not every specialist automatically. |
| Path, import or cross-file contract | Affected links, this registry, documentation index and any applicable distribution manifest. |
| Host configuration or execution route | The relevant host owner, authorization, workflow and actual execution evidence. |
| Test or verification evidence | Claims supported by that evidence, not unrelated code. |

**Example:** If Architect's cycle helper changes, inspect Architect's specification and tests and the Multi-Object consumer that imports it. The reverse dependency is a candidate impact, not automatic authorization to modify Multi-Object. A change in the Core cycle engine can also affect Architect.

## 7. Mathematical closure and maintenance

Let (T) be the exact normalized tracked-file path set and (R) the exact normalized registry path set. The registry is closed on a pinned tree exactly when both set differences are empty and every registry identity appears once:

```text
Missing = T − R
Stale   = R − T
Closed  ⇔ Missing = ∅ and Stale = ∅ and number of rows = |R|
Coverage = |T ∩ R| / |T|, when |T| > 0
```

| Historical inventory measure (pinned snapshot, not current `main`) | Before | Recorded revision |
|---|---:|---:|
| Tracked paths on inspected tree | 200 | 200 |
| Registry paths | 195 | 200 |
| Missing paths | 5 | 0 |
| Stale paths | 0 | 0 |
| Duplicate identities | 0 | 0 |
| Exact-path coverage | 97.50% | 100% |

The recorded correction added five batch paths and removed no existing path in its pinned-tree snapshot. Those counts document that historical verification only; no current-tree equality or live runtime readiness is implied. Re-run the tracked-path comparison before claiming current inventory closure. Inventory closure is distinct from semantic completeness, current runtime readiness and relationship verification.

Maintenance protocol:

1. Keep this stable file path and one registry identity per tracked file.
2. Pin the current tree, normalize paths and compare both set differences and duplicates.
3. Check affected links and inspect changed source relationships; distinguish observed, declared, historical and unverified evidence.
4. Link to governing specifications, actual tests and receipts rather than copying their contents into this map.
5. Keep unresolved dynamic and semantic relationships OPEN. Update status only when the relevant evidence changes.

## 8. Governing relationships and provenance

- [Goal](Tool%20Specifications/Goal%20Specification.md) owns goal recovery; [Architect](Tool%20Specifications/Architect%20Specification.md) owns structural assessment; [Plan](Tool%20Specifications/Plan%20Specification.md) owns planning; [Verify](Tool%20Specifications/Verify%20Specification.md) owns claim-relative verification; [ICC](../ICC/ICC%20Specification.md) is optional coordination.
- [Knowledge Web Explorer](Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md) owns its bounded navigation operations; [Repair](Tool%20Specifications/Repair%20Specification.md) owns defect correction. Neither substitutes for file ownership.
- [Pedagogy](Tool%20Specifications/Pedagogy%20Specification.md) owns instructional communication review; [Show Me the Math](Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md) owns bounded mathematical analysis. Consult the actual specification for limitations.
- [Local AI](Tool%20Specifications/Local%20AI%20Specification.md) owns optional proposal transport, not host authorization. The [Capability Knowledge Base](Capability%20Knowledge%20Base.md) records cross-host route evidence.
- The [prior web revision](https://github.com/thytabakman-jpg/Personal-Tools/blob/890502181835dab9dd8ec8af550ff7a7381af0a7/Documentation/Knowledge%20Web.md) retains the full historical candidate dispositions, prior release counts, receipts and continuity crosswalk. They remain recoverable but are no longer mixed into current navigation.

Evidence boundary: file inventory reconciled against complete main tree `39f9681a58cd55f9eedd755d3c9b826446481522` before this documentation-only edit; the file set is unchanged by the edit. Static import evidence is scoped as in §5. Earlier native review remains historical. No empirical learner outcome, comprehensive semantic review, runtime code change or runner dispatch is claimed.

## Strategic competence

- [Plan: state-relative route selection](Tool%20Specifications/Plan%20Specification.md#strategic-competence-state-relative-route-selection) owns the comparison contract; implementation `Tools/plan.py:select_strategy` uses the existing exact frontier and `StrategySlate` finite-map equality to bind review to current candidates. A nonblank sentence does not close the review.
- [Collaboration strategies](Tool%20Collaboration%20Strategies%20v1.md#strategic-competence-in-specialist-collaboration) owns the optional comparative support binding in `Core/strategies.py`. Existing ICC primary comparison, read-only gates, explicit full profiles and owner verification remain distinct.
- Verification: `Tests/test_plan.py` and `Tests/test_tool_strategies.py`.

## NCE SVG handoff

The 1,100-question source and mappings already exist in [private book.json](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/purple-book/data/book.json). Do not recreate them. The public [Feedback directory](../../docs/Feedback/) contains 491 pre-existing authored SVGs and 3,920 corrected blank cards, indexed separately by [Feedback Catalogue](../../docs/Feedback%20Catalogue%20v1.js) and [Blank Feedback Catalogue](../../docs/Blank%20Feedback%20Catalogue%20v1.js). Blank cards preserve the original Feedback frame and divider without added boxes.

The six All Answers SVGs are standalone. [Q4 Kinds of Information](../../docs/Drawings/all-answers-q4-kinds-of-information.svg) tests composing unchanged card shapes; [Q5 Parenting Styles](../../docs/Drawings/all-answers-q5-parenting-styles.svg) illustrates a Theory & Concepts source instead of four Feedback cards. An existing Claude-created **linked SVG demo** with text **“Change SVG 1”** was reported by the owner; its exact link has not been located in accessible GitHub trees or prior files. Recover it before creating another prototype, and do not invent its path.

Design contracts: [Pedagogy](Tool%20Specifications/Pedagogy%20Specification.md), [private pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/pedagogy-profile.md), [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md), and [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Knowledge%20Web.md). GitHub maintenance owns template repair and documentation; Claude owns the subsequent composition work. Do not redo completed question indexing.


## Current JavaScript and scene intake status (2027-01-02)

Native Architect now consumes bounded lexical JavaScript references from Core/source_intake.py. Native Pedagogy review_task accepts kind rendered_scene with externally supplied frame metrics, evaluated through Show Me The Math assess_render_trace. Neither capability captures a browser scene or certifies instructional quality. Multi-Object provider auto-selection and JavaScript mathematical extraction remain pending. See [integration details](Integration/Source%20Intake%20and%20Render%20Evidence.md).

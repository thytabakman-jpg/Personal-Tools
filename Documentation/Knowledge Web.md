# Personal Tools Knowledge Web

Version: 1.9 | Status: repository relationship map. Initial source inventory: main tree `52d3c609c010930cf51d281582ed309c9b5e9307`.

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
    REP -->|specifies future realization| REPP
```

The diagram is a grouped overview. Section 4 resolves every individual file, including the thirteen test modules and the repository configuration.

## 4. Complete file registry and primary connections

| File | Responsibility | Primary relationships |
|---|---|---|
| [README.md](../README.md) | Repository goal, structure, development and status | Governs all components; navigates to Core, Documentation, Tools, Tests and the documentation standard. |
| [.gitignore](../.gitignore) | Excludes Python caches, compiled files and virtual environments from tracking | Repository-wide Git configuration; no runtime dependency. |
| [Documentation/README.md](README.md) | Documentation index and migration status | Links the standard, Core, eleven tool specifications and this web. |
| [Documentation/Tool Documentation Standard.md](Tool%20Documentation%20Standard.md) | Aligned thirteen-section tool/Core outlines, ten executable responsibilities, ownership and stable-path rules | Governs Core and every tool specification, implementation and test family; governs maintenance of this web. |
| [Documentation/Knowledge Web.md](Knowledge%20Web.md) | Cross-file architecture, dependency and change-impact index | Navigates to all maintained files; derives relationships from actual source and specifications; owns no tool semantics. |
| [Documentation/Core.md](Core.md) | Admission rules and contract for genuinely shared operations | Specifies Core/core.py; references test_core.py and the documentation standard. |
| [Core/core.py](../Core/core.py) | Profile identities and recurrence-engine selection | Implements Core.md; supplies FULL_INVOCATION_PROFILE to goal.py; imported by test_core.py. Does not implement recurrence itself. |
| [Tests/test_core.py](../Tests/test_core.py) | Recurrence identity selection check | Imports recurrence_engine_for from core.py; witnesses part of Core.md. |
| [Documentation/Tool Specifications/Goal Specification.md](Tool%20Specifications/Goal%20Specification.md) | Goal recovery, protected behaviour, mathematical contract and host boundary | Specifies goal.py; references core.py and test_goal.py; describes conceptual pairing with Architect. |
| [Tools/goal.py](../Tools/goal.py) | Candidate admission and governing-goal recovery, configured receipt gate | Implements candidate GOAL behaviour; imports FULL_INVOCATION_PROFILE from core.py; imported by test_goal.py. |
| [Tests/test_goal.py](../Tests/test_goal.py) | No-evidence and missing-MT OPEN checks | Imports recover_goal and recover_goal_configured from goal.py; partial evidence for Goal specification. |
| [Documentation/Tool Specifications/Architect Specification.md](Tool%20Specifications/Architect%20Specification.md) | Contract-relative architecture analysis and improvement | Specifies architect.py; references test_architect.py; conceptually consumes a recovered GOAL contract when applicable. |
| [Tools/architect.py](../Tools/architect.py) | Architecture analysis core, declared graph paths, cycles and static relationships | Implements candidate Architect behaviour; supplies cyclic_components to multiobject.py; imported by test_architect.py. |
| [Tests/test_architect.py](../Tests/test_architect.py) | Acyclic/cyclic graph checks | Imports cyclic_components from architect.py; partial evidence for Architect specification. |
| [Documentation/Tool Specifications/Multi-Object Specification.md](Tool%20Specifications/Multi-Object%20Specification.md) | Independent joint and pair routes, residuals and reconciliation | Specifies multiobject.py; references test_multiobject.py; documents Architect cycle-helper reuse and PD conceptual mathematics. |
| [Tools/multiobject.py](../Tools/multiobject.py) | Multi-object orchestration and declared-reference provider | Implements candidate MultiObject behaviour; provider methods conditionally import cyclic_components from architect.py; imported by test_multiobject.py. |
| [Tests/test_multiobject.py](../Tests/test_multiobject.py) | Entrypoint callable smoke check | Imports run_multiobject from multiobject.py; does not establish orchestration or provider correctness. |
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
| [Tests/test_root_cause.py](../Tests/test_root_cause.py) | Focused positive and negative contract cases | Tests root_cause.py; execution not yet recorded. |
| [Documentation/Tool Specifications/Integrity Specification.md](Tool%20Specifications/Integrity%20Specification.md) | Directional support certificates and dependent reachability contract | Specifies integrity.py; references test_integrity.py. |
| [Tools/integrity.py](../Tools/integrity.py) | Directional support certificates and dependent reachability bounded candidate | Standard library only; imported by test_integrity.py. |
| [Tests/test_integrity.py](../Tests/test_integrity.py) | Focused positive and negative contract cases | Tests integrity.py; execution not yet recorded. |
| [Consolidate Specification.md](Tool%20Specifications/Consolidate%20Specification.md) | Redundancy removal, synthesis and preservation accounting | Specifies bounded consolidate.py; conceptual collaboration with Repair, Architect and Goal. |
| [Tools/consolidate.py](../Tools/consolidate.py) | Bounded exact grouping and preservation mapping | Standard library only; tested by test_consolidate.py. |
| [Tests/test_consolidate.py](../Tests/test_consolidate.py) | Bounded consolidation contract tests | Three tests passed in ordinary Python; broader semantic qualification OPEN. |
| [Repair Specification.md](Tool%20Specifications/Repair%20Specification.md) | Defect correction and independent verification | Specifies bounded repair.py; conceptual collaboration with Consolidate and other analysis tools. |
| [Tools/repair.py](../Tools/repair.py) | Bounded predicate-based repair evaluation | Standard library only; tested by test_repair.py. |
| [Tests/test_repair.py](../Tests/test_repair.py) | Bounded repair contract tests | Four tests passed in ordinary Python; broader semantic qualification OPEN. |

| [Name Specification.md](Tool%20Specifications/Name%20Specification.md) | Evidence-relative identity-first naming contract | Specifies name.py; optional semantic providers, external mutation separate. |
| [Tools/name.py](../Tools/name.py) | Bounded name selection | Standard library only; tested by test_name.py. |
| [Tests/test_name.py](../Tests/test_name.py) | Focused naming contract tests | Ten passed in ordinary Python; full semantic qualification OPEN. |
| [Tests/test_integration.py](../Tests/test_integration.py) | Bounded cross-tool verification on actual source inventory | Executes nine in-scope families and existing Core dependency; two tests passed. No runtime consumer or central controller. |

| [ICC/ICC Specification.md](../ICC/ICC%20Specification.md) | Optional controller contract, selection, continuation and completion | Specifies ICC/icc.py; governs the separate host interface and qualification. |
| [ICC/icc.py](../ICC/icc.py) | Bounded repertoire-independent controller | Standard library only; no fixed tool imports; invokes trusted host-supplied callable bindings. |
| [Tests/test_icc.py](../Tests/test_icc.py) | Controller verification | Imports ICC.icc, Name and Architect for native composed cases; six tests passed. |

Inventory: 45 tracked files including this web (42 prior files plus ICC specification, implementation and test). Directories are organizational groupings, not additional file nodes. External source citations remain in the relevant specifications rather than being duplicated here.



## 5. Actual runtime dependency graph

Arrow direction: importing or calling module → required module.

```mermaid
flowchart LR
    G["goal.py"] -->|FULL_INVOCATION_PROFILE| C["core.py"]
    M["multiobject.py"] -->|cyclic_components: conditional| A["architect.py"]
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

These are the two cross-file production Python import edges observed in the initial source inventory. Core, Architect, PD, SMTM, Raise the Ceiling, Root Cause, Integrity, Consolidate, Repair and Name have no imports from other repository modules. MultiObject's edge occurs in DeclaredReferenceProvider.joint and DeclaredReferenceProvider.challenge_reducibility; it is not an unconditional import during module initialization. PDAudit → PD is an internal call, not an extra file dependency. Thirteen focused test modules import their respective implementation modules; the existing integration module imports the nine pre-Name in-scope tools. The graph excludes standard-library imports, which are not repository file nodes.

For ordinary execution, load the selected module and its applicable transitive local dependencies. GOAL needs Core; MultiObject's declared-reference cycle analysis needs Architect. Preserve the Core/ and Tools/ import paths for these modules. No runtime import of a Markdown file or external research repository was observed. This describes source-level dependencies, not successful installation or execution.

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

| Change begins in | Re-examine |
|---|---|
| Repository goal | Documentation standard, all specifications, implementation boundaries and verification criteria. |
| Documentation standard | All governed documentation, executable responsibility maps, mathematical-to-code correspondence, source ownership, paths, tests where affected, and this web. |
| Any tool specification | Its implementation, its tests, and any affected semantic or runtime consumers in sections 5–6. |
| Core/core.py | Core.md, test_core.py, goal.py and test_goal.py if the imported constant or its meaning changes. |
| Tools/goal.py | Goal specification, test_goal.py and documented GOAL–Architect interface if the contract changes. |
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
| Information | Goal | Recover the intended target and satisfaction contract; preserve ambiguity and evidence. | No method selection or achievement certification. |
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
| Control (separate) | ICC | Coordinate host-admitted capabilities toward verified goal obligations. | Optional; no fixed repertoire, specialized semantic ownership or unauthorized writes. |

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
| Prose / Prose | Assess prose against protected meaning and reader-facing constraints. | Historical tool is an evaluator; rewriting is an unapproved expanded job, not existing functionality. |
| Transfer / TRC and transfer research | Recover candidate transfer obligations, source/destination relations and provenance. | Meaning and ownership of TRC require lineage review; no inferred equivalence to TransferCore or automatic move. |
| File Sorter / Folder Refinery | Organize file locations with preservation, collision and authority safeguards. | External application; compare portable reasoning reuse without mandating external execution. |
| Project Manager | Maintain evidenced project state, frontier and safe handoffs. | Historical native run is observer-only; actual state mutation requires independent authority. |
| MTA, MT, LambdaMath | Recover structural models, transformation/semantic contracts and entry-state candidates respectively. | Compare Architect, Goal and SMTM; preserve distinct historical jobs until equivalence is established. |
| Solution to My Problem | Evaluate candidate solutions against actual problem and protected effects. | Compare Repair and Raise the Ceiling; do not reduce general problem solving to defect correction without evidence. |
| Historical Reconstruction, ProofCore | Compare predecessor behavior and evaluate claim-relative reconstruction obligations. | Historical reconstruction and ProofCore proof obligations may differ from mathematical formalization or regression verification; ProofCore not runtime-promoted. |
| Capability Foundry, ASSERT, Semantic Resolution Pipeline | Generate capability proposals, verify compound results, or compose semantic resolution stages. | Compare specialized tools, workflow and ICC; no self-authorization or compulsory composition. |
| Desired Jane, learning operators, C01–C49 | Recover user requirements, learning and atomic capability contracts. | Individual disposition OPEN; no assumption that every registered capability is an independent tool or already recovered. |

Historical evidence: [Take-5 configured registry](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/tool_run_registry.py), [Take-5 recovery ledger](https://github.com/thytabakman-jpg/Take-5/blob/main/FUNCTIONALITY_RECOVERY_LEDGER.md), [legacy transfer staging](https://github.com/thytabakman-jpg/Reaserch/blob/main/Tool%20Research%20Transfer%20v1.md), [Take-2 search interface](https://github.com/thytabakman-jpg/Take-2/blob/main/SEARCH_INTERFACE.md). Source inventory is a bounded candidate collection, not an exhaustive semantic census. No candidate additions, removals, renames or integrations are authorized by this map.

Refresh this projection only when a material ownership, job, scope, status or boundary changes; use the [change-triggered system refresh](Tool%20Documentation%20Standard.md#change-triggered-system-refresh). Unaffected rows remain untouched. No runtime code reads this map as a prerequisite.

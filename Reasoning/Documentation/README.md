# Tool documentation

**For agents entering through this document:**

**AI navigation:** [Current task routes](#start-here-current-task-routes) · [Tool selection](#tool-selection-and-boundaries) · [Persistent navigation](#persistent-system-navigation) · [Optional controller](#optional-controller) · [Continuity protocol](#tool-continuity-and-terminology). Follow the task owner first; the other sections are reference material.

## Role and Scope


### Purpose and navigation

**Development and recovery:** Preserve independent tool ownership, reconcile recovered specification material with provenance, trace each obligation to implementation or an explicit unresolved disposition, and verify bounded tools before claiming composition success. The [Tool Documentation Standard](Tool%20Documentation%20Standard.md) governs document boundaries; [Operations](Operations.md) governs release synchronization; the [Compile protocol](https://github.com/thytabakman-jpg/Take-5/blob/main/Compile%20Prompt.md) is optional where applicable.

This README is the current navigation index. The task router and current implementation are authoritative for navigation; historical snapshots are not evidence of current runtime status. It is not a second tool specification. The [root README](../../README.md) owns the system goal and execution/distribution procedure; the [Tool Documentation Standard](Tool%20Documentation%20Standard.md) owns cross-tool boundary rules and information architecture; the [Knowledge Web](Knowledge%20Web.md) owns typed relationship and file navigation. Individual specifications own exact semantics, evidence obligations and implementation correspondence.

Host-side operations: [Repository Maintenance](../../Infrastructure/Maintenance/README.md), including the read-only Local YAML Inventory and GitHub Maintenance utilities (separate from the portable reasoning tools).

Cross-system execution knowledge: the [Capability Knowledge Base](Capability%20Knowledge%20Base.md) on main is the canonical source for observed capabilities, route selection, cost, resource constraints and execution evidence. Hosts for Plan, Architect, ICC and Mission Control consult the current source as relevant and pin its revision in decisions; automated retrieval and dispatch remain separately qualified capabilities. The host owns durable job and receipt handoff; ICC remains bounded. Do not treat development-branch snapshots as competing authority.

### Tool selection and boundaries

Select by the judgment or result needed, not by a prescribed sequence. A tool may receive equivalent admissible evidence from any valid provider. The following summaries index the authoritative §§1 and 9 of each linked specification; overlap in domain or method is not authority to replace another tool.

| Tool | Primary job / output | Boundary |
|---|---|---|
| [Goal](Tool%20Specifications/Goal%20Specification.md) | Recover and type governing targets and success contracts; GoalFrame preserves independently governed root questions, goal spines and separate dependency, relationship/alignment evidence | Does not generate authoritative semantic candidates from prose, choose the solution, assess architecture or prove achievement |
| [Architect](Tool%20Specifications/Architect%20Specification.md) | Diagnose organization relative to a frozen job and characterize preserving structural alternatives | Does not redefine the job, establish causal roots or execute repairs; structural gain is its local comparison basis |
| [Raise the Ceiling](Tool%20Specifications/Raise%20the%20Ceiling%20Specification.md) | Evaluate strict improvement and nondominated successors on a declared basis | General improvement judgment, not domain-specific architecture, defect correction or mandatory evaluator of other tools |
| [Root Cause](Tool%20Specifications/Root%20Cause%20Specification.md) | Discriminate generators of failure using causal evidence | Structural localization or unsupported hypotheses do not establish causes; no repair execution |
| [Repair](Tool%20Specifications/Repair%20Specification.md) | Evaluate and correct evidenced defects while protecting required behaviour | Does not own arbitrary optimization, causal inference or semantic consolidation |
| [Consolidate](Tool%20Specifications/Consolidate%20Specification.md) | Remove redundant representations and synthesize unique information with preservation accounting | Not general architecture redesign, truth certification or defect correction unrelated to redundancy |
| [Integrity](Tool%20Specifications/Integrity%20Specification.md) | Evaluate obligation realization and grounding through support certificates | Does not repair, establish causal relations or infer support from a link |
| [Show Me The Math](Tool%20Specifications/Show%20Me%20The%20Math%20Specification.md) | Discover, formalize and verify load-bearing mathematical structure | The target specification owns its domain mathematics; mathematical formalization does not replace its judgment |
| [Multi-Object](Tool%20Specifications/Multi-Object%20Specification.md) | Recover and reconcile relations and higher-order interactions across distinct objects | Not general organizational evaluation or a universal dependency engine |
| [Name](Tool%20Specifications/Name%20Specification.md) | Select evidence-relative, identity-first names within declared retrieval and namespace policies | No goal recovery, external mutation, or independent semantic verification; other tools are optional providers |
| [PD/PDAudit](Tool%20Specifications/PD%20Specification.md) | Recover result equivalence classes and distinguishing supports; audit scoped coverage | Not universal mathematical verification; research-programme versus standalone-tool identity remains open |
| [Question](Tool%20Specifications/Question%20Specification.md) | Evaluate worthwhile questions against evidence-grounded benefits and burden. | No question generation, answer execution or invented ratings; score and evidence supplied by host. Pending is not a rejected question. Float-to-Fraction conversion is exact to the supplied binary value; use rational inputs for intended decimal ties. |
| [Observe](Tool%20Specifications/Observe%20Specification.md) | Capture observations on isolated copies of a frozen target before reconciliation. | No claim of actual causal independence, impartiality, complete coverage, or sandboxing; trusted providers own observation semantics. Reserved reconciliation error label and custom copying behavior require future hardening. |
| [Requirements](Tool%20Specifications/Requirements%20Specification.md) | Recover attributed requirements and preferences on declared coordinates. | No free-text extraction, authority inference, implicit preference inference, goal change or action authorization. Evidence must already be admitted on declared basis. |
| [Currentness](Tool%20Specifications/Currentness%20Specification.md) | Assess whether a built object's identified generation and content remain current on an admitted basis, including explicitly declared dependency maps. | Host supplies admitted identity, latest basis, delta and flags; no live retrieval, automatic patch, authenticity validation or dependency discovery. Contradictory supplied evidence needs independent resolution. |
| [Search](Tool%20Specifications/Search%20Specification.md) | Retrieve relevant evidence from a declared corpus. | Host provides corpus and provenance. No live search, synonym expansion, semantic retrieval, factual validation or completeness beyond the declared IDs. |
| [Solve](Tool%20Specifications/Solve%20Specification.md) | Evaluate problem-solution alternatives against required effects and protections. | Host supplies trusted verification receipts, effect semantics and cost. No solution generation or action execution; authenticity, independent source validation, richer causal evidence and conflicting receipt analysis remain OPEN. |
| [Pedagogy](Tool%20Specifications/Pedagogy%20Specification.md) | Assess instructional communication, representational fitness, and perceptual/aesthetic design relative to learner, knowledge, objective and evidence. | Initial bounded source: 106 dimensions across 13 families, declared coverage, hue geometry, contrast and preserving comparisons. Host supplies semantic evidence; actual learning and render qualification OPEN. Explicit output formats remain controlling; see the [Visual Output Specification](Visual%20Output%20Specification%20v1.0.md). |
| [Prose](Tool%20Specifications/Prose%20Specification.md) | Evaluate reader-facing prose against explicit frozen constraints without silent rewriting. | No rewriting, fact checking, semantic extraction, historic profile parity or reader-load inference; source authentication and retention of evidence in output need further work. Specification v1.6 includes a provisional, genre-specific authorial voice profile v1.1, with explicit exclusions for assistant drafts, peer posts and quoted material, candidate-bound semantic evidence and descriptive diagnostics. Exact coverage, conservative comparison and three opt-in historical rule diagnostics remain available. Full historical recovery and empirical voice/reader validation remain OPEN; included in verified v1.21. |
| [Plan](Tool%20Specifications/Plan%20Specification.md) | Evaluate admitted strategies, capability fit, missing information, candidate frontiers, synthesis, actionable plan structure and dependency-ready phases. | Recovered original standard-library implementation and 50 tests; host supplies semantic generation, current evidence, retrieval and persistence. No external mutation or autonomous semantic qualification. |
| [Project Manager](Tool%20Specifications/Project%20Manager%20Specification.md) | Identify the observer-only executable work frontier of a declared project. | No task execution, scheduling, authentication of evidence/authority, cycle diagnosis or dependency audit of already-completed work; host owns project identity, authority, complete inventory and valid completion. |
| [Reconcile](Tool%20Specifications/Reconcile%20Specification.md) | Produce a coherent attributed state candidate from admitted prior and incoming assertions. | No semantic synonym matching, revision authority, automatic supersession, cross-coordinate inference or external commit. This is bounded equality reconciliation, not the full historical resolver. |
| [Verify](Tool%20Specifications/Verify%20Specification.md) | Assess claim-relative witness conjunction and declared hierarchical global closure. | Host supplies gates, lineage, constraints, fixed-point and independent witnesses; no autonomous evidence truth, completeness or historical equivalence. |
| [Knowledge Web Explorer](Tool%20Specifications/Knowledge%20Web%20Explorer%20Specification.md) | Audit frozen-corpus arbitrary-entry navigation, target-blind lexical discoverability trials, reference closure and explicitly mapped candidate link repairs. | No live retrieval, semantic recognition guarantee, external mutation, semantic dependency inference or complete renderer qualification. |
| [Transfer](Tool%20Specifications/Transfer%20Specification.md) | Evaluate a proposed knowledge transfer for target-relative applicability, license, effect and preservation. | Host must supply and independently validate every gate; no target discovery, material integration, source retirement or execution. Already-covered disposition does not license deletion; legacy TransferCore identity and broader lifecycle remain OPEN. |
| [Local AI](Tool%20Specifications/Local%20AI%20Specification.md) | Request an attributed proposal or explicit OPEN from an admitted local model. | No model installation, remote fallback, execution authority, independent verification or demonstrated live inference. |
| [Core](Core.md) | Own admitted common operations and contracts | Not an independent reasoning tool, router or default dependency |

For proposed tool identities and unresolved overlaps, consult the [source relationship map](Knowledge%20Web.md#5-explicit-local-source-relationships). Maintain it using the [change-triggered system refresh](Tool%20Documentation%20Standard.md#change-triggered-system-refresh); source relationships do not change the current tool inventory.

## Ownership and Authority


### Resource-monitoring and host-execution ownership

The [resource-monitor evaluation and safety boundaries](Resource%20Monitor%20Evaluation%20v1.md) govern the Windows telemetry experiments. Their current implementations are in [Tools](../Tools/): [read-only PowerShell evaluation](../Tools/Resource%20Monitor%20Evaluation%20v1.ps1), [native Win32 sampler](../Tools/Resource%20Monitor%20Native%20Core%20v1.py), [pure admission policy](../Tools/Resource%20Monitor%20Policy%20v1.py), [cross-tool review](../Tools/Resource%20Monitor%20Review%20v1.py) and [quiet-window qualification](../Tools/Quiet%20Window%20Qualification%20v1.ps1). The quiet-window script uses [local AI](../Tools/local_ai.py) by a fixed relative path. The review and portable export also reference current Tools paths. These are evaluation and bounded policy components, not an installed persistent scheduler.

[Maintenance](../../Infrastructure/Maintenance/README.md) owns separate host-side operational utilities, not an alternative copy of these experimental Tools modules. [Root batch entrypoints](../../Infrastructure/Execution/README.md) retain their distinct active paths. Before relocating any of these files, reconcile actual consumers, portable-export inclusion and Windows invocation paths; do not infer ownership from PowerShell/Python file types alone.

## Navigation


### Section locator

Use [current task routes](#start-here-current-task-routes) for action ownership. The following headings are reference locations, not additional required steps.

- [Resource-monitoring and host-execution ownership](#resource-monitoring-and-host-execution-ownership)
- [Educational representation and journey review](#educational-representation-and-journey-review)
- [Research-derived capabilities](#research-derived-capabilities)
- [AI research discovery](#ai-research-discovery)
- [PD and PDAudit restoration](#pd-and-pdaudit-restoration)
- [Root Cause application extension](#root-cause-application-extension)
- [Goal application extension](#goal-application-extension)
- [Goal semantic evaluation](#goal-semantic-evaluation)
- [Individualized collaboration strategies](#individualized-collaboration-strategies)
- [Current full collaboration policy](#current-full-collaboration-policy)
- [Explicit visual output and SVG rendering](#explicit-visual-output-and-svg-rendering)
- [Purpose and navigation](#purpose-and-navigation)
- [Tool selection and boundaries](#tool-selection-and-boundaries)
- [Persistent system navigation](#persistent-system-navigation)
- [Optional controller](#optional-controller)
- [Recovery and migration constraints](#recovery-and-migration-constraints)
- [Tool continuity and terminology](#tool-continuity-and-terminology)

### Start here: current task routes

This document routes current tool guidance and implementation references. **For an action, use the current task routes immediately below.** Treat research adaptations, old run counts and historical status snapshots as evidence only; they do not override a linked current specification, implementation or release contract. Use the linked current owner for a task; later case studies are evidence, not instructions to repeat a migration.

| Task | Current authority | Evidence or execution |
| --- | --- | --- |
| Choose a tool or locate its governing semantics | [Tool specifications](Tool%20Specifications/) and [Knowledge Web](Knowledge%20Web.md#2-find-what-you-need) | [Tests](../Tests/) and relevant specification |
| Find executable Python implementation | [Core](../Core/), [Tools](../Tools/) | [Tool selection and boundaries](#tool-selection-and-boundaries) |
| Find host-side maintenance | [Maintenance README](../../Infrastructure/Maintenance/README.md) | [Execution README](../../Infrastructure/Execution/README.md) |
| Change public 3D Triangles | [Triangles source guide](../../Applications/Triangles/README.md) | [Native projection and Canvas painter](../../Applications/Triangles/src/components/runtime/geometry.js), [terminal artwork dispatch](../../Applications/Triangles/src/components/runtime/object-definitions.js), [relationship silhouettes](../../Applications/Triangles/src/components/model/visual-definitions.js), [relationship animation](../../Applications/Triangles/src/components/runtime/animation.js) and [semantic dive navigation](../../Applications/Triangles/src/components/runtime/navigation.js) |
| Change educational SVGs | [Drawing Library task router](../../docs/README.md) | [Library Knowledge Web](../../docs/Drawing%20Library%20Knowledge%20Web%20v1.md) |
| Investigate past work | [Repository Knowledge Web](Knowledge%20Web.md) | Verify against current code and tests before applying historical claims |


**Current runtime discovery:** use the stable Library root `/`, the manifest and the [live synchronization procedure](Operations.md#4-publish-once-and-verify-persistent-retrieval). Versioned release receipts are historical evidence, not active navigation or currentness claims. Reconcile actual source equivalence at use time.


### Persistent system navigation

The [root execution boundary](Operations.md#persistent-execution-boundary) and [Capability Knowledge Base](Capability%20Knowledge%20Base.md#persistent-engine-and-semantic-supervision) distinguish ChatGPT's bounded semantic supervision from a separately qualified persistent execution engine. [Project Manager](Tool%20Specifications/Project%20Manager%20Specification.md) supplies a declared frontier; [ICC](../ICC/ICC%20Specification.md) coordinates bounded calls; neither owns the continuous external queue. [Plan](Tool%20Specifications/Plan%20Specification.md) has a recovered bounded native implementation for strategy assessment; host semantic and operational qualification remain OPEN. This index does not certify an integrated persistent host.

### Optional controller

[ICC](../ICC/ICC%20Specification.md) coordinates available tools through admitted host callbacks and actual receipts, without mandatory named tools or altering their governing jobs. It is not an additional tool family. See [implementation](../ICC/icc.py) and [controller tests](../Tests/test_icc.py). Historical version and test receipts remain in Git history; current qualification requires fresh evidence.

## Operating Instructions


### Educational representation and journey review

[Learning journeys and visual distinctions](Tool%20Specifications/Pedagogy%20Specification.md#learning-journeys-and-visual-distinctions-v110) introduces two optional native audits and scoped cross-tool guidance for instructional transitions, symbol families, narrative discovery and representation ownership. Synthetic tests do not establish learner performance.

### Research-derived capabilities

Current implementations and boundaries are defined by the [Question specification](Tool%20Specifications/Question%20Specification.md), [Verify specification](Tool%20Specifications/Verify%20Specification.md), [ICC specification](../ICC/ICC%20Specification.md), [Root Cause specification](Tool%20Specifications/Root%20Cause%20Specification.md) and [Prose specification](Tool%20Specifications/Prose%20Specification.md). Decision-footprint comparison, selection-trial review and source-grounded semantic audits are optional capabilities, not mandatory preflight steps. Historical research and test receipts are available from Git history and source-specific evidence.

### AI research discovery

[AI Research Discovery v1](AI%20Research%20Discovery%20v1.md) describes the optional scoped composition of Pedagogy, Show Me The Math, Multi-Object, Architect, Raise the Ceiling and ICC.

### PD and PDAudit restoration

[PD Portable Restoration v1](PD%20Portable%20Restoration%20v1.md) documents the authorized native reference scope, terminology audit routing and remaining qualification boundaries. The current release manifest governs package identity; older exclusion records below are historical.

### Root Cause application extension

[Root Cause Applications v1](Root%20Cause%20Applications%20v1.md) records twelve native demonstrations, four new operations and finite qualification. Root Cause retains diagnostic ownership, not repair execution or intervention authorization.


### Goal application extension

[Goal Applications v1](Goal%20Applications%20v1.md) documents twelve investigated Goal uses, four new independent native audits and finite regression evidence. Goal retains its semantic job and the four-assistant full-analysis policy.


### Goal semantic evaluation

[Goal AI Evaluation Protocol v1](Goal%20AI%20Evaluation%20Protocol%20v1.md) defines six frozen semantic scenarios and a paired WITH_GOAL / WITHOUT_GOAL comparison. The evaluator reports exact, equally counted checks and preserves the distinction between native regression evidence and actual model trials. No real AI performance gain is claimed until paired outputs receive independent source-aware review.

### Individualized collaboration strategies

[Tool Collaboration Strategies v1](Tool%20Collaboration%20Strategies%20v1.md) introduces the result-sensitive guidance map and host adapter in `Core/strategies.py`, with finite tests covering all 25 portable specialist families and a ten-primary ICC campaign. Each tool keeps its original semantic job.


### Current full collaboration policy

Current collaboration and optimization behaviour is governed by the [v2 collaboration contract](Tool%20Collaboration%20and%20Optimization%20v2.md) and applicable tool specifications. [Version 1](Tool%20Collaboration%20and%20Optimization%20v1.md) is historical provenance, not operating guidance.

[Version 2 collaboration contract](Tool%20Collaboration%20and%20Optimization%20v2.md) supersedes earlier 4/4 and 4/10 profiles. Full specialist analyses require four distinct admitted other-family assistants; normal ICC requires ten full primaries. Scoped operations remain independent.


### Explicit visual output and SVG rendering

[Visual Output Specification v1.0](Visual%20Output%20Specification%20v1.0.md) governs explicit presentation-format requests, including actual inline SVG rendering. Pedagogy evaluates instructional and representational fitness; it does not override a user's selected medium. The specification distinguishes requested SVG from optional graphics, image generation, source-code blocks and downloadable HTML artifacts.

## Exceptions and Boundaries


### Recovery and migration constraints

Do not infer retirement of unverified material from historical recovery counts. Active legacy tool registries, PD runtime manifests, mathematical atlas adapters and CTIR/hash-pinned evidence impose preservation constraints. Verify redirection and dependencies before source retirement; retain source-specific configured execution evidence, unrelated projects, ICC and private material in their proper homes. Do not publish private material without explicit authorization. PD's research-programme/tool distinction remains a separate identity gate. Complete content screening of predecessor repositories remains OPEN. See [the full pinned recovery record](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#phase-1--information-recovery-and-transfer).

### Tool continuity and terminology

[Startup and terminology protocol](Tool%20Continuity.md). Consult verified current release evidence rather than treating historical release receipts as current.


## JavaScript source intake (bounded)

The shared `Core/source_intake.py` module classifies source paths and extracts
explicit relative JavaScript/TypeScript module references. Native Architect
`static_source_relationships` consumes this evidence for selected sources.
This is lexical evidence, not parser-complete module resolution or runtime
verification. See [Source Intake and Render Evidence]( Integration/Source%20Intake%20and%20Render%20Evidence.md). Interactive 3D capture and cross-tool adapters remain open.

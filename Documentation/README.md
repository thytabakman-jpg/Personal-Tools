# Tool documentation

## Purpose and navigation

This README is the current navigation and status index, not a second tool specification or historical research archive. The [root README](../README.md) owns the system goal and execution/distribution procedure; the [Tool Documentation Standard](Tool%20Documentation%20Standard.md) owns cross-tool boundary rules and information architecture; the [Knowledge Web](Knowledge%20Web.md) owns typed relationship and file navigation. Individual specifications own exact semantics, evidence obligations and implementation correspondence.

## Tool selection and boundaries

Select by the judgment or result needed, not by a prescribed sequence. A tool may receive equivalent admissible evidence from any valid provider. The following summaries index the authoritative §§1 and 9 of each linked specification; overlap in domain or method is not authority to replace another tool.

| Tool | Primary job / output | Boundary |
|---|---|---|
| [Goal](Tool%20Specifications/Goal%20Specification.md) | Recover and type the governing target and success contract | Does not choose the solution, assess architecture or prove achievement |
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
| [Currentness](Tool%20Specifications/Currentness%20Specification.md) | Assess whether a built object's identified generation and content remain current on an admitted basis. | Host supplies admitted identity, latest basis, delta and flags; no live retrieval, automatic patch, authenticity validation or dependency discovery. Contradictory supplied evidence needs independent resolution. |
| [Core](Core.md) | Own admitted common operations and contracts | Not an independent reasoning tool, router or default dependency |

For proposed tool identities and unresolved overlaps, consult the [responsibility map](Knowledge%20Web.md#9-tool-responsibility-map-and-candidate-dispositions). Maintain it using the [change-triggered system refresh](Tool%20Documentation%20Standard.md#change-triggered-system-refresh); candidate rows do not change the current tool inventory.

## Optional controller

[ICC](../ICC/ICC%20Specification.md) coordinates available tools through admitted host callbacks and actual receipts, without mandatory named tools or altering their governing jobs. It is not an additional tool family. [Implementation](../ICC/icc.py) and [controller tests](../Tests/test_icc.py) are in source. The bounded candidate passed 90 tests in the ordinary Python runtime; full historical and semantic qualification, automatic host integration and independent fresh-chat invocation remain OPEN. Portable v1.7 is verified in persistent Library retrieval.

## Current status

Development batch 1: Question, Observe, Requirements and Currentness, independently tested in ordinary Python. 94 baseline + 17 new tests = 111 passing. Git source is authoritative; the portable release is refreshed separately.

- Fourteen in-scope tools have bounded callable implementations in source (four new tools awaiting portable synchronization). Name is integrated in source and portable v1.5. PD/PDAudit is maintained in source but excluded from the current portable and recursive-development scope.
- Prior recorded release: **Personal Tools v1.4.zip**, source [72400b8](https://github.com/thytabakman-jpg/Personal-Tools/commit/72400b8845069a3daba5e2de2984592dd5b535bd), 21 scoped Python files, 74/74 tests on CPython 3.13.5. SHA-256: `bbd2431e7394a3606f08c91a655a15e4dacd782f14a259fd54c4d74c944cf6fb`. Persistent Library entry `libfile_502daf393fbc8191830e7dc12b100376`; backing file `file_000000009f648212a127d8e4f09f2d76`. Recorded status: RUNTIME_PUBLISHED_FRESH_CHAT_OPEN. No full semantic qualification follows.
- Goal's structured candidate recovery, Architect's supplied semantic analyzer and declared graph/job/ownership audits, SMTM's bounded discovery/checking, Multi-Object's bounded provider reconciliation, RTC's finite frontier, Root Cause's supplied-hypothesis discrimination, Integrity's typed support certificates, Consolidate's exact grouping and Repair's predicate-based evaluation are bounded realizations. See each specification §§10–12 for the governing limitations.
- Modular boundary assessment: [governance revision](https://github.com/thytabakman-jpg/Personal-Tools/commit/401b71d570bb4c052f2fccc8d439c7e47832c09f) and [nine active tool contract revisions](https://github.com/thytabakman-jpg/Personal-Tools/commit/fb0fc33cbe829ff3c46c4083798457ae2636dde5). Native Goal returned CLOSED_RELATIVE on the user-approved declared mandate; Architect's declared unit-job and ownership checks returned RESOLVED_IN_DECLARATIONS for ten tool families. Semantic adequacy remains OPEN. All 21 portable Python blobs matched the revised source; all 74 scoped tests passed again on CPython 3.13.5. The nine individual tool suites passed in isolated directories with only their own module, tests and existing required code dependencies (Goal to Core; Multi-Object to Architect's graph helper). No new runtime dependencies or release were required. PD/PDAudit was included only in the declared boundary assessment, not requalified or changed.
- Core's constants and recurrence selection remain provisional; no new shared primitive is admitted by this index.
- Source recovery, source retirement, reconciliation of competing models, provider adequacy, full mathematical/semantic qualification, representative real-task verification and independent fresh-conversation discovery remain OPEN.

- Name source qualification: 10/10 focused and 84/84 complete scoped tests passed in ordinary Python against verified v1.4 source-equivalent base plus two new modules. Native Architect ownership audit resolved seven declared obligations; authority and inventory completeness remain OPEN. Persistent retrieval verified in v1.5; independent fresh-chat discovery remains OPEN.

- Previous recorded release: **Personal Tools v1.5.zip**, source [df27c87](https://github.com/thytabakman-jpg/Personal-Tools/commit/df27c875a5775d50ff736b706f95b2701f662929), 23 scoped Python files (21 reused, two added, zero changed or removed); 84/84 tests, CPython 3.13.5, zero failures/errors, exit 0. SHA-256: `a29e6ffb6eeb5f405d6b05aecc1fcce3792137d3663d516164b05836c8ca2878`. Persistent path `/Personal Tools v1.5.zip`, Library ID `libfile_f9e523339efc81919fb99b6c1faa1b1c`, backing ID `file_00000000967c8212a36278185bf61000`. Fresh listing and independent retrieval verified exact archive, manifest, all 23 blob identities, and all 84 tests in a clean process; native Name returned `Local File Renamer: Architecture` from grounded candidates. Prior releases retained because independent fresh-chat witness is OPEN. Status: RUNTIME_PUBLISHED_FRESH_CHAT_OPEN. Full semantic qualification OPEN. No retired IDs.

- Previous recorded release: **Personal Tools v1.6.zip**, source [12cc155](https://github.com/thytabakman-jpg/Personal-Tools/commit/12cc1556cf473c1a38f49fbba0943bec8d37a78d), 25 scoped Python files (23 reused, two added, zero changed or removed); 90/90 tests, CPython 3.13.5, zero failures/errors, exit 0. SHA-256: `ee71ffd57a5636fca5b30c1a90fdbd0454563b0f95485adbbdc2e1a84a9c50e3`. Persistent path `/Personal Tools v1.6.zip`, Library ID `libfile_f57c68cd048c8191ab197d8411ea4923`, backing ID `file_00000000cddc81f7bc761ae187e4efb3`. Fresh listing and separately materialized persistent ZIP verified exact SHA-256, all 25 source hashes, 27 unique ZIP members, generated README hash and all 90 tests in a clean process. Native ICC invoked actual Name and Architect cycle check, returned COMPLETE_RELATIVE with grounded label Local File Renamer: Architecture and no cycles. Source inventory derived from verified v1.5 and complete GitHub comparison showing only two added Python paths, both exact Git readbacks; independent full Git tree enumeration unavailable through the current connector. Status: RUNTIME_PUBLISHED_FRESH_CHAT_OPEN. No automatic host activation, global optimization or historical equivalence certified. Prior releases retained; no retired IDs. The earlier v1.5 retrieval witness does not establish independent v1.6 discovery. This receipt alone does not trigger another runtime release.

- Latest recorded release: **Personal Tools v1.7.zip**, source [423e3ff](https://github.com/thytabakman-jpg/Personal-Tools/commit/423e3ffa95afc21d67b1830b95d7f60adf9623dd), 25 scoped Python files (23 reused, two changed, zero added or removed); 94/94 tests on CPython 3.13.5, zero failures/errors. SHA-256: `6bd08a2481de0817b19d0690a0dbe1db440ede7a663b9aee7ecc8a39b10ef304`. Persistent path `/Personal Tools v1.7.zip`, Library ID `libfile_73f29f0331148191baaaed497e674226`, backing ID `file_0000000010c48212a34affc42beec4aa`. Fresh listing and independently materialized persistent ZIP verified exact SHA-256, 27 unique members, generated README hash and all 25 source identities. Native ICC re-ran its own bounded audit from the retrieved ZIP: COMPLETE_RELATIVE, six actual calls and six discharged audit obligations. Goal CLOSED_RELATIVE; Architect eight declared owners resolved, no cycles or specialized imports; all 94 tests passed; Repair verified all three defect corrections; Raise the Ceiling GAIN (0/3 to 3/3 targeted predicates). Further probe observed dictionary iteration order changes during JSON normalization, not a proven violation of the unordered JSON contract; order-sensitive adapters need explicit ordered inputs or separate invocation semantics. Host supplied policy, evidence and closure verification; general semantic autonomy, full historical equivalence and independent v1.7 fresh-chat invocation remain OPEN. Earlier v1.6 fresh-chat discovery and native execution were demonstrated in the self-audit conversation; retain previous distributions pending new v1.7 fresh-chat verification. Source inventory verified from previous manifest plus complete comparison, not independent full-tree enumeration. Status: RUNTIME_PUBLISHED_FRESH_CHAT_OPEN. No retired IDs.

## Development priorities

1. Preserve the system goal, independent tool ownership and optional composition. Resolve material cross-tool semantic collisions before expanding implementation.
2. Maintain the two READMEs as concise current authorities; use commit-pinned evidence for history.
3. Reconcile each specification's recovered material into its numbered sections, distinguishing duplicates, variants, unresolved claims and source-specific research. Preserve provenance and protected behaviour; use the [Compile protocol](https://github.com/thytabakman-jpg/Take-5/blob/main/Compile%20Prompt.md) where applicable, not as a mandatory runtime chain.
4. Trace obligations to local realization, admitted Core, host responsibility or explicit unresolved disposition. Compare independently callable operations with their evidence and tests. Improve bounded operations incrementally; verify individual tools before claiming composition success.
5. Synchronize only when required by the [root release procedure](../README.md#portable-release-synchronization).

## Recovery and migration constraints

Historical recovery counted 272 labelled passages and 57 verified retirements at an earlier checkpoint; a later supplementary recovery added 61 passages. These are historical, non-unique counts, not a current exhaustive inventory. Do not infer retirement of the remaining material. Active legacy tool registries, PD runtime manifests, mathematical atlas adapters and CTIR/hash-pinned evidence impose preservation constraints. Verify redirection and dependencies before source retirement; retain source-specific configured execution evidence, unrelated projects, ICC and private material in their proper homes. Do not publish private material without explicit authorization. PD's research-programme/tool distinction remains a separate identity gate. Complete content screening of predecessor repositories remains OPEN. See [the full pinned recovery record](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#phase-1--information-recovery-and-transfer).

## Historical evidence

Historical receipts and detailed development counts remain available in the exact [pre-reorganization documentation index](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md). The following stable anchors redirect to the original evidence; they are not current status claims.

<a id="phase-1--information-recovery-and-transfer"></a>
- [Phase 1 — information recovery and transfer](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#phase-1--information-recovery-and-transfer)
<a id="verified-recovery-inventory"></a>
- [Verified recovery inventory](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#verified-recovery-inventory)
<a id="verified-source-retirement"></a>
- [Verified source retirement](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#verified-source-retirement)
<a id="remaining-blockers-and-scope"></a>
- [Remaining blockers and scope](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#remaining-blockers-and-scope)
<a id="commit-receipts"></a>
- [Commit receipts](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#commit-receipts)
<a id="targeted-foundations-recovery-before-synthesis"></a>
- [Targeted foundations recovery before synthesis](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#targeted-foundations-recovery-before-synthesis)
<a id="agreed-synthesis-sequence-not-yet-executed"></a>
- [Agreed synthesis sequence (not yet executed)](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#agreed-synthesis-sequence-not-yet-executed)
<a id="foundational-tool-bootstrap-priority"></a>
- [Foundational-tool bootstrap priority](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#foundational-tool-bootstrap-priority)
<a id="first-bounded-recovery-and-synthesis-batch"></a>
- [First bounded recovery and synthesis batch](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#first-bounded-recovery-and-synthesis-batch)
<a id="recursive-executable-bootstrap"></a>
- [Recursive executable bootstrap](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#recursive-executable-bootstrap)
<a id="integrated-bounded-execution-receipt"></a>
- [Integrated bounded execution receipt](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#integrated-bounded-execution-receipt)
<a id="scanner-repair-and-release-ownership-receipt"></a>
- [Scanner repair and release ownership receipt](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#scanner-repair-and-release-ownership-receipt)
<a id="first-portable-release-synchronization-receipt"></a>
- [First portable release synchronization receipt](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#first-portable-release-synchronization-receipt)
<a id="governing-goal-execution-and-portable-release-refinement"></a>
- [Governing-goal execution and portable release refinement](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#governing-goal-execution-and-portable-release-refinement)
<a id="architect-and-raise-the-ceiling-recursive-refinement"></a>
- [Architect and Raise the Ceiling recursive refinement](https://github.com/thytabakman-jpg/Personal-Tools/blob/f6fe4016f84a41085a972b17d20c44de16f954dd/Documentation/README.md#architect-and-raise-the-ceiling-recursive-refinement)

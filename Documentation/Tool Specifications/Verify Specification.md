# Verify Specification

## Practical orientation

**Question:** What is independently witnessed on the current claim basis?

**Example:** A PASS witness for r1 cannot establish a claim about r2 without admitted fresh evidence. Opposing current witnesses remain a conflict.

**Native starting points:** `Tools.verify.verify`, `Tools.verify.verify_completion`, `Tools.verify.verify_population_change`, `Tools.verify.verify_grounded`.

**Inputs:** A claim basis, obligation inventory, attributed witnesses and relevant residual or outcome records.

**Interpretation boundary:** PASS_RELATIVE is scoped evidence aggregation; a boundary or tool return is not successful closure.

**Transfer exercise:** What distinguishes an absent witness from an explicit current FAIL witness?

**Related tools:** Currentness checks identities; ICC coordinates closure; Goal determines the intended outcomes. These are optional routes, not required invocations.


Version: 1.5 | Status: bounded native development including residual completion review; semantic and historical qualification OPEN.

## 1. Identity and intentional architecture
Assess a claim-relative conjunction of independently supplied obligation witnesses, including declared hierarchical global closure and residual completion evidence. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Frozen basis, required IDs and Witness rows with source, basis and PASS/FAIL/OPEN/BLOCKED; per-obligation and aggregate dispositions plus stale witnesses. `verify_hierarchy` additionally accepts parent map, per-node required gate names, protected constraint names, admitted and realized delta identity maps and current-basis witnesses. `verify_completion(basis, expected, residuals, witnesses, goal_satisfied=...)` takes a declared residual inventory (possibly empty), Residual records with ID, disposition, evidence, live candidate actions, boundary class, reopen conditions and dependency footprint, and independent same-basis witnesses for 'inventory' and each 'residual:'+ID. The parent-goal satisfaction input is a host-supplied exact boolean.

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Ignore stale-basis witnesses for current closure. PASS and FAIL conflict; otherwise fail, blocked, open or pass in that precedence. Aggregate passes only if every required obligation passes. Hierarchical closure requires exactly one root, present parents, no cycles, nonempty gates for each node, node-gate/edge/constraint and fixed-point witnesses, and exact agreement of admitted and realized delta identities (no extra deltas). Length-prefixed obligation IDs avoid delimiter collisions. Closure is GLOBAL_CLOSED_RELATIVE only if the structural conditions and all witnesses pass on the same basis. For completion review let R be declared residual IDs, W be same-basis inventory and residual witnesses. A residual is resolved only with a RESOLVED disposition, passing residual witness, evidence, no live candidate actions and no boundary class. An unresolved residual is a certified boundary only with passing witness, evidence, no live actions, an admitted boundary class, nonempty reopen conditions and dependency footprint. Boundary classes are external control, user authority, evidence exhausted, historical evidence exhausted and terminal conflict. Missing records or other cases are live or uncertified. PASS_RELATIVE requires parent-goal satisfaction, all W passing and all R resolved; BOUNDARY_RELATIVE requires all W passing and every residual resolved or certified, with at least one boundary. It explicitly does not establish parent-goal achievement. Conflicting evidence or an uncertified conflict yields CONFLICT; otherwise OPEN.

The base verify operation requires a nonblank string basis and an explicit nonempty collection of unique nonblank string obligation IDs; scalar text and bytes are rejected, consistent with the completion inventory's scalar-input guard.

## 6. Mathematical justification
Finite conjunctive obligation semantics; a local pass cannot certify the full declared frame. Linear grouping plus fixed-size status operations. Memoized parent-chain classification detects disconnected cycles and every node whose parent chain reaches a cycle. Each unclassified path terminates at a root, missing parent, previously classified node, or repeated node. Every path node shares the resulting cycle-reachability classification; induction over completed paths preserves the original per-node traversal result and issue ordering. Each node enters an unclassified path at most once, giving O(n) expected dictionary operations and O(n) auxiliary space for n nodes, excluding string identity costs. The independent Desktop prototype agreed with the original traversal over 16,807 finite parent maps; the production implementation has a separate exhaustive oracle test and remains pending exact-candidate qualification until its receipt is recorded. For residual review, conjunction over the finite inventory and witness ledger prevents omitted residuals, uncovered inventories, uncertified boundaries and remaining actions from establishing completion. This is relative to the host-declared basis; absence of supplied actions alone does not prove no route exists. The residual aggregation takes linear work in the admitted records and witnesses plus validation of their text collections. Host-declared witness truth, completeness and fixed-point sufficiency remain external.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
Does not generate tests or prove witness truth, completeness, actual independence, mathematical validity or historical equivalence. Hierarchy and historical obligations must be supplied explicitly; broader ProofCore and recursive closure research remains OPEN. Optional providers may supply valid inputs; they do not acquire semantic ownership.

### Outcome-specific closure evidence

For material completion claims, supply `expected_outcomes` as a nonempty unique inventory of actual intended outcome IDs to `verify_completion`. In addition to inventory and residual evidence, require same-basis PASS for each `outcome:<id>` witness. A successful intermediate receipt or a true host goal_satisfied flag cannot replace missing outcome evidence. Stale witnesses remain excluded, conflicting witnesses retain conflict, and certified boundaries remain distinct from completion. Omission retains the earlier bounded interface. The host owns the truth, independence and completeness of the inventory and witnesses.

## 10. Implementation correspondence
[Implementation](../../Tools/verify.py) realizes the bounded model via `verify`, `verify_hierarchy` and `verify_completion` with the `Residual` record. It is not a full historical configured tool reconstruction.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Verify/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_stale`, `test_stale_witness` | OPEN — Same-basis evidence is separated from stale evidence; truth and independence of supplied witnesses remain host obligations. |
| Verify/I02 | [§5](#5-mathematical-model) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_conflict`, `test_pass` | OPEN — Claim-relative conjunction and contradiction are tested; substantive entailment of each witness is supplied. |
| Verify/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_stale_and_conflicting_witnesses` | OPEN — Stale and conflicting evidence is distinguished; semantic resolution remains open. |
| Verify/I04 | [§11](#11-verification-and-evidence) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_empty_inventory_requires_witness`, `test_uncertified_or_missing` | OPEN — Empty and missing coverage cannot certify completion; actual inventory completeness remains open. |
| Verify/F01 | [§4](#4-mathematical-foundations) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_invalid_residual`, `test_missing_parent` | OPEN — Bounded typed residual and tree admission checked; general proof semantics require separate qualification. |
| Verify/F02 | [§5](#5-mathematical-model) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_global_hierarchy`, `test_success_requires_goal_and_coverage` | OPEN — Hierarchical closure and completion conjunction tested; independent semantic satisfaction remains open. |
| Verify/F03 | [§6](#6-mathematical-justification) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_cycle_disconnected`, `test_delta_drift`, `test_unadmitted_delta` | OPEN — Negative structural and delta counterexamples checked; reconcile formal proofs of full claim-relative closure. |
| Verify/F04 | [§12](#12-limitations-alternatives-and-open-questions) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_boundary_not_success`, `test_live_route_invalidates_boundary` | OPEN — Typed boundaries and remaining live routes limit closure; historical and arbitrary-claim generalization remain open. |
| Verify/V01 | [§3](#3-inputs-outputs-and-state) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_stale_witness`, `test_stale_and_conflicting_witnesses` | OPEN — Basis filtering and conflict retained; independent provenance and witness truth still require admission. |
| Verify/V02 | [§11](#11-verification-and-evidence) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_cycle_disconnected`, `test_delta_drift`, `test_invalid_residual` | OPEN — Concrete negative witnesses executed; independent domain-specific falsification coverage remains open. |
| Verify/V03 | [§2](#2-success-and-governing-conditions) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_global_hierarchy`, `test_success_requires_goal_and_coverage`, `test_empty_inventory_requires_witness` | OPEN — Finite hierarchy and completion gates tested; actual goal and inventory satisfaction remain open. |
| Verify/V04 | [§5](#5-mathematical-model) | `Tools/verify.py`: `Witness, verify, verify_hierarchy, Residual, verify_completion` | `Tests/test_verify.py`: `test_stale`, `test_conflict`, `test_uncertified_or_missing` | OPEN — Staleness, conflict and missing evidence dispositions checked; actual contradiction resolution remains open. |

## 11. Verification and evidence

Guarded collaboration regression evidence: `Tests/test_integration.py:CollaborationRegressionTests` exercises objective substitution, intermediate-only closure, route dominance and unknown costs, stale outcome evidence, rejected planning actions and independent closure. Full scoped suite: 209/209 passed in ordinary local Python on the candidate derived from the 205-test v1.13 runtime; broader semantic qualification remains OPEN.

[Focused tests](../../Tests/test_verify.py): 4 passed in the 136-test ordinary Python suite. Coverage: stale receipt, conflicting witnesses, missing global obligation, pass. Six further hierarchy tests cover global conjunction, cycles, missing parents, delta drift, unadmitted deltas and stale witnesses. The 156-test full candidate suite passed including actual [ICC navigation composition](../../Tests/test_navigation_integration.py). Full semantic qualification remains OPEN.

Seven new residual verification tests cover parent-goal and inventory requirements, empty inventory, certified boundary distinct from success, live alternatives, incomplete records, stale/conflicting coverage and invalid residual identities. Six new ICC challenge tests include actual Verify composition. Full scoped 187-test suite passed locally (CPython 3.13.5). Verify source blob `3ec15acde206a54135577ed7d39ac32ea3a7805f` and focused test blob `5647da3d92efef3183bc05e54d5a94d65102085c`. The host provides the semantic basis; ICC owns actual continuation and independent closure gating, not Verify.

## 12. Limitations, alternatives and open questions
Does not generate tests or prove witness truth, completeness, actual independence, mathematical validity or historical equivalence. Hierarchy and historical obligations must be supplied explicitly; broader ProofCore and recursive closure research remains OPEN. The original 36-cell observer/focused/observer configured gate, HF2 trace validation, affected-cone operation and independent stale-node/lineage evidence remain OPEN; generic witness conjunction is not a replacement for the configured historical runtime. Additional adversarial input validation and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/recursive_compiler.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

Additional predecessor: [ICC118 successor CTIR, pinned](https://github.com/thytabakman-jpg/Reaserch/blob/c59bd0cffb904a4ec1b40516b2f2a2d0bd2a1301/projects/improvement-core/tool-ecosystem/ICC118_COMPLETION_ENFORCER_CTIR_001_2026-09-27.json) (access required), recovered residual coverage and boundary semantics only. The current implementation does not recreate its historical panel or claim full equivalence.


## Selection-trial evidence and descriptive measures

`Tools.verify.review_selection_trial(basis=..., candidates=..., reference_complete=False)` adapts equations from [historical ICC selection bias research](https://github.com/thytabakman-jpg/Reaserch/blob/a213102d97700ac0e3a28daabe68c029bd2f7c8f/Projects/Tool%20and%20System%20Research/Tool%20Optimization/optimize/ICC_TOOL_USE_BIAS_SELECTION_AND_BENCHMARK_SOURCE_2026_10_13.md). It consumes independently reviewed canonical candidate IDs (one consistent unit: capabilities or packages), surfaced and selected flags, actual execution receipt reference or None, tri-state relevance and contribution, and review evidence. Receipt text is a reference, not authentication.

Let R be the retrospectively reviewed relevant set, S the surfaced set, E the executed set and M the reviewed material contributors in E. Opportunity recall OR = |R intersection S| / |R|; execution precision EP = |M| / |E|. The exact rational value is None when its denominator is empty or required review coverage is incomplete. OR additionally requires a declared complete reference universe. Known missed relevant candidates, unselected candidates and unknown relevance/contribution remain visible separately. A declared no-tool reasoning route can be evaluated as a package; never mix package and individual-tool denominators. Neither ratio establishes causal usefulness or bias.

For a prospective comparison, hold task, evidence and protected outcome basis fixed; perturb irrelevant names or order, compare no-tool and plausible combinations, obtain separate relevance and actual-outcome review, and preserve negative or unknown evidence. Miss cost requires a defensible protected-loss model, so no universal scalar miss cost is computed. [Tests](../../Tests/test_relevance_recovery.py) cover exact fractions, unknown denominators and invalid execution/contribution claims. Actual host behavior and real-task benchmark remain OPEN.

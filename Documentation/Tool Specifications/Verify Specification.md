# Verify Specification

Version: 1.2 | Status: bounded native development including residual completion review; semantic and historical qualification OPEN.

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

## 6. Mathematical justification
Finite conjunctive obligation semantics; a local pass cannot certify the full declared frame. Linear grouping plus fixed-size status operations. Following each parent chain detects disconnected cycles; worst-case quadratic in hierarchy size. For residual review, conjunction over the finite inventory and witness ledger prevents omitted residuals, uncovered inventories, uncertified boundaries and remaining actions from establishing completion. This is relative to the host-declared basis; absence of supplied actions alone does not prove no route exists. The residual aggregation takes linear work in the admitted records and witnesses plus validation of their text collections. Host-declared witness truth, completeness and fixed-point sufficiency remain external.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
Does not generate tests or prove witness truth, completeness, actual independence, mathematical validity or historical equivalence. Hierarchy and historical obligations must be supplied explicitly; broader ProofCore and recursive closure research remains OPEN. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/verify.py) realizes the bounded model via `verify`, `verify_hierarchy` and `verify_completion` with the `Residual` record. It is not a full historical configured tool reconstruction.

## 11. Verification and evidence
[Focused tests](../../Tests/test_verify.py): 4 passed in the 136-test ordinary Python suite. Coverage: stale receipt, conflicting witnesses, missing global obligation, pass. Six further hierarchy tests cover global conjunction, cycles, missing parents, delta drift, unadmitted deltas and stale witnesses. The 156-test full candidate suite passed including actual [ICC navigation composition](../../Tests/test_navigation_integration.py). Full semantic qualification remains OPEN.

Seven new residual verification tests cover parent-goal and inventory requirements, empty inventory, certified boundary distinct from success, live alternatives, incomplete records, stale/conflicting coverage and invalid residual identities. Six new ICC challenge tests include actual Verify composition. Full scoped 187-test suite passed locally (CPython 3.13.5). Verify source blob `3ec15acde206a54135577ed7d39ac32ea3a7805f` and focused test blob `5647da3d92efef3183bc05e54d5a94d65102085c`. The host provides the semantic basis; ICC owns actual continuation and independent closure gating, not Verify.

## 12. Limitations, alternatives and open questions
Does not generate tests or prove witness truth, completeness, actual independence, mathematical validity or historical equivalence. Hierarchy and historical obligations must be supplied explicitly; broader ProofCore and recursive closure research remains OPEN. The original 36-cell observer/focused/observer configured gate, HF2 trace validation, affected-cone operation and independent stale-node/lineage evidence remain OPEN; generic witness conjunction is not a replacement for the configured historical runtime. Additional adversarial input validation and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/recursive_compiler.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

Additional predecessor: [ICC118 successor CTIR, pinned](https://github.com/thytabakman-jpg/Reaserch/blob/c59bd0cffb904a4ec1b40516b2f2a2d0bd2a1301/projects/improvement-core/tool-ecosystem/ICC118_COMPLETION_ENFORCER_CTIR_001_2026-09-27.json) (access required), recovered residual coverage and boundary semantics only. The current implementation does not recreate its historical panel or claim full equivalence.

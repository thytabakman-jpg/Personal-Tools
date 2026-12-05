# Verify Specification

Version: 1.1 | Status: bounded native development; semantic and historical qualification OPEN.

## 1. Identity and intentional architecture
Assess a claim-relative conjunction of independently supplied obligation witnesses, including declared hierarchical global closure. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Frozen basis, required IDs and Witness rows with source, basis and PASS/FAIL/OPEN/BLOCKED; per-obligation and aggregate dispositions plus stale witnesses. `verify_hierarchy` additionally accepts parent map, per-node required gate names, protected constraint names, admitted and realized delta identity maps and current-basis witnesses.

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Ignore stale-basis witnesses for current closure. PASS and FAIL conflict; otherwise fail, blocked, open or pass in that precedence. Aggregate passes only if every required obligation passes. Hierarchical closure requires exactly one root, present parents, no cycles, nonempty gates for each node, node-gate/edge/constraint and fixed-point witnesses, and exact agreement of admitted and realized delta identities (no extra deltas). Length-prefixed obligation IDs avoid delimiter collisions. Closure is GLOBAL_CLOSED_RELATIVE only if the structural conditions and all witnesses pass on the same basis.

## 6. Mathematical justification
Finite conjunctive obligation semantics; a local pass cannot certify the full declared frame. Linear grouping plus fixed-size status operations. Following each parent chain detects disconnected cycles; worst-case quadratic in hierarchy size. Host-declared witness truth, completeness and fixed-point sufficiency remain external.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
Does not generate tests or prove witness truth, completeness, actual independence, mathematical validity or historical equivalence. Hierarchy and historical obligations must be supplied explicitly; broader ProofCore and recursive closure research remains OPEN. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/verify.py) realizes the bounded model via `verify` and `verify_hierarchy`. It is not a full historical configured tool reconstruction.

## 11. Verification and evidence
[Focused tests](../../Tests/test_verify.py): 4 passed in the 136-test ordinary Python suite. Coverage: stale receipt, conflicting witnesses, missing global obligation, pass. Six further hierarchy tests cover global conjunction, cycles, missing parents, delta drift, unadmitted deltas and stale witnesses. The 156-test full candidate suite passed including actual [ICC navigation composition](../../Tests/test_navigation_integration.py). Full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
Does not generate tests or prove witness truth, completeness, actual independence, mathematical validity or historical equivalence. Hierarchy and historical obligations must be supplied explicitly; broader ProofCore and recursive closure research remains OPEN. The original 36-cell observer/focused/observer configured gate, HF2 trace validation, affected-cone operation and independent stale-node/lineage evidence remain OPEN; generic witness conjunction is not a replacement for the configured historical runtime. Additional adversarial input validation and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/recursive_compiler.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

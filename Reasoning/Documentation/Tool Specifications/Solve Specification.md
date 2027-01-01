# Solve Specification

## Practical orientation

**Question:** Which proposed solution has independently evidenced effects and preserves the protected properties?

**Example:** A cheap candidate may promise every required effect but lack a verified receipt. A more expensive candidate with a valid receipt can be selected over that pending proposal.

**Native starting points:** `Tools.solve.solve`.

**Inputs:** Required effects, protections, candidates, costs and attributed independent receipts.

**Interpretation boundary:** VERIFIED_RELATIVE covers the admitted effects and preservation evidence, not all consequences.

**Transfer exercise:** Why does a promising cheap candidate stay pending without a receipt?

**Related tools:** Repair addresses candidate defects; Verify reviews obligation-level evidence. These are optional routes, not required invocations.


Version: 1.1 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Evaluate problem-solution alternatives against required effects and protections. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Required and protected sets, Candidate rows with cost and Receipt rows; selected, verified, pending and rejected IDs.

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Proposal coverage uses subset inclusion. A verified receipt covering both required sets and no admitted verified violation permits relative verification; verified violation rejects. Among verified candidates choose minimum declared nonnegative integer cost, preserving ties.

Required and protected inventories are explicit collections of nonblank string IDs; scalar text and bytes are rejected rather than split into effects or protections.

## 6. Mathematical justification
Finite set inclusion and minimum comparison; no proposal alone can satisfy the receipt gate. Work scales with candidate, receipt and effect-set inventory.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
Host supplies trusted verification receipts, effect semantics and cost. No solution generation or action execution; authenticity, independent source validation, richer causal evidence and conflicting receipt analysis remain OPEN. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/solve.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Solve/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/solve.py`: `Candidate, Receipt, solve` | `Tests/test_solve.py`: `test_proposal_only`, `test_verified` | OPEN — Candidate claims and independently supplied receipts are distinguished; source truth and full receipt admission remain open. |
| Solve/I02 | [§5](#5-mathematical-model) | `Tools/solve.py`: `Candidate, Receipt, solve` | `Tests/test_solve.py`: `test_verified`, `test_violation` | OPEN — Required effects and protected effects gate selection; verified violations reject; causal effect evidence and cost validity remain open. |
| Solve/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/solve.py`: `Candidate, Receipt, solve` | `Tests/test_solve.py`: `test_proposal_only` | OPEN — Proposal-only candidate remains pending; conflicting receipt interpretation and handoff remain open. |
| Solve/I04 | [§11](#11-verification-and-evidence) | `Tools/solve.py`: `Candidate, Receipt, solve` | `Tests/test_solve.py`: `test_violation`, `test_proposal_only` | OPEN — Negative and pending cases tested; comprehensive candidate discovery and independent effect coverage remain open. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_solve.py): 3 passed in the 136-test ordinary Python suite. Coverage: proposal only, receipt-backed choice, violation. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
Host supplies trusted verification receipts, effect semantics and cost. No solution generation or action execution; authenticity, independent source validation, richer causal evidence and conflicting receipt analysis remain OPEN. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/solution_to_my_problem.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

# Reconcile Specification

## Practical orientation

**Question:** How can multiple attributed assertions be brought together without hiding disagreement?

**Example:** If one source reports x and another reports y for the same coordinate, retain the conflict instead of silently choosing the newer claim. An omitted field is not an explicit deletion.

**Native starting points:** `Tools.reconcile.reconcile`, `Tools.reconcile.reconcile_revisions`.

**Inputs:** Expected coordinates and attributed assertions, or a base and revision set.

**Interpretation boundary:** RECONCILED_RELATIVE is agreement within admitted evidence, not external truth.

**Transfer exercise:** What distinction matters when one revision omits a field and another explicitly removes it?

**Related tools:** Observe records claims; Currentness compares bases; Verify checks evidence. These are optional routes, not required invocations.


Version: 1.2 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Produce a coherent attributed state candidate from admitted prior and incoming assertions. Classification: Transformation candidate. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Expected coordinates, prior and incoming Assertion rows; resolved state, conflicting values, missing coordinates and source evidence.

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Group assertions by coordinate; unique observed string value yields a state entry, plural values conflict, absent values remain missing. No last-write-wins rule.

Expected coordinate inventories are explicit collections of unique nonblank string IDs; scalar text or bytes and invalid IDs are rejected.

## 6. Mathematical justification
Finite grouping preserves each assertion and exact distinct value; linear in admitted evidence apart from value hashing. Agreement alone is not truth.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
No semantic synonym matching, revision authority, automatic supersession, cross-coordinate inference or external commit. This is bounded equality reconciliation, not the full historical resolver. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/reconcile.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Reconcile/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_agree`, `test_missing` | OPEN — Attributed prior and incoming assertions are represented; independent source authentication and admission completeness remain open. |
| Reconcile/I02 | [§5](#5-mathematical-model) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_agree` | OPEN — Equal-value reconciliation tested; semantic equivalence and revision inference are outside bounded scope. |
| Reconcile/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_conflict` | OPEN — Distinct values remain conflicts; authority for supersession or semantic reconciliation remains open. |
| Reconcile/I04 | [§11](#11-verification-and-evidence) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_missing` | OPEN — Declared missing coordinates stay open; complete assertion and dependency discovery remain open. |
| Reconcile/T01 | [§7](#7-algorithms-and-complexity) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_agree`, `test_conflict` | OPEN — Finite coherent-state candidate or conflict returned; autonomous candidate generation and revision policy remain open. |
| Reconcile/T02 | [§5](#5-mathematical-model) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_conflict` | OPEN — Conflicting values and attribution are preserved; semantic and cross-coordinate preservation need independent evidence. |
| Reconcile/T03 | [§2](#2-success-and-governing-conditions) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_agree`, `test_missing` | OPEN — Agreement on a declared coordinate supports a candidate; actual target acceptance and completeness remain open. |
| Reconcile/T04 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/reconcile.py`: `Assertion, reconcile` | `Tests/test_reconcile.py`: `test_conflict` | OPEN — No external commit or revision authority is granted; operation-specific reversal of external edits belongs to separately authorized execution. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_reconcile.py): 3 passed in the 136-test ordinary Python suite. Coverage: conflict, agreement, missing coordinate. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No semantic synonym matching, revision authority, automatic supersession, cross-coordinate inference or external commit. This is bounded equality reconciliation, not the full historical resolver. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/reconcile.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

## Bounded continuity refinement — Common-base revision reconciliation

`reconcile_revisions(expected, base, revisions)` compares explicitly attributed values against a host-admitted common ancestor. `Absent(coordinate, source)` represents deliberate absence; an omitted record remains unknown. Each distinct changed value is retained as a conflict; a single changed value wins only when base and all declared revisions are present. A reconciled state is a proposal, not a commit. Input provenance, common ancestry, completeness, authorization and semantic equivalence remain host responsibilities.

Native regression evidence: [continuity resource tests](../../Tests/test_continuity_resource.py) and [individual ICC refinement tests](../../Tests/test_continuity_icc.py). The combined scoped suite returned 437/437 in ordinary Python. This extension preserves the existing standalone interfaces. Full semantic, host integration and fresh-conversation qualification remain OPEN; source integration does not imply runtime refresh.

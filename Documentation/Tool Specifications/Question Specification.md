# Question Specification

## Practical orientation

**Question:** Which question is worth asking given available evidence and burden?

**Example:** A question that resolves material ambiguity may be valuable, while asking for information already available adds burden. Two alternatives can remain tied.

**Native starting points:** `Tools.question.select`.

**Inputs:** Candidate questions, four benefit and two burden coordinates, attributed evidence.

**Interpretation boundary:** SELECTED_RELATIVE is a bounded comparison, not proof that no better question exists.

**Transfer exercise:** If two questions have different benefits and costs, what evidence would justify preferring one?

**Related tools:** Goal recovers the target; Search and Observe can resolve information gaps. These are optional routes, not required invocations.


Version: 1.0 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Evaluate worthwhile questions against evidence-grounded benefits and burden. This is an independently callable information tool. It owns this judgment, not another tool's governing job.

## 2. Success and governing conditions
Return a relative, evidence-attributed result on the declared scope or explicit unresolved disposition. Preserve missing evidence and competing alternatives. No external mutation.

## 3. Inputs, outputs and state
Candidate set; selected IDs, nondominated frontier, pending IDs and exact rational worth.

## 4. Mathematical foundations
Finite declared inputs; evidence and semantics supplied by admitted host providers.

## 5. Mathematical model
Four benefits: result sensitivity, information gain, dependency unlock, actionability. Two burdens: answer cost and narrowing risk. All coordinates lie in [0,1]. Worth is sum of benefits divided by one plus sum of burdens; prefer Pareto-nondominated candidates and preserve equal maximum worth.

## 6. Mathematical justification
Dominance compares four benefits and two negated burdens componentwise. Maximizers of a finite nonempty frontier exist. Equal weighting is an explicit inherited policy, not a validated utility model. Pairwise frontier O(n²).

## 7. Algorithms and complexity
The bounded algorithm is specified in sections 5 and 6; malformed inputs are rejected where checked. No claim of exhaustive semantic discovery.

## 8. Execution architecture
Standard library only. Direct callable in ordinary Python. No mandatory controller or Core dependency.

## 9. Composition, dependencies and responsibility boundaries
No question generation, answer execution or invented ratings; score and evidence supplied by host. Pending is not a rejected question. Float-to-Fraction conversion is exact to the supplied binary value; use rational inputs for intended decimal ties. Optional collaboration does not transfer ownership or require a fixed sequence.

## 10. Implementation correspondence
[Native implementation](../../Tools/question.py) realizes the bounded model, not every historical configured obligation.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Question/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/question.py`: `Candidate, select` | `Tests/test_question.py`: `test_no_evidence`, `test_duplicate` | OPEN — Absent evidence remains OPEN and duplicate IDs are rejected; worth evidence authenticity remains host supplied. |
| Question/I02 | [§5](#5-mathematical-model) | `Tools/question.py`: `Candidate, select` | `Tests/test_question.py`: `test_dominance` | OPEN — Four benefit and two burden coordinates support finite dominance; inherited equal weighting and utility validity remain open. |
| Question/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/question.py`: `Candidate, select` | `Tests/test_question.py`: `test_tie` | OPEN — Equal maxima retain plural selection; evidence attribution and blocked question handoff require further review. |
| Question/I04 | [§11](#11-verification-and-evidence) | `Tools/question.py`: `Candidate, select` | `Tests/test_question.py`: `test_no_evidence`, `test_tie` | OPEN — Missing and tied candidates tested; complete inquiry generation and semantic coverage are not established. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_question.py): 4 passed locally within the 111-test suite on verified v1.7 Python source plus this batch. Coverage: dominance, exact tie, absent evidence, duplicate ID. Source identity verified before publication. Full qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No question generation, answer execution or invented ratings; score and evidence supplied by host. Pending is not a rejected question. Float-to-Fraction conversion is exact to the supplied binary value; use rational inputs for intended decimal ties. Further historical recovery, comparative evaluation and broader input validation remain open.

## 13. Sources and provenance
[Take-5 predecessor](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/question_worth_asking.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not a claim of exact historical equivalence.


## Information-value ranking for Goal

Goal question candidates can be ranked using four bounded benefit coordinates: PD result sensitivity, minimax information gain, answer coverage across surviving hypotheses, and the number of distinct goal effects distinguished. Two burden coordinates preserve user effort and ambiguity. `select` keeps only evidence-backed, unblocked candidates on its relative Pareto frontier; tied best candidates remain tied. A question that is useful for source completeness but does not distinguish a goal effect remains visible as OPEN/pending rather than being falsely labelled high-value.


## Decision footprint — finite alternative comparison

`Tools.question.decision_footprint(basis=..., alternatives=..., complete=False)` adapts the historical [IC032 E09 decision-relevance experiment](https://github.com/thytabakman-jpg/Reaserch/blob/a213102d97700ac0e3a28daabe68c029bd2f7c8f/Projects/Tool%20and%20System%20Research/ImprovementCore/experiments/IC032_E09_BLACK_BOX_DECISION_RELEVANCE_001_2026-09-26.md) into the current Question family. It does not restore BlackBoxQueue, an old controller or a universal workflow.

For one unresolved question q and frozen basis b, let A be the supplied admissible resolutions and C the six decision coordinates: policy, admissibility, representation, reachable work, completion and protected result. For coordinate c, v(a,c) is an attributed predicted value or unknown. The footprint D(q,b) = {c in C : there exist a,a' in A with known unequal values v(a,c), v(a',c)}. A witness pair establishes difference in the declared model. Invariance requires declared complete A and known equal values for every supplied resolution; otherwise the coordinate remains OPEN. An observed difference does not close unknown coordinates. The implementation finds a contrasting value against the first known value in O(|A||C|) expected dictionary operations.

Example: two interpretations of a goal yield publish versus hold; policy is in the footprint. If predicted protected-result effects are absent, that coordinate remains OPEN even though policy differs. Predictions are not observations; the host supplies the actual meanings, admissibility and completeness. A prior footprint is not valid on a changed basis without reassessment. PD or Root Cause can inspect contrasting models; Verify can evaluate actual outcome witnesses. Neither is a mandatory prerequisite. This operation does not modify `select` or its existing weighting.

[Tests](../../Tests/test_relevance_recovery.py) exercise 54 complete/incomplete finite fixtures, partial coordinate coverage and rejection of missing prediction evidence. Semantic prediction validity and coverage of the real alternative universe remain OPEN.

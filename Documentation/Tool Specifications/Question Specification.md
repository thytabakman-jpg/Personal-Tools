# Question Specification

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

## 11. Verification and evidence
[Focused tests](../../Tests/test_question.py): 4 passed locally within the 111-test suite on verified v1.7 Python source plus this batch. Coverage: dominance, exact tie, absent evidence, duplicate ID. Source identity verified before publication. Full qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No question generation, answer execution or invented ratings; score and evidence supplied by host. Pending is not a rejected question. Float-to-Fraction conversion is exact to the supplied binary value; use rational inputs for intended decimal ties. Further historical recovery, comparative evaluation and broader input validation remain open.

## 13. Sources and provenance
[Take-5 predecessor](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/question_worth_asking.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not a claim of exact historical equivalence.

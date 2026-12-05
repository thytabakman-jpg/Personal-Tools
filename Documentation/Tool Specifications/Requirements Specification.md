# Requirements Specification

Version: 1.0 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Recover attributed requirements and preferences on declared coordinates. This is an independently callable information tool. It owns this judgment, not another tool's governing job.

## 2. Success and governing conditions
Return a relative, evidence-attributed result on the declared scope or explicit unresolved disposition. Preserve missing evidence and competing alternatives. No external mutation.

## 3. Inputs, outputs and state
Expected coordinates and Evidence rows: coordinate, polarity, source, statement. Output per-coordinate statuses, polarities and evidence.

## 4. Mathematical foundations
Finite declared inputs; evidence and semantics supplied by admitted host providers.

## 5. Mathematical model
Polarity set P excludes UNKNOWN. REQUIRE and PROHIBIT conflict; PREFER and AVOID or hard/soft opposition is tension; empty P is OPEN. Aggregate conflict outranks unresolved tension or missing evidence.

## 6. Mathematical justification
Set membership detects explicit conflicts without silently preferring later evidence. Linear grouping plus fixed-size set tests. Evidence interpretation and authority/supersession are host responsibilities.

## 7. Algorithms and complexity
The bounded algorithm is specified in sections 5 and 6; malformed inputs are rejected where checked. No claim of exhaustive semantic discovery.

## 8. Execution architecture
Standard library only. Direct callable in ordinary Python. No mandatory controller or Core dependency.

## 9. Composition, dependencies and responsibility boundaries
No free-text extraction, authority inference, implicit preference inference, goal change or action authorization. Evidence must already be admitted on declared basis. Optional collaboration does not transfer ownership or require a fixed sequence.

## 10. Implementation correspondence
[Native implementation](../../Tools/requirements.py) realizes the bounded model, not every historical configured obligation.

## 11. Verification and evidence
[Focused tests](../../Tests/test_requirements.py): 4 passed locally within the 111-test suite on verified v1.7 Python source plus this batch. Coverage: hard conflict, missing coordinate, preference, tension. Source identity verified before publication. Full qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No free-text extraction, authority inference, implicit preference inference, goal change or action authorization. Evidence must already be admitted on declared basis. Further historical recovery, comparative evaluation and broader input validation remain open.

## 13. Sources and provenance
[Take-5 predecessor](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/desired_jane.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not a claim of exact historical equivalence.

# Project Manager Specification

Version: 1.0 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Identify the observer-only executable work frontier of a declared project. Classification: Control. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Work rows with dependencies, status, mutation flag, authority and completion evidence; ready, blocked and completed IDs.

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Treat DONE with nonempty completion evidence as admitted completion. A remaining work item is ready iff no unmet dependency, declared blocker, missing completion evidence or missing mutation authority. Nonempty all-done inventory closes relatively.

## 6. Mathematical justification
Finite dependency membership checks give exact frontier for admitted completion labels; linear in declared nodes and edges.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
No task execution, scheduling, authentication of evidence/authority, cycle diagnosis or dependency audit of already-completed work; host owns project identity, authority, complete inventory and valid completion. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/project_manager.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

## 11. Verification and evidence
[Focused tests](../../Tests/test_project_manager.py): 4 passed in the 136-test ordinary Python suite. Coverage: dependency frontier, missing authority, missing completion evidence, completion. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No task execution, scheduling, authentication of evidence/authority, cycle diagnosis or dependency audit of already-completed work; host owns project identity, authority, complete inventory and valid completion. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/project_manager.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

# Search Specification

Version: 1.0 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Retrieve relevant evidence from a declared corpus. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Query, expected document IDs, attributed Document rows; ranked document/term matches, missing IDs and searched count.

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Casefold and tokenize word strings. Score by cardinality of unique query/document term intersection; return positive matches descending by count, deterministic ID tie order. Relative coverage requires observed IDs equal expected IDs.

## 6. Mathematical justification
Set intersection yields exact declared lexical matches, not semantic relevance; linear token scanning plus O(m log m) result sorting.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
Host provides corpus and provenance. No live search, synonym expansion, semantic retrieval, factual validation or completeness beyond the declared IDs. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/search.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

## 11. Verification and evidence
[Focused tests](../../Tests/test_search.py): 3 passed in the 136-test ordinary Python suite. Coverage: rank, missing document, no match. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
Host provides corpus and provenance. No live search, synonym expansion, semantic retrieval, factual validation or completeness beyond the declared IDs. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-2/blob/main/SEARCH_INTERFACE.md); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

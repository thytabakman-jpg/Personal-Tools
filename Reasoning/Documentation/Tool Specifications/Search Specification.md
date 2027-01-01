# Search Specification

## Practical orientation

**Question:** Which supplied documents contain query terms?

**Example:** A search returning no matches in a partial inventory differs from a complete declared lexical search with no matches. Neither establishes semantic absence.

**Native starting points:** `Tools.search.search`.

**Inputs:** A query, expected document IDs, and text with provenance.

**Interpretation boundary:** SEARCHED_RELATIVE concerns the admitted lexical corpus; missing documents remain OPEN.

**Transfer exercise:** How would you interpret no matches when half the expected documents are absent?

**Related tools:** Question assesses unresolved information needs; Observe records sources. These are optional routes, not required invocations.


Version: 1.1 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Retrieve relevant evidence from a declared corpus. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Query, expected document IDs, attributed Document rows; ranked document/term matches, missing IDs and searched count. Query and document provenance must be strings; the ID inventory must be a collection of distinct nonempty strings, not scalar text.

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

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Search/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/search.py`: `Document, search` | `Tests/test_search.py`: `test_missing` | OPEN — Declared corpus and missing IDs tracked; corpus provenance authenticity and live retrieval remain outside scope. |
| Search/I02 | [§5](#5-mathematical-model) | `Tools/search.py`: `Document, search` | `Tests/test_search.py`: `test_rank` | OPEN — Lexical overlap ordering tested; semantic relevance and synonym discovery remain open. |
| Search/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/search.py`: `Document, search` | `Tests/test_search.py`: `test_missing` | OPEN — Missing document identities retained; host corpus provider and attribution boundaries remain open. |
| Search/I04 | [§11](#11-verification-and-evidence) | `Tools/search.py`: `Document, search` | `Tests/test_search.py`: `test_no_match`, `test_missing` | OPEN — No-match distinguished from missing inventory; real corpus completeness and recall remain open. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_search.py): 3 passed in the 136-test ordinary Python suite. Coverage: rank, missing document, no match. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
Host provides corpus and provenance. No live search, synonym expansion, semantic retrieval, factual validation or completeness beyond the declared IDs. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-2/blob/main/SEARCH_INTERFACE.md); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

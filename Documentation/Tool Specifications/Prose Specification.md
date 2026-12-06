# Prose Specification

Version: 1.1 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Evaluate reader-facing prose against explicit frozen constraints without silent rewriting. Classification: Information. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Text, forbidden substrings, ordered anchors and attributed statuses for meaning, earned claim strength and no inflation; pass, fail or open with violations.

Forbidden substrings and ordered anchors are explicit collections of nonempty strings, not scalar strings or bytes. An attributed semantic-evidence row identifies a known string gate, a string PASS/FAIL/OPEN status, and a nonblank source. Reject malformed inventories and unhashable/nontext gate or status fields with ValueError before returning a disposition; do not reinterpret a whole phrase as character-level constraints. This is an input-admission rule, not semantic authentication. [Qualified implementation](https://github.com/thytabakman-jpg/Personal-Tools/commit/15673fde9bab50de619eec75b261dfa6be53e9e7) passed 243 valid-frame equivalence cases, six malformed-input cases and the 258-test regression suite ([receipt](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47707955948)).

## 4. Mathematical foundations
Finite declared input frame. Domain evidence, interpretation and authority are separately supplied by admitted providers.

## 5. Mathematical model
Check forbidden casefolded substrings and sequential exact anchor occurrences. Any lexical violation or FAIL gate fails. Otherwise PASS for each semantic gate with no OPEN gives relative acceptance; missing or unresolved gates remain OPEN.

## 6. Mathematical justification
Substring and ordered occurrence tests establish only the supplied literal constraints. Semantic satisfaction comes from admitted evidence, not lexical tests.

## 7. Algorithms and complexity
Apply the finite algorithm in sections 5 and 6. Reject malformed inputs where checked; unsupported semantics remain outside the bounded contract.

## 8. Execution architecture
Standard library only. Independently callable in ordinary Python; no fixed sequence or required controller.

## 9. Composition, dependencies and responsibility boundaries
No rewriting, fact checking, semantic extraction, historic profile parity or reader-load inference; source authentication and retention of evidence in output need further work. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/prose.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Prose/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_open`, `test_pass` | OPEN — Declared semantic witness gates and missing evidence are distinguished; evidence authenticity and independent reader assessment remain open. |
| Prose/I02 | [§5](#5-mathematical-model) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_forbidden`, `test_order` | OPEN — Forbidden strings and ordered anchors are checked; semantic meaning and reader-load judgments remain supplied. |
| Prose/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_open` | OPEN — Unprovided meaning, claim-strength and inflation gates remain open; explicit provider handoff and retained attribution need review. |
| Prose/I04 | [§11](#11-verification-and-evidence) | `Tools/prose.py`: `assess` | `Tests/test_prose.py`: `test_order`, `test_forbidden`, `test_open` | OPEN — Finite negative constraint tests executed; general semantic, reader-facing and historical profile coverage remains open. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_prose.py): 4 passed in the 136-test ordinary Python suite. Coverage: missing semantic evidence, forbidden span, anchor order, all gates. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No rewriting, fact checking, semantic extraction, historic profile parity or reader-load inference; source authentication and retention of evidence in output need further work. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/prose.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

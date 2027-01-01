# Name Specification

## Practical orientation

**Question:** Which name identifies the grounded subject?

**Example:** A short label may be ambiguous. Choose a grounded subject and a distinguishing qualifier on admitted evidence.

**Native starting points:** `Tools.name.select_name`.

**Inputs:** NameCandidate records, occupied names and naming policy.

**Interpretation boundary:** A selected candidate is not a file rename or proof of subject identity.

**Transfer exercise:** If two equally grounded subjects compete, why not just select the shortest?

**Related tools:** Goal recovers the referent; Prose reviews wording. These are optional routes, not required invocations.


Version: 1.0 | Status: bounded native realization; full semantic qualification and external mutation OPEN.

## 1. Identity and intentional architecture

Name owns evidence-relative selection of a faithful, distinguishing, admissible label for an identified object in a declared retrieval context. Conversation titles motivate the tool; files, folders, repositories, documents, tools and functions are admitted when identity and policy are supplied. A bounded invocation targets a recommendation, not mutation of the external object. Goal recovery, architecture evaluation, evidence extraction and repair execution are distinct jobs.

## 2. Success and governing conditions

Preserve governing identity, add distinguishing topic when supported, obey the naming policy and avoid supplied namespace collisions. Never replace the established primary subject with a generic activity merely because it is shorter or available. Return OPEN for uncertainty, BLOCKED for infeasibility, CONFLICT for inconsistent rendered declarations. Reopen when evidence, context, namespace or policy changes. Selection does not prove global optimality or external renaming.

## 3. Inputs, outputs and state

Host supplies finite NameCandidate records: subject, optional qualifier, nonempty evidence, subject_fit and qualifier_fit. Policy inputs: occupied names excluding the target's own current name, separator (default colon-space), suffix, maximum code-point length and forbidden characters. Conversations use subject first; file policy including extensions, versions and platform constraints comes from host. Output: status, name or None, alternatives, reason, diagnostic rows (except early conflict). No persistent state.

## 4. Mathematical foundations

Names are labels relative to object, context and namespace, not the object's identity itself. Subject-fit ordinal levels: 1 contextual, 2 relevant, 3 governing identity. Qualifier-fit ordinal levels: 0 absent, 1 useful, 2 distinguishing. Host declarations are neither probabilities nor cardinal utilities; the native function does not verify evidence truth.

## 5. Mathematical model

For finite admitted set C, render n(c) = subject + separator and qualifier when nonempty + suffix. Let k(x) = casefold(NFC(x)). Feasible set F contains candidates whose rendered length is within the limit, characters are neither forbidden nor Unicode Cc, and key is not occupied. Let P contain candidates of maximal subject fit in C. If subject keys in P are not unique, return OPEN. Otherwise maximize (qualifier fit, negative rendered length) lexicographically within F intersect P. Empty intersection returns BLOCKED; distinct tied maximizing names return OPEN; unique name returns SELECTED. Inconsistent declarations sharing a rendered key with different subject key or fit levels return CONFLICT.

## 6. Mathematical justification

Finite nonempty sets attain a maximum. Primary subject restriction prevents compensatory loss of identity. Feasibility enforces declared constraints. Lexicographic order requires no cardinal fit weights. Brevity compares candidates only after equal qualifier fit within the same normalized primary subject. Ties preserve unresolved choice. These are bounded decision rules, not proof of semantic correctness.

## 7. Algorithms and complexity

Build occupied-key hash set; validate, render and diagnose candidates; track conflicting keys; identify primary subject; filter and rank feasible primary labels. Expected linear work in input text and candidate count before sorting alternatives (O(a log a) comparisons for a alternatives); linear storage in supplied names and diagnostics. Host owns semantic candidate generation.

## 8. Execution architecture

Independent standard-library module. ChatGPT supplies grounded candidates and namespace, invokes select_name, returns recommendation to user or an independently authorized execution service. Process multiple objects individually with updated namespace when uniqueness is required. Joint batch optimization is not implemented. No account, filesystem, GitHub or network access.

## 9. Composition, dependencies and responsibility boundaries

Name owns name selection. Goal optionally supplies purpose, Architect organizational context, Multi-Object distinguishing relations, Repair defect evidence; host supplies semantic grounding. None is mandatory. Authorized external service owns mutation and post-mutation verification. No Core abstraction admitted. Native Architect ownership audit resolved seven declared obligations without competing ownership; graph check returned no cycles. Authority and inventory completeness remain OPEN; this is a scoped declaration audit.

## 10. Implementation correspondence

[Tools/name.py](../../Tools/name.py) realizes the bounded policy. Logical executable responsibilities: identity in docstring; imports at module start; configuration in fields and entry defaults; NameCandidate data structure; select_name admission; _key normalization; select_name ranking and constraints; orchestration in select_name; result helper and early conflict output; public NameCandidate and select_name. Host owns semantic evidence, candidate generation and platform-specific validation. Automatic inference, completeness, joint optimization and fresh-chat discovery remain unresolved.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Name/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_empty_and_invalid`, `test_ambiguous_subject` | OPEN — Invalid and ambiguous input cases tested; source grounding and fit-value validity remain host supplied. |
| Name/I02 | [§5](#5-mathematical-model) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_subject_first`, `test_distinguishing_qualifier` | OPEN — Identity-first selection and distinguishing qualifiers tested; semantic adequacy of supplied candidates remains open. |
| Name/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_tie_and_conflict` | OPEN — Tie/conflict handling checked; source interpretation and namespace-provider adequacy remain open. |
| Name/I04 | [§11](#11-verification-and-evidence) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_shortest_on_equal_fit_and_order_invariance` | OPEN — Order invariance and equal-fit policy tested; discovery and coverage of possible names remain open. |
| Name/T01 | [§7](#7-algorithms-and-complexity) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_collision_uses_alternative`, `test_empty_and_invalid` | OPEN — Collision alternatives and invalid candidates tested; autonomous generation remains outside native scope. |
| Name/T02 | [§5](#5-mathematical-model) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_no_lower_subject_fallback` | OPEN — Subject identity is preserved under fallback constraint; semantic identity proof remains open. |
| Name/T03 | [§2](#2-success-and-governing-conditions) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_subject_first`, `test_shortest_on_equal_fit_and_order_invariance` | OPEN — Bounded name selection policy tested; actual retrieval benefit requires evidence. |
| Name/T04 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/name.py`: `select_name, NameCandidate` | `Tests/test_name.py`: `test_file_policy`, `test_unicode_collision_and_controls` | OPEN — Bounded filename policy tested; external rename authority and reversibility remain separate. |

## 11. Verification and evidence

[Tests/test_name.py](../../Tests/test_name.py) covers subject-first preference, qualifier fit, ambiguity, collision alternatives, identity protection, file policy, invalid/empty evidence, ties/conflicts, Unicode and control-character handling, brevity and order invariance. Ordinary Python execution on verified v1.4 source-equivalent base (main a9bcb361541de33a3dd6e555dcfd295a76ebc065) plus two new modules: 84/84 scoped tests, 10/10 Name tests. Tested new source bytes matched Git blob hashes. Full semantic qualification remains OPEN.


Cross-repository pilot: [canonical printable-ASCII projection fixtures](../../Tests/test_name_shared.py), blob 0e87b37d4ddacb31a22b267c95389121f6f246ed, verify status/name/alternatives/reason against the bounded Name function. The matching [Go implementation and test](https://github.com/thytabakman-jpg/Local-File-Renamer/tree/74dfdc0fcfeff8c4c486dee87180bfc35674c70f/internal/naming) passed all nine shared cases and rejects unsupported Unicode. Python 95 test methods passed on retrieved v1.7 plus the exact new fixture; Name source blob 2c92569e691f319e5e207f4180c9b0eb4e33a0db. The Go test blob is 90e0b580e65f8e3233b72fed8821886ad40d3cdf. Only this bounded projection has been compared; product integration, full Unicode parity, full diagnostics, current-main-wide verification and portable release refresh remain OPEN. File Sorter is a proposed consumer, not a required runtime dependency.

## 12. Limitations, alternatives and open questions

Evidence and ordinal fit truth are not independently checked. Early conflict drops detailed rows. NFC plus casefold is a conservative declared collision policy, not platform-specific equality; device names, byte limits and other platform rules require host validation. No chat title discovery, renaming or automatic title-generation control is implemented. A separate browser adapter requires appropriate access and verification. Source integration does not establish portable publication or fresh-chat discovery.

## 13. Sources and provenance

User-approved generalization of conversation naming: specific subject first, not generic activity. Follows [repository architecture](../../../README.md), [documentation standard](../Tool%20Documentation%20Standard.md) and [tool boundaries](../README.md#tool-selection-and-boundaries). Initial bounded model is new, not historical recovery.


### Complete finite input admission

All supplied candidate rows must pass input admission before a rendered-candidate conflict can be returned. A malformed row cannot be hidden by an earlier conflict. Six permutations of a conflicting pair and malformed third row exercise this requirement (`test_malformed_candidate_not_hidden_by_conflict`). This is bounded input admission, not a claim that semantic candidate generation is complete.

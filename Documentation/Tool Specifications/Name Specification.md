# Name Specification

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

## 11. Verification and evidence

[Tests/test_name.py](../../Tests/test_name.py) covers subject-first preference, qualifier fit, ambiguity, collision alternatives, identity protection, file policy, invalid/empty evidence, ties/conflicts, Unicode and control-character handling, brevity and order invariance. Ordinary Python execution on verified v1.4 source-equivalent base (main a9bcb361541de33a3dd6e555dcfd295a76ebc065) plus two new modules: 84/84 scoped tests, 10/10 Name tests. Tested new source bytes matched Git blob hashes. Full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions

Evidence and ordinal fit truth are not independently checked. Early conflict drops detailed rows. NFC plus casefold is a conservative declared collision policy, not platform-specific equality; device names, byte limits and other platform rules require host validation. No chat title discovery, renaming or automatic title-generation control is implemented. A separate browser adapter requires appropriate access and verification. Source integration does not establish portable publication or fresh-chat discovery.

## 13. Sources and provenance

User-approved generalization of conversation naming: specific subject first, not generic activity. Follows [repository architecture](../../README.md), [documentation standard](../Tool%20Documentation%20Standard.md) and [tool boundaries](../README.md#tool-selection-and-boundaries). Initial bounded model is new, not historical recovery.

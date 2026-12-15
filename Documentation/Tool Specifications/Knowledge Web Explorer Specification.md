# Knowledge Web Explorer Specification

## Practical orientation

**Question:** Can a reader navigate the declared knowledge web?

**Example:** Folder reachability is not semantic dependency evidence. A valid path can still have a missing anchor.

**Native starting points:** `Tools.knowledge_web_explorer.audit`, `Tools.knowledge_web_explorer.closure`, `Tools.knowledge_web_explorer.propose_repairs`, `Tools.knowledge_web_explorer.audit_discovery`.

**Inputs:** Frozen file inventory, sources, authority roots and explicit redirects.

**Interpretation boundary:** PASS_RELATIVE concerns admitted links and reachability, not semantic correctness or executed repair.

**Transfer exercise:** Distinguish a missing anchor, missing target and unchecked external link.

**Related tools:** Search retrieves lexical evidence; Architect examines source dependencies. These are optional routes, not required invocations.


Version: 1.2 | Status: bounded native development; historical and semantic qualification OPEN.

## 1. Identity and intentional architecture

Knowledge Web Explorer owns the navigation and typed reference geometry of a declared information corpus. Its standing purpose is to make every admitted file and folder a usable entry point without conflating a link, a folder, an evidential relation and a scientific prerequisite. For a frozen corpus X, declared authority targets T, and explicit navigation interpretation I, the invocation target is an evidenced graph and a report of reachability and unresolved defects (Sigma in §2). The user may select any subset of authority targets. A candidate repair may be constructed from an explicitly authorized target mapping; external writes are not its governing job. The legacy visualization is a separate consumer, not a requirement of ordinary Python.

## 2. Success and governing conditions

Relative navigation passes when every declared entry reaches every designated authority by supported forward navigation, all supported local references resolve, and no declared inventory, Markdown body or recognized parser gap remains open. Missing targets from incomplete inventories are unknown, not verified defects. External URLs, semantic dependency sufficiency and unsupported renderer behaviour are outside this predicate. Preserve source text except exact mapped link destinations; never invent replacement identities, remove READMEs, rearrange folders, or infer truth from connectivity. Prefer minimal exact edits. Candidate success requires a fresh scan of the resulting entire declared corpus, not just the edited files. No external mutation authority or live corpus retrieval is acquired.

## 3. Inputs, outputs and state

`audit(basis, files, sources, authorities, complete=False, folder_entries=None)` takes a named frozen basis, unique case-sensitive repository-relative file IDs, Markdown/MDX source strings keyed by ID, required authority file IDs, host-declared inventory completeness, and optional folder-to-entry-file routes. Ancestor folders and root are derived from inventory. README.md supplies a default entry route where present. Output includes snapshot digest, entry population, typed edges, exact character-span references, unresolved defects, unchecked occurrences, missing source bodies, unsupported sources, non-Markdown scan exclusions, isolated entries and per-entry distances to authorities. `closure(report,seeds,direction)` returns reference discovery distances. `propose_repairs(...,redirects,...)` accepts explicit old-target-to-new-target paths, including fragment mappings, and returns candidate source texts plus complete before/after reports; it performs no writes.

### Arbitrary-entry discoverability

`audit_discovery(basis, files, sources, tasks, complete=False, folder_entries=None, entries=None, max_visits=20)` adds a target-blind lexical navigation trial. `tasks` maps natural-language queries to nonempty lists of independently declared acceptable file identities (alternatives, not conjunctions). Defaults test every declared file/folder entry against each query. Only supported resolved forward links and folder-entry routes are eligible. The ranking policy sees visible Markdown link labels, not destination identities, unopened file bodies or shortest paths. HTML links without extracted labels have no lexical cue; folder-entry cues are README. Match unique case-folded word tokens; rank the discovered frontier by descending query/label overlap, then first exposure. Expand each entry at most once. The evaluator stops on a declared acceptable file, so success is an oracle-stopped proxy, not demonstrated semantic recognition by an AI.

Report ordered visits, selected route, distinct file reads (folders are not file reads), shortest eligible hops, extra off-route reads, excess route hops and FOUND/BUDGET/EXHAUSTED_RELATIVE per trial. The visit budget counts distinct expanded entries, including folders. Missing coverage, supported-link defects, unsupported source syntax or unsuccessful trials retain OPEN; external links, non-Markdown outgoing routes and unsupported rendering remain outside the simulation. The experiment digest binds the corpus snapshot, queries, accepted targets, entry population, budget and ranking policy. Compare repairs on identical tasks, entry population and budget, retaining the original reachability/anchor audit. Shortest-path availability is not a discovery guarantee. No automatic repair or new authority is conferred by a lexical score.

## 4. Mathematical foundations

Let F be finite file identities, D their folder prefixes including root, V=F union D, A a nonempty subset of F. The frozen source map is partial on F. Reference occurrences are source spans with raw destination, normalized path, fragment and classification. Direction, occurrence identity and source evidence are preserved. Folder entry routes are a separate relation, not evidence of semantic dependence. Missing, external, unsupported and valid destinations are distinguished.

## 5. Mathematical model

Let E be supported resolved forward navigation edges, Q non-navigation references (embeds and definitions), and J folder-entry routes. For each v in V, calculate breadth-first distance in E union J to every a in A. Report A minus reachable(v) and isolated vertices. Reference discovery separately traverses E union Q (or its converse or their union); J never enters dependency closure. A candidate repair replaces only a defective recognized local destination with an explicitly mapped existing target; mapped fragments must exist and existing fragment obligations cannot disappear. Edits apply at descending character offsets, then all sources are re-indexed. Snapshot identity hashes the declared inventory, sources, authority targets and routes; the host establishes whether the named basis is authentic.

## 6. Mathematical justification

Finite breadth-first traversal enumerates the reachable set with minimum unweighted hop counts; the union of inverse edges is not a forward-navigation certificate. A missing path in a partial graph is not proof of real isolation. A folder prefix cannot establish a dependency edge. Exact span replacement preserves other characters, but does not independently establish semantic target equivalence. Re-auditing the complete declared successor prevents a repaired link from substituting for global navigation closure. The bounded scanner is not a CommonMark/GFM renderer proof.

## 7. Algorithms and complexity

Mask fenced code, comments and simple inline code while preserving offsets. Recognize bounded inline links, reference definitions and HTML href/src destinations; resolve POSIX relative/root paths and percent-encoding, simple ATX slugs and explicit anchors. Identify unsupported recognizable syntax as OPEN. Construct the reverse of the supported forward navigation graph E union J once. For each requested authority a in A, BFS from a on that reverse graph gives d(v,a) because reversal is a length-preserving bijection between forward v-to-a paths and reversed a-to-v paths. Traversal is O(|A|(|V|+|E|+|J|)) worst case excluding neighbour sorting, scanning and output construction. Report construction has O(|V||A|) worst-case space/time before sorting missing-authority lists. The previous per-entry BFS bound was O(|V|(|V|+|E|+|J|)). This is a workload-dependent gain, not a guaranteed end-to-end speedup: [desktop receipt](https://github.com/thytabakman-jpg/ICC-System/actions/runs/47708773363) records 263 tests, 3,172 exact serialized-output equivalence cases, and measured 3.06x / 2.77x / 0.98x for 1 / 3 / 150 authorities on 151 entries. Dense-authority overhead remains visible; no navigation or reference semantics changed. Reverse discovery performs BFS per supplied seed. Candidate editing applies only reviewed redirects and repeats the full audit; a path absent from an incomplete inventory cannot license a rewrite.

## 8. Execution architecture

Standard library only; independently callable, no disk/network mutation, no mandatory controller. Host retrieves the actual inventory and sources and selects authoritative targets. ICC can coordinate audit, candidate construction and Verify receipts through its existing read-only bindings. Report declared scope and snapshot digest; independently validate actual published content and then rescan if authorized to apply a candidate.

## 9. Composition, dependencies and responsibility boundaries

Architect evaluates structural organization; Explorer evaluates navigation and reference geometry. Repair owns general defect evaluation and protected correction; Explorer supplies domain-specific exact candidate link edits and diagnostics. Verify owns claim-relative witness conjunction and hierarchical closure; Explorer owns domain-specific reachability evidence. Search retrieves from a declared corpus, Integrity assesses support, Transfer evaluates transfer licensing; none inherits navigation ownership. File Sorter and the legacy JS graph renderer remain distinct external execution/presentation consumers. No new Core primitive or required import is justified. Compile dependency indexing and local link-candidate operations are recovered here; RecursiveCompiler global closure is recovered in Verify. Cross-repository inventory and code/configuration references remain OPEN, not silently assigned elsewhere.

## 10. Implementation correspondence

[Implementation](../../Tools/knowledge_web_explorer.py): `_valid` and `audit` admit the declared frame; `_mask`, `_anchors`, `_resolve`, `_scan` index bounded syntax; `_reachable`, `audit` and `closure` realize graph obligations; `propose_repairs` constructs exact candidate texts and rescans. Host supplies source authenticity, full inventory, semantic target mapping, external authority and independent post-write verification. No shared Core operation or runtime import is required. OPEN: richer parser, cross-repository provider, typed non-link dependency admission, cached rechecks, rendered-route equivalence, and autonomous candidate discovery.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Knowledge Web Explorer/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_invalid_entry`, `test_missing_body_and_incomplete` | OPEN — Entry and corpus completeness checked; live retrieval and complete renderer qualification remain open. |
| Knowledge Web Explorer/I02 | [§5](#5-mathematical-model) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_all_entries`, `test_reverse_is_not_forward` | OPEN — Forward reachability is distinguished from reverse access; semantic dependency inference remains outside scope. |
| Knowledge Web Explorer/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_external_explicit`, `test_unsupported_open` | OPEN — External and unsupported references retain explicit dispositions; live provider adequacy remains open. |
| Knowledge Web Explorer/I04 | [§11](#11-verification-and-evidence) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_partial_inventory_no_rewrite`, `test_missing_body_and_incomplete` | OPEN — Partial inventory cannot support broad rewrite; corpus-wide completeness remains host supplied. |
| Knowledge Web Explorer/V01 | [§3](#3-inputs-outputs-and-state) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_invalid_entry`, `test_external_explicit` | OPEN — Admitted entry and external-reference evidence checked; independent corpus authenticity remains open. |
| Knowledge Web Explorer/V02 | [§11](#11-verification-and-evidence) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_broken_and_anchor`, `test_code_not_links`, `test_image_not_clickable_route` | OPEN — Broken anchors, code and image-route exclusions have negative fixtures; full renderer falsification coverage remains open. |
| Knowledge Web Explorer/V03 | [§2](#2-success-and-governing-conditions) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_all_entries`, `test_missing_body_and_incomplete` | OPEN — Finite navigation closure requires declared coverage; missing live corpus inventory remains open. |
| Knowledge Web Explorer/V04 | [§5](#5-mathematical-model) | `Tools/knowledge_web_explorer.py`: `audit, closure, propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_unsupported_open`, `test_partial_inventory_no_rewrite` | OPEN — Unsupported/partial frames retain OPEN and prevent broad changes; stale corpus/version treatment remains host responsibility. |
| Knowledge Web Explorer/T01 | [§7](#7-algorithms-and-complexity) | `Tools/knowledge_web_explorer.py`: `propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_repair`, `test_no_guess` | OPEN — Explicit mapped repair proposals are tested; inferred or guessed rewrites remain outside scope. |
| Knowledge Web Explorer/T02 | [§5](#5-mathematical-model) | `Tools/knowledge_web_explorer.py`: `propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_partial_inventory_no_rewrite`, `test_code_not_links` | OPEN — Partial frames and code exclusions protect unrelated content; independent semantic preservation remains open. |
| Knowledge Web Explorer/T03 | [§2](#2-success-and-governing-conditions) | `Tools/knowledge_web_explorer.py`: `propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_repair`, `test_broken_and_anchor` | OPEN — Explicit correction against declared reference failure tested; actual external target acceptance remains open. |
| Knowledge Web Explorer/T04 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/knowledge_web_explorer.py`: `propose_repairs` | `Tests/test_knowledge_web_explorer.py`: `test_no_guess`, `test_partial_inventory_no_rewrite` | OPEN — Candidate repairs do not authorize external writes; apply authority and reversibility remain separate. |

## 11. Verification and evidence

[Focused tests](../../Tests/test_knowledge_web_explorer.py) cover every entry, reverse versus forward, missing bodies, incomplete inventories, broken paths/anchors, folder-route separation, exact repair, refusal to guess, code/comments, unsupported syntax, external URLs, invalid entry, non-clickable embeds and partial-inventory rewrite refusal. [ICC integration](../../Tests/test_navigation_integration.py) exercises native audit, candidate repair and Verify with actual receipts, preserving original source. 13 focused tests, one integration test, and 156 total scoped tests passed in ordinary Python on the candidate before publication. No claim of full historical parity or live corpus validation.

**Discoverability v1.2:** Eight additive tests cover misleading labels with unchanged shortest paths, budget failure, alternative targets, arbitrary entry, incomplete scope, non-navigation references, duplicate/cyclic frontier, input admission, experiment identity, and a native scoped ICC comparison (five calls across Explorer, Architect, Raise the Ceiling and Verify). The full local portable suite uses the verified v1.64 source basis plus the additive candidate; unrelated subsequent main changes are not covered by that suite. Independent live AI retrieval, semantic recognition, realistic workload calibration and cross-repository recovery remain OPEN. No CI dispatch is required.

## 12. Limitations, alternatives and open questions

Only the declared single-repository inventory and bounded Markdown/MDX syntax are scanned; external links are explicitly unchecked. Reference-style usage, nested parentheses, advanced Markdown/HTML, non-Markdown content, cross-repository links, repository ref policies, code/configuration dependencies, semantic prerequisites, and rendered heading slug equivalence need further qualification. A non-Markdown file can be listed but its outgoing routes are not extracted. Reference definitions and embeds never create forward navigation by themselves. Unrecognized syntax may escape the conservative gap detector; PASS_RELATIVE means supported-syntax relative only. Empty directories absent from file inventory are not inferred. Actual repair authority, source integrity, protected content, relocation of existing valid references and reviewed semantic target identity remain external or OPEN. Legacy source-specific inventory rewriting and reviewed-path cache reuse remain distinct unrecovered obligations. Historical source deletion is blocked pending recovery and dependency verification.

## 13. Sources and provenance

[Legacy typed closure](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-closure.mjs), [legacy graph construction](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/build-graph.mjs), [legacy dependency coordinator](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-scan.mjs), [Compile Dependency](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/compile_dependencies.mjs), and [Verify](Verify%20Specification.md). This is bounded source-informed recovery, not a proof of complete equivalence or a new owner of legacy application-specific rendering.

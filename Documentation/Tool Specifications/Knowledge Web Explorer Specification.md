# Knowledge Web Explorer Specification

Version: 1.0 | Status: bounded native development; historical and semantic qualification OPEN.

## 1. Identity and intentional architecture

Knowledge Web Explorer owns the navigation and typed reference geometry of a declared information corpus. Its standing purpose is to make every admitted file and folder a usable entry point without conflating a link, a folder, an evidential relation and a scientific prerequisite. For a frozen corpus X, declared authority targets T, and explicit navigation interpretation I, the invocation target is an evidenced graph and a report of reachability and unresolved defects (Sigma in §2). The user may select any subset of authority targets. A candidate repair may be constructed from an explicitly authorized target mapping; external writes are not its governing job. The legacy visualization is a separate consumer, not a requirement of ordinary Python.

## 2. Success and governing conditions

Relative navigation passes when every declared entry reaches every designated authority by supported forward navigation, all supported local references resolve, and no declared inventory, Markdown body or recognized parser gap remains open. Missing targets from incomplete inventories are unknown, not verified defects. External URLs, semantic dependency sufficiency and unsupported renderer behaviour are outside this predicate. Preserve source text except exact mapped link destinations; never invent replacement identities, remove READMEs, rearrange folders, or infer truth from connectivity. Prefer minimal exact edits. Candidate success requires a fresh scan of the resulting entire declared corpus, not just the edited files. No external mutation authority or live corpus retrieval is acquired.

## 3. Inputs, outputs and state

`audit(basis, files, sources, authorities, complete=False, folder_entries=None)` takes a named frozen basis, unique case-sensitive repository-relative file IDs, Markdown/MDX source strings keyed by ID, required authority file IDs, host-declared inventory completeness, and optional folder-to-entry-file routes. Ancestor folders and root are derived from inventory. README.md supplies a default entry route where present. Output includes snapshot digest, entry population, typed edges, exact character-span references, unresolved defects, unchecked occurrences, missing source bodies, unsupported sources, non-Markdown scan exclusions, isolated entries and per-entry distances to authorities. `closure(report,seeds,direction)` returns reference discovery distances. `propose_repairs(...,redirects,...)` accepts explicit old-target-to-new-target paths, including fragment mappings, and returns candidate source texts plus complete before/after reports; it performs no writes.

## 4. Mathematical foundations

Let F be finite file identities, D their folder prefixes including root, V=F union D, A a nonempty subset of F. The frozen source map is partial on F. Reference occurrences are source spans with raw destination, normalized path, fragment and classification. Direction, occurrence identity and source evidence are preserved. Folder entry routes are a separate relation, not evidence of semantic dependence. Missing, external, unsupported and valid destinations are distinguished.

## 5. Mathematical model

Let E be supported resolved forward navigation edges, Q non-navigation references (embeds and definitions), and J folder-entry routes. For each v in V, calculate breadth-first distance in E union J to every a in A. Report A minus reachable(v) and isolated vertices. Reference discovery separately traverses E union Q (or its converse or their union); J never enters dependency closure. A candidate repair replaces only a defective recognized local destination with an explicitly mapped existing target; mapped fragments must exist and existing fragment obligations cannot disappear. Edits apply at descending character offsets, then all sources are re-indexed. Snapshot identity hashes the declared inventory, sources, authority targets and routes; the host establishes whether the named basis is authentic.

## 6. Mathematical justification

Finite breadth-first traversal enumerates the reachable set with minimum unweighted hop counts; the union of inverse edges is not a forward-navigation certificate. A missing path in a partial graph is not proof of real isolation. A folder prefix cannot establish a dependency edge. Exact span replacement preserves other characters, but does not independently establish semantic target equivalence. Re-auditing the complete declared successor prevents a repaired link from substituting for global navigation closure. The bounded scanner is not a CommonMark/GFM renderer proof.

## 7. Algorithms and complexity

Mask fenced code, comments and simple inline code while preserving offsets. Recognize bounded inline links, reference definitions and HTML href/src destinations; resolve POSIX relative/root paths and percent-encoding, simple ATX slugs and explicit anchors. Identify unsupported recognizable syntax as OPEN. Traverse each entry by BFS, O(|V|(|V|+|E|+|J|)) worst case plus scanning and sorting, with output proportional to reported reachability. Reverse discovery performs BFS per supplied seed. Candidate editing applies only reviewed redirects and repeats the full audit; a path absent from an incomplete inventory cannot license a rewrite.

## 8. Execution architecture

Standard library only; independently callable, no disk/network mutation, no mandatory controller. Host retrieves the actual inventory and sources and selects authoritative targets. ICC can coordinate audit, candidate construction and Verify receipts through its existing read-only bindings. Report declared scope and snapshot digest; independently validate actual published content and then rescan if authorized to apply a candidate.

## 9. Composition, dependencies and responsibility boundaries

Architect evaluates structural organization; Explorer evaluates navigation and reference geometry. Repair owns general defect evaluation and protected correction; Explorer supplies domain-specific exact candidate link edits and diagnostics. Verify owns claim-relative witness conjunction and hierarchical closure; Explorer owns domain-specific reachability evidence. Search retrieves from a declared corpus, Integrity assesses support, Transfer evaluates transfer licensing; none inherits navigation ownership. File Sorter and the legacy JS graph renderer remain distinct external execution/presentation consumers. No new Core primitive or required import is justified. Compile dependency indexing and local link-candidate operations are recovered here; RecursiveCompiler global closure is recovered in Verify. Cross-repository inventory and code/configuration references remain OPEN, not silently assigned elsewhere.

## 10. Implementation correspondence

[Implementation](../../Tools/knowledge_web_explorer.py): `_valid` and `audit` admit the declared frame; `_mask`, `_anchors`, `_resolve`, `_scan` index bounded syntax; `_reachable`, `audit` and `closure` realize graph obligations; `propose_repairs` constructs exact candidate texts and rescans. Host supplies source authenticity, full inventory, semantic target mapping, external authority and independent post-write verification. No shared Core operation or runtime import is required. OPEN: richer parser, cross-repository provider, typed non-link dependency admission, cached rechecks, rendered-route equivalence, and autonomous candidate discovery.

## 11. Verification and evidence

[Focused tests](../../Tests/test_knowledge_web_explorer.py) cover every entry, reverse versus forward, missing bodies, incomplete inventories, broken paths/anchors, folder-route separation, exact repair, refusal to guess, code/comments, unsupported syntax, external URLs, invalid entry, non-clickable embeds and partial-inventory rewrite refusal. [ICC integration](../../Tests/test_navigation_integration.py) exercises native audit, candidate repair and Verify with actual receipts, preserving original source. 13 focused tests, one integration test, and 156 total scoped tests passed in ordinary Python on the candidate before publication. No claim of full historical parity or live corpus validation.

## 12. Limitations, alternatives and open questions

Only the declared single-repository inventory and bounded Markdown/MDX syntax are scanned; external links are explicitly unchecked. Reference-style usage, nested parentheses, advanced Markdown/HTML, non-Markdown content, cross-repository links, repository ref policies, code/configuration dependencies, semantic prerequisites, and rendered heading slug equivalence need further qualification. A non-Markdown file can be listed but its outgoing routes are not extracted. Reference definitions and embeds never create forward navigation by themselves. Unrecognized syntax may escape the conservative gap detector; PASS_RELATIVE means supported-syntax relative only. Empty directories absent from file inventory are not inferred. Actual repair authority, source integrity, protected content, relocation of existing valid references and reviewed semantic target identity remain external or OPEN. Legacy source-specific inventory rewriting and reviewed-path cache reuse remain distinct unrecovered obligations. Historical source deletion is blocked pending recovery and dependency verification.

## 13. Sources and provenance

[Legacy typed closure](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-closure.mjs), [legacy graph construction](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/build-graph.mjs), [legacy dependency coordinator](https://github.com/thytabakman-jpg/Reaserch/blob/9f0ac1a1e9375c465a9f2f512725c84734979836/Tools%20and%20Workflows/Individual%20Tools/Knowledge%20Web%20Explorer/dependency-scan.mjs), [Compile Dependency](https://github.com/thytabakman-jpg/Take-5/blob/b41b667ecc74568d2548b427b54260b451bdccc4/runtime/compile_dependencies.mjs), and [Verify](Verify%20Specification.md). This is bounded source-informed recovery, not a proof of complete equivalence or a new owner of legacy application-specific rendering.

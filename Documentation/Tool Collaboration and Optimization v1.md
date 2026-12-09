# Tool Collaboration and Optimization

> Historical policy: the invocation defaults in this document are superseded by [version 2](Tool%20Collaboration%20and%20Optimization%20v2.md). Mathematical refinements and original bounded evidence are retained.


Version 1.0. Bounded native qualification; semantic discovery and external host integration remain open.

## Governing job

Increase useful tool applications and efficiency while preserving the governing job, existing native interfaces, full evidence, and independent verification. Use the cheapest adequate operation rather than minimizing call count. Repeated tool use is useful when application, target, question or admitted evidence differs. Do not count a tool alias as an independent family. No automatic mutation authority or paid compute is introduced.

## Shared transport and application identity

`Core/collaboration.py` supplies `Application`, `Invocation` and `CollaborationSession`. Register trusted read-only callbacks explicitly, with application identity, tool family, version and purpose. Each callback receives the same session and can invoke another registered application. Direct and nested callbacks use one shared counter (default 100); exact active recursion is rejected; a depth bound and an optional full-analysis profile constrain execution. A returned receipt is only a transport fact. A caller independently admits results and retains its own semantic judgment. Failed calls remain in receipts. Native tool functions remain independently callable and do not automatically call a language model. `ICC.icc.session_capabilities` adapts session registrations to ICC without making Core depend on ICC. The host discovers and binds actual applications, supplies semantic proposals, chooses and integrates assistance and verifies completion.

Default local policy for full Architect and Plan analyses is an opt-in profile `(4,4)` (four distinct useful assisting families, at most four direct calls). `coverage` reports transport-family shortfall; the host must assess relevance, semantic success and any justified exception. ICC normal direct default is `(4,10)`, with explicit larger limits allowed. Its existing distinct-family completion floor is unchanged. The default 100 is an initial shared execution ceiling, not a target, permission to spend money, or a proof of completion. Nested calls count once in the shared session; ICC direct receipts and nested session receipts are separate views, not additive counts.

## Mathematical and representational improvements

- `Core.core.cyclic_components` is one iterative SCC implementation consumed by Architect, Goal and Plan. Architect preserves list results; Goal and Plan preserve tuple results. It ignores dangling edges on its declared finite graph. Goal/Plan admit closed graphs before their internal use. 512 finite three-node graphs and a 2,500-node chain/cycle are regression witnesses.
- `Plan.audit_distinctness` uses candidate positions rather than repeated scans of all pairs. `Plan.evaluate_frontier` indexes candidates and compared/uncertain IDs instead of repeatedly scanning pair results. 729 three-candidate finite fixtures compared complete baseline and candidate frontier results; an independent direct-relations regression is included. Earlier distinctness comparisons and large-graph experiments are bounded evidence, not universal performance guarantees.
- `Architect.declared_dependency_predecessors` and `dependency_path` preserve the deterministic shortest-path witness by storing predecessors and reconstructing a selected path. Original materializing API remains unchanged. Finite graph tests cover all 512 three-node directed graphs plus a large chain and one-shot iterables. On a 40-node chain the full path representation contains 11,440 identifier entries versus 780 predecessor entries; do not confuse entry count with byte size or savings when all paths are retrieved.
- `Core.evidence.EvidenceStore` is an optional in-process content-addressed store for JSON-compatible values. It retains compact full bytes, returns an index, and supports keyed retrieval with hash verification. Explicit conversion of native typed outputs is the adapter's job; no claim of arbitrary Python object serialization or cross-session persistence. Prefer full compact delivery when it is smaller or all evidence is immediately needed.

## Further work and evidence boundary

Local scoped regression: 507 tests passed. Actual native Goal and Plan framed the campaign; a bounded ICC source survey inspected 28 Python modules and 378 declared-reference module pairs before the final evidence module addition, identifying larger-function and shared-dependency candidates. Static references and exact AST identity are not semantic equivalence or evidence of defects. Further methodological reconstruction, loop/search optimization, source parser decomposition, tool-specific application registries and automatic host application discovery need qualified per-operation evidence. PD/PDAudit remains excluded from the portable runtime. Do not claim fresh-chat activation or persistent execution from a ZIP or commit alone.

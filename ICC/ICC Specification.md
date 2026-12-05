# ICC Specification

Version: 1.1 | Status: bounded native bootstrap; full semantic and historical qualification OPEN.

## 1. Identity and intentional architecture

ICC is a controller whose standing purpose is to maximize productive utilization of available capabilities toward a governing goal. The bearer is ICC, the bounded target is evidence-supported completion of the host-supplied goal within its declared interpretation and authority, and satisfaction is relative to the admitted obligations and independent host verification. The development target is a more effective ordinary ChatGPT, not a more elaborate controller. This is a controller, not an additional specialized reasoning tool. A user may call any tool directly. ICC coordinates but does not own goal recovery, semantic evidence, domain mathematics, specialized judgments, or external mutation.

The initial scope is synchronous, trusted, read-only callable bindings in ordinary Python. No fixed tool count, named prerequisite, mandatory call sequence, or automatic external execution is admitted.

## 2. Success and governing conditions

Completion requires every declared obligation discharged by nonempty host-admitted evidence and a separate verifier returning True. Tool execution, tool success, state change and overall completion are distinct. Preserve the governing goal, separate evidence and authority, permit reopening on a supported conflict, and never interpret budget exhaustion or absence of proposals as success. Do not run a known unavailable or non-read-only binding. The host owns binding trust, evidence truth, action ranking and authorization. The controller owns bounded selection, real execution accounting and continuation. Maximize productive utilization is a standing mandate, not a claim that this first policy globally optimizes it.

## 3. Inputs, outputs and state

State contains immutable goal, a nonempty unique tuple of obligation IDs, discharged (obligation, evidence) pairs and distinct findings. Capability declares identity, version, job, callable and read-only classification. Action is a capability name and JSON-object arguments: plain dictionaries with string keys, plain lists, strings, booleans, integers, finite floats or null, recursively. Top-level argument names must be nonempty. Tuples and non-string nested keys are rejected rather than silently coerced. Discovery supplies a finite current repertoire. Proposal supplies a finite ordered list of candidate actions. Consume translates an actual successful receipt into a Delta of newly proved or reopened obligations and findings. All three collections must be tuples; proof and reopening entries must be two-element tuples. A string is not a collection of findings; malformed structures are rejected before state update. verify independently evaluates closure. Receipts record identity/version, normalized actual arguments, attempted execution, observed outcome/error and admitted state change. Result contains state, receipts, skipped actions and COMPLETE_RELATIVE, OPEN, BUDGET or BLOCKED disposition. Call limit is a nonnegative integer (default 12).

## 4. Mathematical foundations

The agreed ICC development plan recovers the action/outcome distinction: state z, admissible actions A(z), outcome relation T(z,a), policy pi(z), terminal classifier Tau(z). The projection union over a in A(z) of T(z,a) loses action identity; retain actual action-specific receipts. This is a finite, host-grounded operational subset of the historical controller carrier, not a replacement for it. Productive utilization, synergy and global optimality require further recovered semantics.

## 5. Mathematical model

Let R be the frozen required obligations, D a partial evidence map with domain contained in R, and F the set of findings. z=(goal,R,D,F). The host proposes ordered candidates; pi selects the first whose identity has a current admitted callable and whose (z, identity, version, canonical arguments) has not already been attempted. On an actual successful result, the host supplies P (newly proved pairs), U (reopened pairs) and N (new findings). Require dom(P) subset R minus dom(D), dom(U) subset dom(D), unique disjoint keys and nonempty evidence. Update D'=(D restricted to dom(D) minus dom(U)) union P and F'=F union N union evidence(U). Changed state is not by itself proof of goal-relative gain. Closure predicate: dom(D)=R AND verify(z, receipts)=True. Failed invocation creates an error receipt but no admitted delta; another action may be selected. Invalid admission or callback failure is BLOCKED. No new admitted candidate is OPEN. Reaching the call bound without verified closure is BUDGET.

## 6. Mathematical justification

The transition preserves dom(D) subset R by construction. The same exact state/capability/version/arguments cannot be attempted twice in a run. For finite returning callbacks and finite proposal lists, each continued iteration consumes one call, so the loop terminates within max_calls executions plus a final terminal check. This does not bound wall time of a callback or prove semantic evidence. Completion cannot be inferred merely from a successful call or exhausted proposals. Host-generated evidence and ranking can be wrong; the native guard verifies structure only. No arbitrary scalar utility, exhaustive conductor traversal or universal optimality theorem is asserted.

## 7. Algorithms and complexity

Re-discover and re-propose after each attempted call, filter unavailable or repeated actions, execute the selected binding and consume its outcome. Use normalized JSON argument identity, state-value identity and a seen set. Per iteration costs include discovery, candidate enumeration, serialization, set/map updates, sorting, callable and host callback costs. With finite returning providers the number of invocations is bounded by max_calls; no universal runtime or cost savings asserted. The host may propose a single sufficient action or none.

## 8. Execution architecture

Import from ICC.icc in the ordinary Python runtime root. Call run(goal, required, discover=..., propose=..., consume=..., verify=..., max_calls=...). The callbacks are synchronous host-supplied trusted Python functions; Python cannot call back into the ChatGPT language model or connected external services merely because their names appear in a registry. A real adapter is required. Arguments are JSON-compatible; a tool requiring rich objects receives an adapter which constructs them. The portable package includes the controller and its tests. Retain the previous verified distribution on failure. No persistent session or background autonomy is asserted.

## 9. Composition, dependencies and responsibility boundaries

ICC imports only the Python standard library. No specialized tool or Core is mandatory. Goal may supply a governing target, Architect a structure judgment, Name a label, Integrity verification evidence, or the host supply equivalent admissible inputs. Specialized tool contracts remain their sole semantic authorities. File Sorter owns local application and filesystem execution; portable reasoning algorithms may be reused as pinned canonical-source snapshots if equivalence and packaging benefit are demonstrated. Migration engine owns Git history-preserving operations; a remote execution adapter needs authenticated access and the same protections, not another implementation of its semantics. ChatGPT owns semantic evidence, provider adaptation, authorization and final judgment. The root refresh protocol owns deployment. ICC does not replace the older Take-5 runtime or authorize migration of ICC-System.

## 10. Implementation correspondence

[icc.py](icc.py) realizes records (Capability, Action, State, Delta, Receipt, Result), admission (_text, _key and run), state updates (_advance), ordered selection, actual invocation, error accounting and termination (run). Local realization: declared-state accounting, bounded selection and continuation. Host realization: semantic proposal, trusted binding, evidence admission and verification. Core realization: none required. OPEN: independent semantic discovery, general productive-policy mathematics, dynamic obligation expansion, durable resume, external authorization and live connector execution. The module follows the ten logical executable responsibilities, combining small related functions rather than adding empty scaffolding.

## 11. Verification and evidence

Native Architect from verified v1.5 audited 14 proposed ownership obligations and five unit jobs: RESOLVED_IN_DECLARATIONS; proposed implementation graph had zero cyclic components. Semantic adequacy and inventory completeness remain OPEN. Six controller tests in [test_icc.py](../Tests/test_icc.py) executed together with the existing 84 portable tests: 90 passed. Native Name and Architect cycle check complete two declared obligations in two calls; a one-call baseline stops with the second obligation open. Dynamic repertoire after a failed route, no-gain repeat rejection, unavailable/non-read-only action handling, invalid evidence, reopening and completion guard are exercised. This is a bounded comparison against a first-result stopping baseline, not a matched general ChatGPT superiority experiment. Controller and test blob identities: b5a6f4bbd627a7b47ae89e08391458d6b45881ae and e04c04aa00eb5f081eff7babbb46d920d9976e37. No external workflow or Windows operation used.

Self-improvement revision 1.1: four new regression methods cover nested non-string keys, tuple arguments, malformed delta structures and exact admitted JSON value/whole-finding preservation. The full scoped suite passed 94/94 on CPython 3.13.5. Candidate code and test blob identities: `8ab027dc37a6007b45a0bb332237104c0491f94b` and `b266d7f743b9d507e176413f0cf3f72da4676ec7`. Invalid arguments block before invocation; invalid deltas retain the actual receipt without changing state. The earlier six-test evidence remains historical. No broader autonomy or optimization claim follows.

## 12. Limitations, alternatives and open questions

No historical behavioural equivalence, automated semantic ranking, global productivity optimization, externally durable task continuation or independent host activation proven. Call budget does not interrupt a hung callback. Provider classifications and evidence are trusted, not independently verified by ICC; untrusted code is excluded. Current goals have fixed required IDs; new findings can change actions or reopen existing obligations, not silently change the governing target. JSON argument normalization is a bounded comparison, not semantic equivalence. Future work: recover ICC128/ICC118 and ASSERT mathematics, compare real matched tasks and cost, improve evidence and continuation, and add explicit authorized execution interfaces only where demonstrated useful.

## 13. Sources and provenance

- [Agreed ICC System Development Plan, pinned source](https://github.com/thytabakman-jpg/ICC-System/commit/cf62e4289cfef9834826a4b03fb3d841cf5441ee), especially sections 3–10 and their historical research anchors.
- [Personal-Tools Tool Documentation Standard](../Documentation/Tool%20Documentation%20Standard.md), including the thirteen-section outline and collective boundaries.
- [Architect Specification](../Documentation/Tool%20Specifications/Architect%20Specification.md) and [Name Specification](../Documentation/Tool%20Specifications/Name%20Specification.md).
- [Personal-Tools v1.5 source](https://github.com/thytabakman-jpg/Personal-Tools/commit/df27c875a5775d50ff736b706f95b2701f662929) and [root distribution procedure](../README.md#portable-release-synchronization).
- The later user-approved placement puts this bounded operational controller in Personal-Tools/ICC; the earlier development plan remains provenance, not a second active specification.

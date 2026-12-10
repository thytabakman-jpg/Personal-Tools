# Project Manager Specification

## Practical orientation

**Question:** Which declared work is ready, blocked or evidenced done?

**Example:** A DONE item without evidence is not accepted as done. A mutation lacking authority is blocked even when its predecessors are satisfied.

**Native starting points:** `Tools.project_manager.frontier`.

**Inputs:** Work records with predecessors, status, completion evidence and mutation authority.

**Interpretation boundary:** COMPLETE_RELATIVE concerns the supplied inventory, not all actual effects.

**Transfer exercise:** If a predecessor is DONE but lacks evidence, is its consumer ready?

**Related tools:** Plan constructs phases; ICC coordinates admitted work. These are optional routes, not required invocations.


Version: 1.1 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Identify the observer-only executable work frontier of a declared project. Classification: Control. The standing job is distinct from each bounded invocation and external action authority.

## 2. Success and governing conditions
Return a result justified relative to the admitted input contract or a typed unresolved disposition. Preserve required evidence and protections; a proposed or classified action is not an executed action.

## 3. Inputs, outputs and state
Work rows with dependencies, status, mutation flag, authority and completion evidence; ready, blocked and completed IDs. Admit distinct nonempty string work identities, string dependency identities in a finite collection (not scalar text), a Boolean mutation flag, and string authority and evidence. Freeze each dependency collection once before evaluating the frontier.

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

**Persistent-system handoff (architecture clarification):** The frontier is a snapshot, not a durable job queue or dispatch authorization. A persistent execution host outside the active ChatGPT invocation owns queue admission, priorities, leases, dispatch, monitoring, recovery, and durable receipts. ChatGPT is the goal interpreter, designer, supervisor and exception-resolution provider when invoked; it can perform bounded work during that invocation. The host can consume Project Manager's frontier without requiring continuous ChatGPT presence, but must independently admit current resources, source identity, prerequisites and authority before dispatch. Readiness in the frontier is not verified worker availability. Completion evidence returns through the owning source record and the independent verification boundary. This clarification adds no scheduler to the native tool.

## 9. Composition, dependencies and responsibility boundaries
No task execution, scheduling, authentication of evidence/authority, cycle diagnosis or dependency audit of already-completed work; host owns project identity, authority, complete inventory and valid completion. Optional providers may supply valid inputs; they do not acquire semantic ownership.

## 10. Implementation correspondence
[Implementation](../../Tools/project_manager.py) realizes the bounded model. It is not a full historical configured tool reconstruction.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles); runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; listed concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Project Manager/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_evidence` | OPEN — Completion without evidence stays open; independent evidence authenticity and project inventory discovery remain open. |
| Project Manager/I02 | [§5](#5-mathematical-model) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_frontier` | OPEN — Declared dependency ordering determines ready frontier; actual work-state semantics remain supplied. |
| Project Manager/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_authority`, `test_evidence` | OPEN — Authority and missing-completion-evidence blocks remain distinct; handoff and independent authority admission remain open. |
| Project Manager/I04 | [§11](#11-verification-and-evidence) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_done`, `test_frontier` | OPEN — Finite done/ready cases tested; actual complete work and dependency inventory remain open. |
| Project Manager/C01 | [§3](#3-inputs-outputs-and-state) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_frontier`, `test_done` | OPEN — Observer-only snapshot and frontier implemented; actual state transitions are outside the current tool contract. |
| Project Manager/C02 | [§7](#7-algorithms-and-complexity) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_frontier` | OPEN — Ready frontier tested; scheduling and autonomous selection are outside scope; priority policy requires separate authority. |
| Project Manager/C03 | [§8](#8-execution-architecture) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_evidence` | OPEN — Missing receipt prevents claimed closure; actual continuation, execution and resource consumption belong to the host. |
| Project Manager/C04 | [§2](#2-success-and-governing-conditions) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_authority` | OPEN — Declared mutation authority is checked without execution; authentication and external write control remain separate. |
| Project Manager/C05 | [§11](#11-verification-and-evidence) | `Tools/project_manager.py`: `Work, frontier` | `Tests/test_project_manager.py`: `test_evidence`, `test_done` | OPEN — Declared completion witness required; independent reopening and whole-inventory completion qualification remain open. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_project_manager.py): 4 passed in the 136-test ordinary Python suite. Coverage: dependency frontier, missing authority, missing completion evidence, completion. Exact tested source identity checked before publication; full semantic qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No task execution, scheduling, authentication of evidence/authority, cycle diagnosis or dependency audit of already-completed work; host owns project identity, authority, complete inventory and valid completion. Additional adversarial input validation, historical recovery and comparative real-task evidence remain OPEN.

## 13. Sources and provenance
[Predecessor evidence](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/project_manager.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not proof of historical equivalence.

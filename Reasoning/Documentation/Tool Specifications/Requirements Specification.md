# Requirements Specification

## Practical orientation

**Question:** Which coordinates are required, prohibited, preferred or unresolved?

**Example:** A preference for compact wording is not a prohibition of detail. A required and prohibited value for the same coordinate creates conflict.

**Native starting points:** `Tools.requirements.recover`.

**Inputs:** Expected coordinates and attributed Evidence records with polarity and source.

**Interpretation boundary:** RECOVERED_RELATIVE does not invent omitted requirements or authorize implementation.

**Transfer exercise:** Distinguish an explicit prohibition from a preference to avoid something.

**Related tools:** Goal separates objective from constraints; Plan checks admissible routes. These are optional routes, not required invocations.


Version: 1.1 | Status: bounded native development; semantic qualification OPEN.

## 1. Identity and intentional architecture
Recover attributed requirements and preferences on declared coordinates. This is an independently callable information tool. It owns this judgment, not another tool's governing job.

## 2. Success and governing conditions
Return a relative, evidence-attributed result on the declared scope or explicit unresolved disposition. Preserve missing evidence and competing alternatives. No external mutation.

## 3. Inputs, outputs and state
Expected coordinates and Evidence rows: coordinate, polarity, source, statement. Output per-coordinate statuses, polarities and evidence.

## 4. Mathematical foundations
Finite declared inputs; evidence and semantics supplied by admitted host providers.

## 5. Mathematical model
Polarity set P excludes UNKNOWN. REQUIRE and PROHIBIT conflict; PREFER and AVOID or hard/soft opposition is tension; empty P is OPEN. Aggregate conflict outranks unresolved tension or missing evidence.

Expected coordinate inventories are explicit collections of nonblank string IDs; scalar text or bytes are rejected rather than interpreted as character or byte identifiers.

## 6. Mathematical justification
Set membership detects explicit conflicts without silently preferring later evidence. Linear grouping plus fixed-size set tests. Evidence interpretation and authority/supersession are host responsibilities.

## 7. Algorithms and complexity
The bounded algorithm is specified in sections 5 and 6; malformed inputs are rejected where checked. No claim of exhaustive semantic discovery.

## 8. Execution architecture
Standard library only. Direct callable in ordinary Python. No mandatory controller or Core dependency.

## 9. Composition, dependencies and responsibility boundaries
No free-text extraction, authority inference, implicit preference inference, goal change or action authorization. Evidence must already be admitted on declared basis. Optional collaboration does not transfer ownership or require a fixed sequence.

## 10. Implementation correspondence
[Native implementation](../../Tools/requirements.py) realizes the bounded model, not every historical configured obligation.

### Profile obligation inventory reconciliation

Basis: [documentation standard v3.4](../Tool%20Documentation%20Standard.md#role-specific-obligation-profiles). Runtime source `86ed784cd3ea390e8f5bfa496f394ea568920649`, scoped 187-test suite passed. This is a first complete inventory of the declared applicable profile IDs, not full semantic qualification. Every new row remains OPEN for the full obligation; concrete test references identify bounded evidence and the stated next discriminator. Existing section and tool-specific obligation inventory, historical synthesis and semantic witness validation remain OPEN. Preserve all prior source and anchors.

| Obligation ID | Authoritative section | Python implementation / candidate locator | Test evidence locator | Disposition and next discriminator |
|---|---|---|---|---|
| Requirements/I01 | [§3](#3-inputs-outputs-and-state) | `Tools/requirements.py`: `Evidence, recover` | `Tests/test_requirements.py`: `test_preference`, `test_missing` | OPEN — Declared attributed polarity records accepted; free-text extraction, attribution authority and authenticity remain outside native scope. |
| Requirements/I02 | [§5](#5-mathematical-model) | `Tools/requirements.py`: `Evidence, recover` | `Tests/test_requirements.py`: `test_conflict`, `test_tension` | OPEN — Conflicting requirements and preference tension are distinguished; semantic interpretation requires host evidence. |
| Requirements/I03 | [§9](#9-composition-dependencies-and-responsibility-boundaries) | `Tools/requirements.py`: `Evidence, recover` | `Tests/test_requirements.py`: `test_conflict`, `test_tension` | OPEN — Conflicts/tension retained with attributed records; resolution and supersession authority remain open. |
| Requirements/I04 | [§11](#11-verification-and-evidence) | `Tools/requirements.py`: `Evidence, recover` | `Tests/test_requirements.py`: `test_missing` | OPEN — Missing coordinate stays OPEN; complete requirement discovery is not established. |

## 11. Verification and evidence
[Focused tests](../../Tests/test_requirements.py): 4 passed locally within the 111-test suite on verified v1.7 Python source plus this batch. Coverage: hard conflict, missing coordinate, preference, tension. Source identity verified before publication. Full qualification remains OPEN.

## 12. Limitations, alternatives and open questions
No free-text extraction, authority inference, implicit preference inference, goal change or action authorization. Evidence must already be admitted on declared basis. Further historical recovery, comparative evaluation and broader input validation remain open.

## 13. Sources and provenance
[Take-5 predecessor](https://github.com/thytabakman-jpg/Take-5/blob/main/runtime/desired_jane.py); [responsibility map](../Knowledge%20Web.md#94-second-responsibility-resolution-pass). New bounded adaptation, not a claim of exact historical equivalence.

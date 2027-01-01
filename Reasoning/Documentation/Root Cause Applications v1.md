# Root Cause Applications v1

This extension preserves the independent diagnostic kernel and its declared evidence boundary. Twelve distinct uses were demonstrated on bounded fixtures; eight use existing functions and four are new additive native operations.

| Application | Native operation |
|---|---|
| Rival rejection | `run_root_cause` |
| Unique root within a declared frame | `run_root_cause` |
| Plural root candidates | `run_root_cause` |
| Unresolved rivals | `run_root_cause` |
| No supported root in a covered frame | `run_root_cause` |
| Reject compensation as attribution | `run_root_cause` with `ContrastWitness` |
| Detect frame drift | `run_root_cause` with `ContrastWitness` |
| Map population exposure | `map_mechanism_exposure` |
| Identify informative probes | `audit_rival_discrimination` |
| Classify recurrence across cases | `audit_recurrence` |
| Audit interventions | `audit_interventions` |
| Identify minimal failing configurations | `audit_mechanism_sets` |

## New contracts

- `audit_rival_discrimination(basis, probes, predictions)` compares each declared unordered rival pair on probes where both predictions exist. Missing predictions remain unknown; the reverse index records which rival pairs a probe could discriminate. It does not execute an experiment or select an action.
- `audit_recurrence(basis, cases, observations)` classifies attributed case observations as recurred, not recurred, unknown, missing, stale or unlicensed. Each row has a basis, evidence reference, tri-state failure and admission. Coverage is relative to the case inventory; nonrecurrence is not proof of repair.
- `audit_interventions(basis, mechanism, trials, observations)` separates declared isolated removal evidence, relief with unresolved attribution, compensation, persistent failure, observational-only evidence, frame drift and open/missing evidence. Each row declares mechanism, role, basis, evidence, before/after failure, comparability, licence and isolation. A returned removal witness is not causal certification.
- `audit_mechanism_sets(basis, mechanisms, configurations)` consumes explicit active mechanism sets with attributed tri-state failure and admission on a fixed basis. It preserves conflicting observations and excludes stale or unlicensed ones. For a failing configuration of cardinality k, all 2^k-1 proper subsets must have admitted nonfailure evidence to claim minimality within the table; an observed smaller failing configuration disproves minimality. No monotonicity or extrapolation is assumed. Work is bounded by the supplied observations, not enumeration of absent configurations. A fully classified table is not a causal proof.

All four preserve `causal_assurance=OPEN`. Intervention licensing, comparability, semantic hypothesis generation, evidence authenticity and causal interpretation remain external. Plan owns experiment scheduling; Verify owns independent verification; Repair owns repair candidates. The four-assistant full-specialist and ten-primary full ICC policies are unchanged. Core guidance adds four routes for Question, Integrity, Repair and Raise the Ceiling. Existing entry points remain intact.

## Qualification

`Tests/test_root_cause_applications.py` adds six test methods, including 729 prediction tables, 6,561 partial three-mechanism tables and 27 intervention cases. The full portable test suite passed 561 methods locally. Twelve distinct native Root Cause operations were executed in a full collaboration session; the host supplied finite diagnostic inputs and independently evaluated their declared expected outputs. This is bounded regression evidence, not autonomous causal reasoning or fresh-chat qualification.

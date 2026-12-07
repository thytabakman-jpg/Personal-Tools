# Governing specification: Documentation/Tool Specifications/Goal Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring
# 2. Imports and dependencies: Imports at module start
# 3. Constants and configuration: TERMINAL, MT gate and profile status constants
# 4. Types and data structures: GoalObject, GoalCandidate, GoalCandidateCoverage, GoalRecoveryResult, GoalMTReceipt
# 5. Input admission and normalization: _text_sequence, _valid_mt_preflight, _admissible
# 6. Mathematical primitives: _sequence_signature, _candidate_signature
# 7. Derived operations and algorithms: Finite candidate-frame coverage, admission, conflict and distinct-goal recovery
# 8. Execution and orchestration: recover_goal and recover_goal_configured; configured receipt gate
# 9. Result construction and validation: GoalRecoveryResult and return branches in both entry points
# 10. Public interfaces: recover_goal, recover_goal_configured

"""Native GOAL semantic core.

GOAL recovers the governing goal from candidate control evidence.  It keeps the
goal object G=<X,T,I,Sigma> distinct from protected constraints and fails OPEN
when the admitted evidence does not determine one governing goal.

This module does not manufacture candidate goals from arbitrary prose.  Candidate
generation/evidence extraction is a host semantic responsibility and remains an
explicit environment input.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Iterable
from Core.core import FULL_INVOCATION_PROFILE


TERMINAL={"CLOSED_RELATIVE","OPEN","CONFLICT"}
MT_BLACK_BOX_GATE="MT_BLACK_BOX_SEMANTIC_RETURN_GATE"
MT_PREFLIGHT_STATUSES=frozenset({"CLOSED_RELATIVE","OPEN"})


@dataclass(frozen=True)
class GoalObject:
    """The recovered governing goal G=<X,T,I,Sigma>."""

    X:str
    T:str
    I:str
    Sigma:str


@dataclass(frozen=True)
class GoalCandidate:
    candidate_id:str
    goal:GoalObject
    constraints:tuple[str,...]=()
    evidence:tuple[str,...]=()
    grounded:bool=False
    authority_typed:bool=False
    determinate_enough:bool=False


@dataclass(frozen=True)
class GoalCandidateCoverage:
    """Observed candidate IDs compared with an optional declared finite frame."""

    status:str
    missing_ids:tuple[str,...]=()
    unexpected_ids:tuple[str,...]=()


@dataclass(frozen=True)
class GoalRecoveryResult:
    status:str
    active_goal:GoalObject|None
    active_candidate_ids:tuple[str,...]
    constraint_sets:tuple[tuple[str,...],...]
    admitted_candidate_ids:tuple[str,...]
    rejected_candidate_ids:tuple[str,...]
    blocker:str|None
    evidence:tuple[str,...]
    coverage:GoalCandidateCoverage=GoalCandidateCoverage("UNDECLARED")
    mt_open_objects:tuple[str,...]=()


@dataclass(frozen=True)
class GoalMTReceipt:
    """Configured robust-MT preflight witness required before GOAL."""

    tool_id:str="MT"
    invocation_profile:str=FULL_INVOCATION_PROFILE
    black_box_gate:str=MT_BLACK_BOX_GATE
    status:str="OPEN"
    evidence:tuple[str,...]=()
    open_objects:tuple[str,...]=()


def _text_sequence(value, *, nonempty=False):
    return (isinstance(value,(tuple,list)) and (not nonempty or bool(value))
            and all(isinstance(x,str) and x.strip() for x in value))


def _valid_mt_preflight(receipt:GoalMTReceipt|None)->bool:
    return bool(
        isinstance(receipt,GoalMTReceipt)
        and receipt.tool_id=="MT"
        and receipt.invocation_profile==FULL_INVOCATION_PROFILE
        and receipt.black_box_gate==MT_BLACK_BOX_GATE
        and isinstance(receipt.status,str)
        and receipt.status.upper() in MT_PREFLIGHT_STATUSES
        and _text_sequence(receipt.evidence,nonempty=True)
        and _text_sequence(receipt.open_objects)
    )


def _sequence_signature(value):
    # Distinguish malformed containers from valid evidence sequences without
    # coercing text into characters or attempting to iterate None.
    if isinstance(value,(tuple,list)):
        return ("SEQUENCE",tuple(value))
    return ("INVALID",type(value),value)


def _candidate_signature(candidate:GoalCandidate)->tuple:
    return (
        candidate.goal,
        _sequence_signature(candidate.constraints),
        _sequence_signature(candidate.evidence),
        candidate.grounded is True,
        candidate.authority_typed is True,
        candidate.determinate_enough is True,
    )


def _admissible(candidate:GoalCandidate)->bool:
    return bool(
        isinstance(candidate.candidate_id,str) and candidate.candidate_id.strip()
        and _text_sequence(candidate.evidence,nonempty=True)
        and _text_sequence(candidate.constraints)
        and candidate.grounded is True
        and candidate.authority_typed is True
        and candidate.determinate_enough is True
        and isinstance(candidate.goal,GoalObject)
        and all(isinstance(value,str) and value.strip() for value in (
            candidate.goal.X,candidate.goal.T,candidate.goal.I,candidate.goal.Sigma
        ))
    )


def _candidate_coverage(observed, expected)->GoalCandidateCoverage:
    if expected is None:
        return GoalCandidateCoverage("UNDECLARED")
    if isinstance(expected,(str,bytes)):
        raise ValueError("GOAL_EXPECTED_CANDIDATE_ID_COLLECTION_REQUIRED")
    declared=tuple(expected)
    if any(not isinstance(key,str) or not key.strip() for key in declared):
        raise ValueError("GOAL_EXPECTED_CANDIDATE_ID_REQUIRED")
    basis=set(declared)
    missing=tuple(sorted(basis-observed))
    unexpected=tuple(sorted(observed-basis))
    return GoalCandidateCoverage(
        "MISMATCH" if missing or unexpected else "MATCHED_DECLARED_SET",
        missing,unexpected,
    )


def recover_goal(
    candidates:Iterable[GoalCandidate], *,
    expected_candidate_ids:Iterable[str]|None=None,
)->GoalRecoveryResult:
    """Recover one governing goal or preserve typed non-closure.

    Admission corresponds to the current Goal-Math predicate:
      Grounded(g,E) and AuthorityTyped(g) and DeterminateEnough_J(g).

    Distinct admissible GoalObject values are never silently ranked.  Multiple
    evidence-bearing candidates may support the same GoalObject; their constraint
    sets and evidence remain separately preserved. An optional declared ID set
    is an inventory check, not evidence of semantic generation completeness.
    """
    rows=tuple(candidates)
    for candidate in rows:
        if not isinstance(candidate,GoalCandidate):
            raise TypeError("GOAL_CANDIDATE_REQUIRED")
        if not isinstance(candidate.candidate_id,str):
            raise TypeError("GOAL_CANDIDATE_ID_STRING_REQUIRED")
    coverage=_candidate_coverage({c.candidate_id for c in rows},expected_candidate_ids)
    seen={}
    for candidate in rows:
        prior=seen.get(candidate.candidate_id)
        if prior is not None and _candidate_signature(prior)!=_candidate_signature(candidate):
            return GoalRecoveryResult(
                "CONFLICT",None,(),(),(),(),
                f"GOAL_CANDIDATE_ID_CONFLICT:{candidate.candidate_id}",(),coverage,
            )
        seen[candidate.candidate_id]=candidate

    unique=tuple(seen.values())
    admitted=tuple(c for c in unique if _admissible(c))
    rejected=tuple(c for c in unique if not _admissible(c))

    if coverage.status=="MISMATCH":
        return GoalRecoveryResult(
            "OPEN",None,(),(),
            tuple(c.candidate_id for c in admitted),
            tuple(c.candidate_id for c in rejected),
            "GOAL_CANDIDATE_FRAME_MISMATCH",
            tuple(dict.fromkeys(ev for c in admitted for ev in c.evidence)),
            coverage,
        )

    if not admitted:
        return GoalRecoveryResult(
            "OPEN",None,(),(),
            (),tuple(c.candidate_id for c in rejected),
            "NO_ADMISSIBLE_GOVERNING_GOAL",(),coverage,
        )

    by_goal={}
    for candidate in admitted:
        by_goal.setdefault(candidate.goal,[]).append(candidate)

    if len(by_goal)>1:
        return GoalRecoveryResult(
            "OPEN",None,(),(),
            tuple(c.candidate_id for c in admitted),
            tuple(c.candidate_id for c in rejected),
            "PLURAL_GOVERNING_GOALS",
            tuple(dict.fromkeys(
                ev for c in admitted for ev in c.evidence
            )),
            coverage,
        )

    goal, supporters=next(iter(by_goal.items()))
    return GoalRecoveryResult(
        "CLOSED_RELATIVE",
        goal,
        tuple(c.candidate_id for c in supporters),
        tuple(tuple(c.constraints) for c in supporters),
        tuple(c.candidate_id for c in admitted),
        tuple(c.candidate_id for c in rejected),
        None,
        tuple(dict.fromkeys(ev for c in supporters for ev in c.evidence)),
        coverage,
    )


def recover_goal_configured(
    candidates:Iterable[GoalCandidate],
    mt_receipt:GoalMTReceipt|None, *,
    expected_candidate_ids:Iterable[str]|None=None,
)->GoalRecoveryResult:
    """Configured GOAL boundary with the robust-MT-before-GOAL prerequisite.

    MT may remain OPEN while preserving unresolved semantic residue.  What this
    boundary forbids is claiming a configured GOAL run without a valid robust-MT
    execution witness.
    """
    if not _valid_mt_preflight(mt_receipt):
        return GoalRecoveryResult(
            "OPEN",None,(),(),(),(),
            "MT_PREREQUISITE_REQUIRED",(),GoalCandidateCoverage("NOT_EVALUATED"),
        )

    result=recover_goal(candidates,expected_candidate_ids=expected_candidate_ids)
    mt_evidence=(
        f"MT_PREFLIGHT:{str(mt_receipt.status).upper()}",
        *tuple(x for x in mt_receipt.evidence if isinstance(x,str) and x.strip()),
    )
    return replace(result,evidence=tuple(dict.fromkeys(result.evidence+mt_evidence)),
                   mt_open_objects=tuple(mt_receipt.open_objects))


def audit_parent_coverage(*, required, retained, child_coverage, routes):
    """Check declared parent dimensions on each sufficient composition route.

    Routes encode alternatives; children within a route are conjunctive.
    Coverage is a necessary inventory condition, not a sufficiency proof.
    An empty route is allowed if the parent retains all its obligations.
    """
    def ids(value):
        if not isinstance(value, (tuple, list, set, frozenset)) or any(
                not isinstance(x, str) or not x.strip() for x in value):
            raise ValueError("GOAL_DIMENSION_OR_CHILD_IDS_REQUIRED")
        return frozenset(value)

    from collections.abc import Mapping
    required, retained = ids(required), ids(retained)
    if not required or not retained <= required or not isinstance(child_coverage, Mapping):
        raise ValueError("GOAL_PARENT_COVERAGE_BASIS_INVALID")
    children = {}
    for child, dimensions in child_coverage.items():
        if not isinstance(child, str) or not child.strip():
            raise ValueError("GOAL_CHILD_ID_REQUIRED")
        children[child] = ids(dimensions)
        if not children[child] <= required:
            raise ValueError("GOAL_UNKNOWN_PARENT_DIMENSION")
    if not isinstance(routes, (tuple, list)) or not routes:
        raise ValueError("GOAL_COMPOSITION_ROUTES_REQUIRED")
    missing = []
    for route in routes:
        route = ids(route)
        if not route <= children.keys():
            raise ValueError("GOAL_UNKNOWN_ROUTE_CHILD")
        covered = retained.union(*(children[child] for child in route))
        missing.append(tuple(sorted(required - covered)))
    return {"status": "GAP" if any(missing) else "COVERED_IN_DECLARATIONS",
            "missing_by_route": tuple(missing), "sufficiency": "OPEN"}


def audit_goal_progress(*, governing, current, outcomes, constraints, intermediates,
                        witnessed, claims_complete=False):
    """Check a frozen goal and typed, host-declared outcome IDs on one basis.

    Exact goal identity is structural, not an inference of semantic equivalence.
    Witnessed IDs refer to independently established facts, not planned work.
    """
    def ids(xs):
        if not _text_sequence(xs) or len(set(xs)) != len(xs):
            raise ValueError("INVALID_GOAL_PROGRESS_IDS")
        return set(xs)
    def valid_goal(value):
        return type(value) is GoalObject and all(
            isinstance(coordinate, str) and coordinate.strip()
            for coordinate in (value.X, value.T, value.I, value.Sigma)
        )
    if (not valid_goal(governing) or not valid_goal(current)
            or type(claims_complete) is not bool):
        raise ValueError("INVALID_GOAL_PROGRESS_FRAME")
    o, c, i, w = map(ids, (outcomes, constraints, intermediates, witnessed))
    if not o or o & c or o & i or c & i or not w <= o | c | i:
        raise ValueError("INVALID_GOAL_PROGRESS_ROLES")
    missing = tuple(sorted(o - w))
    unmet = tuple(sorted(c - w))
    drift = governing != current
    return {"status": "DRIFT" if drift else "PREMATURE_COMPLETION"
            if claims_complete and (missing or unmet) else "OPEN"
            if missing or unmet else "PASS_RELATIVE",
            "goal_changed": drift, "missing_outcomes": missing,
            "unverified_constraints": unmet,
            "intermediates_witnessed": tuple(sorted(i & w))}

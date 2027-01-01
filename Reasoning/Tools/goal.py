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
# 10. Public interfaces: recover_goal, recover_goal_configured, goal_capability_guide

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
    dependency_assessment:GoalDependencyResult|None=None

    @property
    def qualification(self)->str:
        return "FORMAL_CANDIDATE_RELATIVE"

    @property
    def dependency_status(self)->str:
        return _dependency_summary(self.dependency_assessment, "knowledge_status")

    @property
    def dependency_readiness(self)->str:
        return _dependency_summary(self.dependency_assessment, "readiness_status", goal_status=self.status)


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


def _recover_goal_identity(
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


def recover_goal(
    candidates:Iterable[GoalCandidate], *,
    expected_candidate_ids:Iterable[str]|None=None,
    dependency_inventory:GoalDependencyInventory|None=None,
    dependency_basis:str|None=None,
)->GoalRecoveryResult:
    """Recover identity independently; optionally assess one explicitly bound dependency root."""
    result=_recover_goal_identity(candidates,expected_candidate_ids=expected_candidate_ids)
    if dependency_inventory is None:
        if dependency_basis is not None:
            raise ValueError("GOAL_DEPENDENCY_INVENTORY_REQUIRED")
        return result
    assessment=assess_goal_dependencies(dependency_inventory)
    if assessment.basis!=dependency_basis or len(assessment.roots)!=1:
        raise ValueError("GOAL_DEPENDENCY_SCOPE_MISMATCH")
    return replace(result,dependency_assessment=assessment)


def recover_goal_configured(
    candidates:Iterable[GoalCandidate],
    mt_receipt:GoalMTReceipt|None, *,
    expected_candidate_ids:Iterable[str]|None=None,
    dependency_inventory:GoalDependencyInventory|None=None,
    dependency_basis:str|None=None,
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

    result=recover_goal(candidates,expected_candidate_ids=expected_candidate_ids,
                        dependency_inventory=dependency_inventory,dependency_basis=dependency_basis)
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


# Multi-root GoalFrame extension. The original recover_goal API remains unchanged.
from collections import defaultdict

GOAL_SLOT_PARTITION_STATUSES=frozenset({"INDEPENDENT_SLOT","PARTITION_OPEN"})
GOAL_RELATIONSHIP_STATUSES=frozenset({"CLOSED_RELATIVE","OPEN","CONFLICT","EXTERNAL_BLOCK"})
GOAL_ALIGNMENT_STATUSES=frozenset({"CLOSED_RELATIVE","OPEN","CONFLICT","EXTERNAL_BLOCK"})

@dataclass(frozen=True)
class GoalSlot:
    """One independently governed root-goal question, not an actor/object category."""
    slot_id:str
    question_identity:str
    authority_ref:str
    required:bool=True
    focal:bool=False
    partition_status:str="INDEPENDENT_SLOT"
    separation_basis:tuple[str,...]=()
    partition_alternatives:tuple[str,...]=()
    expected_candidate_ids:tuple[str,...]|None=None

@dataclass(frozen=True)
class GoalFrameCandidate:
    slot_id:str
    candidate:GoalCandidate

@dataclass(frozen=True)
class GoalSpineNode:
    """A decomposed goal node with an evidenced primary-parent edge."""
    slot_id:str
    parent_id:str
    candidate:GoalCandidate
    parent_evidence:tuple[str,...]

    @property
    def node_id(self)->str:
        return self.candidate.candidate_id

@dataclass(frozen=True)
class GoalFrameObject:
    """A frozen relation-analysis object, mapped losslessly to Multi-Object FrozenObject."""
    object_id:str
    semantic_type:str
    scope:str
    target:str
    primitives:tuple[str,...]=()
    dependencies:tuple[str,...]=()
    role:str=""
    outputs:tuple[str,...]=()
    open_coordinates:tuple[str,...]=()

@dataclass(frozen=True)
class GoalRelationClaim:
    claim_id:str
    relation_type:str
    participants:tuple[str,...]
    evidence:tuple[str,...]
    directed:bool=True

@dataclass(frozen=True)
class GoalRelationshipReceipt:
    receipt_id:str
    provider_id:str
    status:str
    evidence:tuple[str,...]
    coverage_basis:tuple[str,...]
    complete:bool=False
    finding_ids:tuple[str,...]=()

@dataclass(frozen=True)
class GoalAlignmentReceipt:
    receipt_id:str
    status:str
    evidence:tuple[str,...]
    basis:tuple[str,...]
    complete:bool=False

@dataclass(frozen=True)
class GoalFrame:
    slots:tuple[GoalSlot,...]
    candidates:tuple[GoalFrameCandidate,...]
    spine_nodes:tuple[GoalSpineNode,...]=()
    objects:tuple[GoalFrameObject,...]=()
    relation_claims:tuple[GoalRelationClaim,...]=()
    relationship_required:bool=False
    relationship_required_for_alignment:bool=False
    relationship_receipt:GoalRelationshipReceipt|None=None
    alignment_required:bool=False
    alignment_receipt:GoalAlignmentReceipt|None=None
    frame_id:str=""
    version:str=""
    dependency_inventory:GoalDependencyInventory|None=None

@dataclass(frozen=True)
class GoalSlotResult:
    slot_id:str
    required:bool
    focal:bool
    status:str
    partition_status:str
    recovery:GoalRecoveryResult
    spine_status:str
    definition:GoalSlot
    spine_node_ids:tuple[str,...]=()
    blocker:str|None=None

@dataclass(frozen=True)
class GoalFrameResult:
    frame_id:str
    version:str
    goal_recovery_status:str
    relationship_status:str
    alignment_status:str
    hierarchy_status:str
    slots:tuple[GoalSlotResult,...]
    spine_nodes:tuple[GoalSpineNode,...]
    active_goals:tuple[GoalObject,...]
    focal_goals:tuple[GoalObject,...]
    active_goal:GoalObject|None
    relation_objects:tuple[GoalFrameObject,...]
    relation_claims:tuple[GoalRelationClaim,...]
    relationship_receipt:GoalRelationshipReceipt|None
    alignment_receipt:GoalAlignmentReceipt|None
    mt_status:str="NOT_REQUESTED"
    mt_evidence:tuple[str,...]=()
    mt_open_objects:tuple[str,...]=()
    blockers:tuple[str,...]=()
    dependency_assessment:GoalDependencyResult|None=None
    dependency_warnings:tuple[tuple[str,str],...]=()

    @property
    def dependency_status(self)->str:
        return _dependency_summary(self.dependency_assessment,"knowledge_status",
                                   roots=tuple(s.slot_id for s in self.slots if s.required),
                                   warnings=self.dependency_warnings)

    @property
    def dependency_readiness(self)->str:
        return _dependency_summary(self.dependency_assessment,"readiness_status",
                                   roots=tuple(s.slot_id for s in self.slots if s.required),
                                   warnings=self.dependency_warnings,goal_status=self.status)

    @property
    def status(self)->str:
        """Backward-friendly name for the root-recovery status."""
        return self.goal_recovery_status


def _goal_frame_text(value, name):
    if not isinstance(value,str) or not value.strip():
        raise ValueError(f"GOAL_FRAME_{name}_REQUIRED")
    return value


def _goal_frame_sequence(value, name, *, nonempty=False):
    if not isinstance(value,tuple) or (nonempty and not value):
        raise ValueError(f"GOAL_FRAME_{name}_REQUIRED")
    if any(not isinstance(x,str) or not x.strip() for x in value):
        raise ValueError(f"GOAL_FRAME_{name}_INVALID")
    return tuple(value)


def _validate_goal_frame(frame:GoalFrame):
    if type(frame) is not GoalFrame:
        raise TypeError("GOAL_FRAME_REQUIRED")
    _goal_frame_text(frame.frame_id,"FRAME_ID")
    _goal_frame_text(frame.version,"FRAME_VERSION")
    for field_name in ("slots","candidates","spine_nodes","objects","relation_claims"):
        if not isinstance(getattr(frame,field_name),tuple):
            raise ValueError(f"GOAL_FRAME_{field_name.upper()}_TUPLE_REQUIRED")
    for field_name in ("relationship_required","relationship_required_for_alignment","alignment_required"):
        if type(getattr(frame,field_name)) is not bool:
            raise ValueError(f"GOAL_FRAME_{field_name.upper()}_BOOLEAN_REQUIRED")
    # relationship_required_for_alignment also makes relationship analysis required;
    # callers do not need to repeat the same declaration in two flags.

    slots={}
    for slot in frame.slots:
        if type(slot) is not GoalSlot:
            raise TypeError("GOAL_SLOT_REQUIRED")
        sid=_goal_frame_text(slot.slot_id,"SLOT_ID")
        _goal_frame_text(slot.question_identity,"QUESTION_IDENTITY")
        _goal_frame_text(slot.authority_ref,"SLOT_AUTHORITY_REF")
        if type(slot.required) is not bool or type(slot.focal) is not bool:
            raise ValueError("GOAL_SLOT_FLAGS_MUST_BE_BOOLEAN")
        if slot.focal and not slot.required:
            raise ValueError("GOAL_FOCAL_SLOT_MUST_BE_REQUIRED")
        if not isinstance(slot.partition_status,str) or slot.partition_status not in GOAL_SLOT_PARTITION_STATUSES:
            raise ValueError("GOAL_SLOT_PARTITION_STATUS_INVALID")
        _goal_frame_sequence(slot.separation_basis,"SEPARATION_BASIS")
        alternatives=_goal_frame_sequence(slot.partition_alternatives,"PARTITION_ALTERNATIVES")
        if slot.partition_status=="PARTITION_OPEN" and not alternatives:
            raise ValueError("GOAL_SLOT_PARTITION_ALTERNATIVES_REQUIRED")
        expected=slot.expected_candidate_ids
        if expected is not None:
            expected=_goal_frame_sequence(expected,"EXPECTED_CANDIDATE_IDS")
            if len(set(expected))!=len(expected):
                raise ValueError("GOAL_SLOT_EXPECTED_CANDIDATE_IDS_DUPLICATE")
        if sid in slots:
            raise ValueError("GOAL_SLOT_ID_DUPLICATE")
        slots[sid]=slot
    candidates_by_slot=defaultdict(list)
    candidate_locations={}
    structural_conflicts=[]
    for row in frame.candidates:
        if type(row) is not GoalFrameCandidate or not isinstance(row.candidate,GoalCandidate):
            raise TypeError("GOAL_FRAME_CANDIDATE_REQUIRED")
        _goal_frame_text(row.slot_id,"CANDIDATE_SLOT_ID")
        _goal_frame_sequence(row.candidate.constraints,"CANDIDATE_CONSTRAINTS")
        _goal_frame_sequence(row.candidate.evidence,"CANDIDATE_EVIDENCE")
        if row.slot_id not in slots:
            raise ValueError("GOAL_CANDIDATE_UNDECLARED_SLOT")
        cid=row.candidate.candidate_id
        if isinstance(cid,str) and cid.strip():
            prior_slot=candidate_locations.get(cid)
            if prior_slot is not None and prior_slot!=row.slot_id:
                structural_conflicts.append(f"GOAL_CANDIDATE_ID_OR_SLOT_CONFLICT:{cid}")
            elif prior_slot is None:
                candidate_locations[cid]=row.slot_id
        candidates_by_slot[row.slot_id].append(row.candidate)

    node_by_id={}
    node_slot={}
    for node in frame.spine_nodes:
        if type(node) is not GoalSpineNode or not isinstance(node.candidate,GoalCandidate):
            raise TypeError("GOAL_SPINE_NODE_REQUIRED")
        _goal_frame_text(node.slot_id,"SPINE_SLOT_ID")
        _goal_frame_text(node.parent_id,"SPINE_PARENT_ID")
        _goal_frame_sequence(node.candidate.constraints,"SPINE_CANDIDATE_CONSTRAINTS")
        _goal_frame_sequence(node.candidate.evidence,"SPINE_CANDIDATE_EVIDENCE")
        _goal_frame_sequence(node.parent_evidence,"SPINE_PARENT_EVIDENCE",nonempty=True)
        if node.slot_id not in slots:
            raise ValueError("GOAL_SPINE_NODE_UNDECLARED_SLOT")
        nid=_goal_frame_text(node.node_id,"SPINE_NODE_ID")
        if nid in slots or nid in candidate_locations:
            structural_conflicts.append(f"GOAL_SPINE_NODE_ID_COLLISION:{nid}")
            continue
        prior=node_by_id.get(nid)
        if prior is not None:
            structural_conflicts.append(f"GOAL_SPINE_NODE_ID_CONFLICT:{nid}")
            continue
        node_by_id[nid]=node
        node_slot[nid]=node.slot_id

    object_ids=set()
    for obj in frame.objects:
        if type(obj) is not GoalFrameObject:
            raise TypeError("GOAL_FRAME_OBJECT_REQUIRED")
        oid=_goal_frame_text(obj.object_id,"OBJECT_ID")
        _goal_frame_text(obj.semantic_type,"OBJECT_SEMANTIC_TYPE")
        _goal_frame_text(obj.scope,"OBJECT_SCOPE")
        _goal_frame_text(obj.target,"OBJECT_TARGET")
        if not isinstance(obj.role,str):
            raise ValueError("GOAL_FRAME_OBJECT_ROLE_INVALID")
        for field_name in ("primitives","dependencies","outputs","open_coordinates"):
            _goal_frame_sequence(getattr(obj,field_name),f"OBJECT_{field_name.upper()}")
        if oid in object_ids:
            raise ValueError("GOAL_FRAME_OBJECT_ID_DUPLICATE")
        object_ids.add(oid)

    claim_ids=set()
    for claim in frame.relation_claims:
        if type(claim) is not GoalRelationClaim:
            raise TypeError("GOAL_RELATION_CLAIM_REQUIRED")
        cid=_goal_frame_text(claim.claim_id,"RELATION_CLAIM_ID")
        _goal_frame_text(claim.relation_type,"RELATION_TYPE")
        participants=_goal_frame_sequence(claim.participants,"RELATION_PARTICIPANTS",nonempty=True)
        evidence=_goal_frame_sequence(claim.evidence,"RELATION_EVIDENCE",nonempty=True)
        if len(participants)<2 or len(set(participants))!=len(participants):
            raise ValueError("GOAL_RELATION_PARTICIPANTS_INVALID")
        if not set(participants)<=object_ids:
            raise ValueError("GOAL_RELATION_PARTICIPANT_UNDECLARED")
        if type(claim.directed) is not bool:
            raise ValueError("GOAL_RELATION_DIRECTION_FLAG_INVALID")
        if cid in claim_ids:
            raise ValueError("GOAL_RELATION_CLAIM_ID_DUPLICATE")
        claim_ids.add(cid)

    return slots,candidates_by_slot,tuple(structural_conflicts),tuple(node_by_id.values())


def _spine_status_for_slot(slot_id, nodes, node_by_id, node_slot, root_status, all_slot_ids):
    own=tuple({node.node_id:node for node in nodes if node.slot_id==slot_id}.values())
    if not own:
        return "NOT_REQUESTED",(),None
    if root_status!="CLOSED_RELATIVE":
        return "OPEN",tuple(node.node_id for node in own),"GOAL_SPINE_ROOT_NOT_RECOVERED"
    blocker=None
    for node in own:
        if not _admissible(node.candidate):
            blocker="GOAL_SPINE_NODE_NOT_ADMISSIBLE"
            break
        if node.parent_id==slot_id:
            continue
        if node.parent_id in all_slot_ids:
            blocker="GOAL_SPINE_CROSS_SLOT_PARENT"
            break
        if node.parent_id not in node_by_id:
            blocker="GOAL_SPINE_PARENT_MISSING"
            break
        if node_slot[node.parent_id]!=slot_id:
            blocker="GOAL_SPINE_CROSS_SLOT_PARENT"
            break
    if blocker:
        return "OPEN",tuple(node.node_id for node in own),blocker
    # Each node has one primary parent. A linear-time cycle check is sufficient
    # for rooted-tree topology; it does not prove fit, contribution, inheritance
    # or composition.
    parent={node.node_id:node.parent_id for node in own}
    state={}
    for start in parent:
        trail=[]
        current=start
        while current in parent and state.get(current,0)==0:
            state[current]=1
            trail.append(current)
            current=parent[current]
        if current in parent and state.get(current,0)==1:
            return "CONFLICT",tuple(node.node_id for node in own),"GOAL_SPINE_CYCLE"
        for node_id in trail:
            state[node_id]=2
    return "TOPOLOGY_CLOSED_RELATIVE",tuple(node.node_id for node in own),None


def _validate_receipt_status(receipt, expected_type, allowed, label):
    if receipt is None:
        return None
    if type(receipt) is not expected_type:
        raise TypeError(f"{label}_RECEIPT_REQUIRED")
    _goal_frame_text(receipt.receipt_id,f"{label}_RECEIPT_ID")
    if not isinstance(receipt.status,str) or receipt.status not in allowed:
        raise ValueError(f"{label}_RECEIPT_STATUS_INVALID")
    _goal_frame_sequence(receipt.evidence,f"{label}_RECEIPT_EVIDENCE",nonempty=True)
    if type(receipt.complete) is not bool:
        raise ValueError(f"{label}_RECEIPT_COMPLETE_BOOLEAN_REQUIRED")
    return receipt


def recover_goal_frame(frame:GoalFrame)->GoalFrameResult:
    """Recover each required root question independently and preserve separate spines.

    Root recovery is independent of optional relation/alignment analysis. The result
    never ranks roots or promotes child nodes into competing root candidates.
    """
    slots,candidates_by_slot,structural_conflicts,valid_nodes=_validate_goal_frame(frame)
    candidate_conflicts=tuple(x for x in structural_conflicts if x.startswith("GOAL_CANDIDATE_"))
    candidate_conflict_ids={x.split(":",1)[1] for x in candidate_conflicts}
    spine_conflicts=tuple(x for x in structural_conflicts if x.startswith("GOAL_SPINE_"))
    multi_slot=len(slots)>1
    slot_results=[]
    blockers=[]
    active_goals=[]
    focal_goals=[]
    nodes=tuple(valid_nodes)
    node_by_id={node.node_id:node for node in nodes}
    node_slot={node.node_id:node.slot_id for node in nodes}
    for slot_id,slot in slots.items():
        recovery=recover_goal(candidates_by_slot[slot_id],
                             expected_candidate_ids=slot.expected_candidate_ids)
        partition_open=(slot.partition_status=="PARTITION_OPEN"
                        or (multi_slot and not slot.separation_basis))
        slot_candidate_ids={candidate.candidate_id
                            for candidate in candidates_by_slot[slot_id]
                            if isinstance(candidate.candidate_id,str)}
        slot_identity_conflict=bool(slot_candidate_ids & candidate_conflict_ids)
        status=("CONFLICT" if recovery.status=="CONFLICT" or slot_identity_conflict else
                "OPEN" if partition_open else recovery.status)
        blocker=("GOAL_CANDIDATE_ID_OR_SLOT_CONFLICT" if slot_identity_conflict else
                 "GOAL_SLOT_PARTITION_OPEN" if slot.partition_status=="PARTITION_OPEN" else
                 "GOAL_SLOT_SEPARATION_BASIS_MISSING" if (multi_slot and not slot.separation_basis) else
                 recovery.blocker)
        spine_status,spine_ids,spine_blocker=_spine_status_for_slot(
            slot_id,nodes,node_by_id,node_slot,status,set(slots))
        if blocker: blockers.append(blocker)
        if spine_blocker: blockers.append(spine_blocker)
        slot_results.append(GoalSlotResult(slot_id,slot.required,slot.focal,status,
            "PARTITION_OPEN" if partition_open else "INDEPENDENT_SLOT",
            recovery,spine_status,slot,spine_ids,blocker or spine_blocker))
        if status=="CLOSED_RELATIVE" and recovery.active_goal is not None:
            active_goals.append(recovery.active_goal)
            if slot.focal:
                focal_goals.append(recovery.active_goal)

    required=[row for row in slot_results if row.required]
    if not required:
        goal_status="NOT_REQUESTED"
    elif any(row.status=="CONFLICT" for row in required):
        goal_status="CONFLICT"
    elif any(row.status!="CLOSED_RELATIVE" for row in required):
        goal_status="OPEN"
    else:
        goal_status="CLOSED_RELATIVE"
    if not frame.spine_nodes:
        hierarchy_status="NOT_REQUESTED"
    elif any(row.spine_status=="CONFLICT" for row in slot_results):
        hierarchy_status="CONFLICT"
    elif any(row.spine_status not in {"TOPOLOGY_CLOSED_RELATIVE","NOT_REQUESTED"}
             for row in slot_results):
        hierarchy_status="OPEN"
    else:
        hierarchy_status="TOPOLOGY_CLOSED_RELATIVE"
    if spine_conflicts:
        hierarchy_status="CONFLICT"

    blockers.extend(structural_conflicts)
    relationship_required=(frame.relationship_required or
                           frame.relationship_required_for_alignment)
    rel=frame.relationship_receipt
    if rel is None:
        relationship_status="OPEN" if relationship_required else "NOT_REQUESTED"
        if relationship_required: blockers.append("GOAL_RELATIONSHIP_RECEIPT_REQUIRED")
    else:
        _validate_receipt_status(rel,GoalRelationshipReceipt,GOAL_RELATIONSHIP_STATUSES,"GOAL_RELATIONSHIP")
        _goal_frame_text(rel.provider_id,"RELATIONSHIP_PROVIDER_ID")
        _goal_frame_sequence(rel.coverage_basis,"RELATIONSHIP_COVERAGE_BASIS")
        _goal_frame_sequence(rel.finding_ids,"RELATIONSHIP_FINDING_IDS")
        if rel.status=="CLOSED_RELATIVE" and (not rel.complete or not rel.coverage_basis):
            relationship_status="OPEN"
            blockers.append("GOAL_RELATIONSHIP_CLOSURE_WITNESS_INCOMPLETE")
        else:
            relationship_status=rel.status

    alignment_is_required=(frame.alignment_required or
                           frame.relationship_required_for_alignment)
    align=frame.alignment_receipt
    if align is None:
        alignment_status="OPEN" if alignment_is_required else "NOT_REQUESTED"
        if alignment_is_required: blockers.append("GOAL_ALIGNMENT_RECEIPT_REQUIRED")
    else:
        _validate_receipt_status(align,GoalAlignmentReceipt,GOAL_ALIGNMENT_STATUSES,"GOAL_ALIGNMENT")
        _goal_frame_sequence(align.basis,"ALIGNMENT_BASIS",
                             nonempty=(align.status=="CLOSED_RELATIVE"))
        if align.status=="CLOSED_RELATIVE" and (not align.complete or not align.basis):
            alignment_status="OPEN"
            blockers.append("GOAL_ALIGNMENT_CLOSURE_WITNESS_INCOMPLETE")
        else:
            alignment_status=align.status
    if frame.relationship_required_for_alignment and relationship_status!="CLOSED_RELATIVE":
        alignment_status=("CONFLICT" if relationship_status=="CONFLICT" else
                          "EXTERNAL_BLOCK" if relationship_status=="EXTERNAL_BLOCK" else "OPEN")
        blockers.append("GOAL_RELATIONSHIP_PREREQUISITE_OPEN")

    active_goals=tuple(active_goals)
    focal_goals=tuple(focal_goals)
    declared_focal_count=sum(1 for slot in slots.values() if slot.focal)
    active_goal=focal_goals[0] if declared_focal_count==1 and len(focal_goals)==1 else None
    dependency_assessment=None
    typed_pairs=set()
    if frame.dependency_inventory is not None:
        dependency_assessment=assess_goal_dependencies(frame.dependency_inventory)
        root_ids={r.root_id for r in dependency_assessment.roots}
        if (dependency_assessment.basis!=goal_dependency_basis(frame.frame_id,frame.version)
                or not {s.slot_id for s in required}<=root_ids or not root_ids<=set(slots)):
            raise ValueError("GOAL_DEPENDENCY_SCOPE_MISMATCH")
        typed_pairs={(e.consumer,e.prerequisite) for e in frame.dependency_inventory.edges}
    dependency_warnings=tuple(sorted({(obj.object_id,target) for obj in frame.objects
                                     for target in obj.dependencies
                                     if (obj.object_id,target) not in typed_pairs}))
    return GoalFrameResult(frame.frame_id,frame.version,goal_status,relationship_status,alignment_status,
        hierarchy_status,tuple(slot_results),tuple(frame.spine_nodes),active_goals,focal_goals,active_goal,
        tuple(frame.objects),tuple(frame.relation_claims),rel,align,
        "NOT_REQUESTED",(),(),tuple(dict.fromkeys(blockers)),dependency_assessment,dependency_warnings)


def recover_goal_frame_configured(
    frame:GoalFrame,
    mt_receipt:GoalMTReceipt|None,
)->GoalFrameResult:
    """Configured GoalFrame boundary; preserve the existing robust-MT prerequisite."""
    if not isinstance(frame,GoalFrame):
        raise TypeError("GOAL_FRAME_REQUIRED")
    if not _valid_mt_preflight(mt_receipt):
        return GoalFrameResult(
            frame.frame_id,frame.version,"OPEN","NOT_EVALUATED","NOT_EVALUATED",
            "NOT_EVALUATED",(),(),(),(),None,(),(),None,None,
            "NOT_EVALUATED",(),(),("MT_PREREQUISITE_REQUIRED",))
    result=recover_goal_frame(frame)
    mt_status=str(mt_receipt.status).upper()
    mt_evidence=(f"MT_PREFLIGHT:{mt_status}",
                 *tuple(x for x in mt_receipt.evidence if isinstance(x,str) and x.strip()))
    return replace(result,mt_status=mt_status,
                   mt_evidence=tuple(dict.fromkeys(mt_evidence)),
                   mt_open_objects=tuple(mt_receipt.open_objects))


def to_multiobject_frozen_objects(frame:GoalFrame):
    """Adapt declared relation objects without inventing, merging or renaming them."""
    _validate_goal_frame(frame)
    if len(frame.objects)<3:
        raise ValueError("GOAL_MULTI_OBJECT_REQUIRES_THREE_DISTINCT_OBJECTS")
    from Tools.multiobject import FrozenObject
    return tuple(FrozenObject(obj.object_id,obj.semantic_type,obj.scope,obj.target,
        tuple(obj.primitives),tuple(obj.dependencies),obj.role,tuple(obj.outputs),
        tuple(obj.open_coordinates)) for obj in frame.objects)

# Dependency recovery is distinct from goal identity and execution sequencing.
@dataclass(frozen=True)
class GoalDependencyNode:
    node_id:str
    state:str="UNKNOWN"  # SATISFIED, UNSATISFIED, UNKNOWN
    evidence:tuple[str,...]=()

@dataclass(frozen=True)
class GoalDependencyEdge:
    consumer:str
    prerequisite:str
    kind:str
    evidence:tuple[str,...]
    applicability:str="REQUIRED"  # REQUIRED, OPTIONAL, INACTIVE, UNKNOWN

@dataclass(frozen=True)
class GoalDependencyInventory:
    basis:str
    roots:tuple[str,...]
    nodes:tuple[GoalDependencyNode,...]
    edges:tuple[GoalDependencyEdge,...]
    covered_roots:tuple[str,...]=()
    coverage_evidence:tuple[str,...]=()

@dataclass(frozen=True)
class GoalDependencyRootResult:
    root_id:str
    knowledge_status:str
    readiness_status:str
    paths:tuple[tuple[str,...],...]
    missing:tuple[str,...]
    cyclic:tuple[tuple[str,...],...]
    unknown_applicability:tuple[tuple[str,str],...]
    unsatisfied:tuple[str,...]
    unknown_state:tuple[str,...]
    missing_paths:tuple[tuple[str,...],...]=()

@dataclass(frozen=True)
class GoalDependencyResult:
    basis:str
    roots:tuple[GoalDependencyRootResult,...]
    inventory:GoalDependencyInventory


def assess_goal_dependencies(inventory:GoalDependencyInventory)->GoalDependencyResult:
    """Assess a host-admitted finite graph, not semantic discovery or scheduling."""
    from collections import deque
    if type(inventory) is not GoalDependencyInventory:
        raise TypeError("GOAL_DEPENDENCY_INVENTORY_REQUIRED")
    _goal_frame_text(inventory.basis,"DEPENDENCY_BASIS")
    roots=_goal_frame_sequence(inventory.roots,"DEPENDENCY_ROOTS",nonempty=True)
    covered=_goal_frame_sequence(inventory.covered_roots,"COVERED_ROOTS")
    coverage=_goal_frame_sequence(inventory.coverage_evidence,"COVERAGE_EVIDENCE")
    if len(set(roots))!=len(roots) or len(set(covered))!=len(covered) or not set(covered)<=set(roots) or (covered and not coverage):
        raise ValueError("GOAL_DEPENDENCY_COVERAGE_INVALID")
    if type(inventory.nodes) is not tuple or type(inventory.edges) is not tuple:
        raise TypeError("GOAL_DEPENDENCY_IMMUTABLE_INVENTORY_REQUIRED")
    nodes={}
    for node in inventory.nodes:
        if type(node) is not GoalDependencyNode:
            raise TypeError("GOAL_DEPENDENCY_NODE_REQUIRED")
        nid=_goal_frame_text(node.node_id,"DEPENDENCY_NODE_ID")
        _goal_frame_sequence(node.evidence,"DEPENDENCY_NODE_EVIDENCE",nonempty=node.state!="UNKNOWN")
        if node.state not in ("SATISFIED","UNSATISFIED","UNKNOWN") or nid in nodes:
            raise ValueError("GOAL_DEPENDENCY_NODE_INVALID")
        nodes[nid]=node
    adjacency={node:[] for node in nodes}
    seen=set()
    for edge in inventory.edges:
        if type(edge) is not GoalDependencyEdge:
            raise TypeError("GOAL_DEPENDENCY_EDGE_REQUIRED")
        for value in (edge.consumer,edge.prerequisite,edge.kind):
            _goal_frame_text(value,"DEPENDENCY_EDGE_FIELD")
        _goal_frame_sequence(edge.evidence,"DEPENDENCY_EDGE_EVIDENCE",nonempty=True)
        key=(edge.consumer,edge.prerequisite,edge.kind)
        if key in seen or edge.consumer not in nodes or edge.applicability not in ("REQUIRED","OPTIONAL","INACTIVE","UNKNOWN"):
            raise ValueError("GOAL_DEPENDENCY_EDGE_INVALID")
        seen.add(key)
        adjacency[edge.consumer].append(edge)
    if not set(roots)<=nodes.keys():
        raise ValueError("GOAL_DEPENDENCY_ROOT_UNDECLARED")
    results=[]
    for root in roots:
        paths={root:(root,)}
        queue=deque([root]); missing=set(); missing_paths=set(); uncertain=set(); required={}
        while queue:
            consumer=queue.popleft()
            required[consumer]=set()
            for edge in sorted(adjacency[consumer],key=lambda e:(e.prerequisite,e.kind)):
                target=edge.prerequisite
                if edge.applicability=="UNKNOWN":
                    uncertain.add((consumer,target)); continue
                if edge.applicability!="REQUIRED":
                    continue
                if target not in nodes:
                    missing.add(target); missing_paths.add(paths[consumer]+(target,)); continue
                required[consumer].add(target)
                if target not in paths:
                    paths[target]=paths[consumer]+(target,); queue.append(target)
        cycles=_dependency_cycles(required)
        prereqs=set(paths)-{root}
        unsatisfied=tuple(sorted(x for x in prereqs if nodes[x].state=="UNSATISFIED"))
        unknown=tuple(sorted(x for x in prereqs if nodes[x].state=="UNKNOWN"))
        knowledge=("CONFLICT" if cycles else "OPEN" if missing or uncertain or root not in covered else "CLOSED_RELATIVE")
        ready=("BLOCKED" if cycles or unsatisfied else "OPEN" if knowledge!="CLOSED_RELATIVE" or unknown else "READY_RELATIVE")
        results.append(GoalDependencyRootResult(root,knowledge,ready,tuple(paths[x] for x in sorted(prereqs)),tuple(sorted(missing)),tuple(sorted(cycles)),tuple(sorted(uncertain)),unsatisfied,unknown,tuple(sorted(missing_paths))))
    return GoalDependencyResult(inventory.basis,tuple(results),inventory)


def goal_dependency_basis(frame_id:str,version:str)->str:
    """Unambiguous binding to a declared frame identity and version."""
    import json
    return json.dumps([_goal_frame_text(frame_id,"ID"),_goal_frame_text(version,"VERSION")],separators=(",",":"))


def _dependency_cycles(graph):
    """Return deterministic cyclic SCCs of the validated closed graph."""
    from Core.core import cyclic_components
    return cyclic_components(graph)


def _dependency_summary(report,field,*,roots=None,warnings=(),goal_status=None):
    if report is None:
        return "OPEN" if warnings else "NOT_EVALUATED"
    rows=tuple(r for r in report.roots if roots is None or r.root_id in roots)
    if not rows:
        return "NOT_REQUESTED"
    statuses={getattr(r,field) for r in rows}
    if field=="knowledge_status":
        return "CONFLICT" if "CONFLICT" in statuses else "OPEN" if warnings or "OPEN" in statuses else "CLOSED_RELATIVE"
    return "BLOCKED" if "BLOCKED" in statuses else "OPEN" if warnings or "OPEN" in statuses or goal_status!="CLOSED_RELATIVE" else "READY_RELATIVE"


# Goal-relative audits: declarations are not independently verified semantic facts.
def _audit_ids(values, label, *, nonempty=False):
    if not isinstance(values, (tuple, list)) or (nonempty and not values):
        raise ValueError(label)
    if any(not isinstance(x, str) or not x.strip() for x in values) or len(set(values)) != len(values):
        raise ValueError(label)
    return tuple(values)


def audit_goal_change(*, before, after, authorized_changes=()):
    """Compare exact goal coordinates; evidence of authority is caller-admitted."""
    from collections.abc import Mapping
    fields = ('X', 'T', 'I', 'Sigma')
    for g in (before, after):
        if type(g) is not GoalObject or any(not isinstance(getattr(g,k), str) or not getattr(g,k).strip() for k in fields):
            raise ValueError('GOAL_CHANGE_INVALID_OBJECT')
    if authorized_changes == ():
        authorized_changes = {}
    if not isinstance(authorized_changes, Mapping) or any(k not in fields or not isinstance(v,str) or not v.strip() for k,v in authorized_changes.items()):
        raise ValueError('GOAL_CHANGE_INVALID_AUTHORITY')
    changed = tuple(k for k in fields if getattr(before,k) != getattr(after,k))
    unapproved = tuple(k for k in changed if k not in authorized_changes)
    return {'status': 'DRIFT' if unapproved else 'AUTHORIZED_CHANGE_RELATIVE' if changed else 'UNCHANGED',
            'changes': tuple((k,getattr(before,k),getattr(after,k)) for k in changed),
            'unapproved': unapproved, 'authority': tuple((k,authorized_changes[k]) for k in changed if k in authorized_changes),
            'semantic_equivalence': 'OPEN' if changed else 'EXACT_IDENTITY'}


def audit_goal_trace(*, outcomes, work, links):
    """Audit declared work-to-outcome incidence; indirect work needs a declared link."""
    outcomes = _audit_ids(outcomes,'GOAL_TRACE_OUTCOMES',nonempty=True)
    work = _audit_ids(work,'GOAL_TRACE_WORK')
    if not isinstance(links,(tuple,list)):
        raise ValueError('GOAL_TRACE_LINKS')
    os, ws = set(outcomes),set(work)
    by_outcome = {o: [] for o in outcomes}; covered = set(); seen = set()
    for row in links:
        if not isinstance(row,(tuple,list)) or len(row)!=3:
            raise ValueError('GOAL_TRACE_LINK')
        w,o,e = row
        if not isinstance(w,str) or not isinstance(o,str) or w not in ws or o not in os or not isinstance(e,str) or not e.strip() or (w,o) in seen:
            raise ValueError('GOAL_TRACE_LINK')
        seen.add((w,o)); by_outcome[o].append((w,e)); covered.add(w)
    missing = tuple(o for o in outcomes if not by_outcome[o]); unlinked = tuple(w for w in work if w not in covered)
    return {'status':'GAP' if missing or unlinked else 'COVERED_IN_DECLARATIONS',
            'missing_outcomes':missing, 'unlinked_work':unlinked,
            'outcome_links':{o:tuple(v) for o,v in by_outcome.items()}, 'sufficiency':'OPEN'}


def audit_goal_evidence(*, basis, outcomes, witnesses):
    """Classify already admitted positive/negative evidence on one outcome basis."""
    _goal_frame_text(basis,'EVIDENCE_BASIS')
    outcomes = _audit_ids(outcomes,'GOAL_EVIDENCE_OUTCOMES',nonempty=True)
    if not isinstance(witnesses,(tuple,list)):
        raise ValueError('GOAL_EVIDENCE_WITNESSES')
    rows = {o: {'PASS':[], 'FAIL':[], 'stale':[]} for o in outcomes}; seen=set()
    for row in witnesses:
        if not isinstance(row,(tuple,list)) or len(row)!=5:
            raise ValueError('GOAL_EVIDENCE_WITNESS')
        ident,o,b,v,e = row
        if any(not isinstance(x,str) or not x.strip() for x in row) or o not in rows or v not in ('PASS','FAIL') or ident in seen:
            raise ValueError('GOAL_EVIDENCE_WITNESS')
        seen.add(ident); rows[o][v if b==basis else 'stale'].append((ident,b,v,e))
    states={o:'CONFLICT' if r['PASS'] and r['FAIL'] else 'FAIL' if r['FAIL'] else 'PASS_RELATIVE' if r['PASS'] else 'OPEN' for o,r in rows.items()}
    values=set(states.values())
    return {'status':'CONFLICT' if 'CONFLICT' in values else 'FAIL' if 'FAIL' in values else 'OPEN' if 'OPEN' in values else 'PASS_RELATIVE',
            'basis':basis,'outcomes':states,'evidence':rows,'independent_verification':'OPEN'}


def audit_goal_portfolio(*, goal_ids, relations):
    """Expose declared conflicts and unreviewed unordered pairs; no priority inference."""
    from itertools import combinations
    ids = _audit_ids(goal_ids,'GOAL_PORTFOLIO_IDS',nonempty=True)
    if not isinstance(relations,(tuple,list)):
        raise ValueError('GOAL_PORTFOLIO_RELATIONS')
    pairs = tuple(combinations(ids,2)); positions={g:i for i,g in enumerate(ids)}; rows={}
    for row in relations:
        if not isinstance(row,(tuple,list)) or len(row)!=4:
            raise ValueError('GOAL_PORTFOLIO_RELATION')
        a,b,status,e = row
        if any(not isinstance(x,str) or not x.strip() for x in row) or a not in positions or b not in positions or a==b or status not in ('COMPATIBLE','CONFLICT','OPEN'):
            raise ValueError('GOAL_PORTFOLIO_RELATION')
        pair=tuple(sorted((a,b),key=positions.__getitem__))
        if pair in rows:
            raise ValueError('GOAL_PORTFOLIO_DUPLICATE_PAIR')
        rows[pair]=(status,e)
    missing=tuple(p for p in pairs if p not in rows); conflicts=tuple(p for p in pairs if rows.get(p,('',))[0]=='CONFLICT'); unresolved=tuple(p for p in pairs if rows.get(p,('',))[0]=='OPEN')
    return {'status':'CONFLICT' if conflicts else 'OPEN' if missing or unresolved else 'PAIRWISE_REVIEWED_RELATIVE',
            'missing_pairs':missing,'conflicting_pairs':conflicts,'unresolved_pairs':unresolved,
            'relations':tuple((p,*rows[p]) for p in pairs if p in rows),'joint_sufficiency':'OPEN'}


def _fallback_question(gap):
    from Core.semantic import Hypothesis, QuestionProbe
    if 'MISSING' in gap.reason.upper():
        hypotheses = (
            Hypothesis('source-available', gap.id, 'The missing source can be provided',
                       'SOURCE_RECOVERABLE', ()),
            Hypothesis('source-unavailable', gap.id, 'The missing source cannot be provided',
                       'SOURCE_UNAVAILABLE', ()),
        )
        question = QuestionProbe(
            'source-availability', gap.id,
            'Can you provide the missing source ' + gap.source + '?',
            (('source-available', 'YES'), ('source-unavailable', 'NO')), (), 0.1)
    else:
        hypotheses = (
            Hypothesis('scope-complete', gap.id, 'The supplied material is the complete intended scope',
                       'SCOPE_CONFIRMED', ()),
            Hypothesis('more-material', gap.id, 'Additional material exists and may change the interpretation',
                       'SOURCE_INCOMPLETE', ()),
        )
        question = QuestionProbe(
            'scope-completeness', gap.id,
            'Is the supplied material the complete intended scope for ' + gap.source + '?',
            (('scope-complete', 'YES'), ('more-material', 'NO')), (), 0.1)
    return hypotheses, (question,)


def _analyze_missing_information(admission):
    """Use finite candidate elimination, PD sensitivity and minimax question selection."""
    from collections import Counter
    from fractions import Fraction
    from Tools import pd, show_me_the_math as math
    from Tools.question import Candidate, select
    from Core.semantic import QuestionProbe, Review

    blocking = tuple(g for g in admission['gaps'] if g.route != 'CONTINUE')
    if not blocking:
        return {'status': 'NOT_NEEDED', 'candidate_sets': (), 'question_analysis': (),
                'clarifying_questions': (), 'selection': {'selected': ()}}
    groups = []
    inference_blockers = {'INVALID_INFERENCE_COLLECTIONS', 'INVALID_OBSERVATION',
                          'INVALID_HYPOTHESIS', 'INVALID_QUESTION_PROBE'}
    inference_usable = not (set(admission['issues']) & inference_blockers)
    source_ids = {row[0] for row in admission['source_inventory']}
    for gap in blocking:
        for review in admission['reviews']:
            if (type(review) is not Review or not inference_usable
                    or review.basis != admission['basis']
                    or type(review.reviewed_sources) is not tuple
                    or set(review.reviewed_sources) != source_ids):
                continue
            hypotheses = tuple(h for h in review.hypotheses if h.gap_id == gap.id)
            questions = tuple(q for q in review.questions if q.gap_id == gap.id)
            if not hypotheses:
                continue
            observations = {o.id: o.value for o in review.observations}
            inference = math.infer_finite(
                hypotheses, observations,
                lambda candidate, key: dict(candidate.predictions).get(key),
                identity=lambda candidate: candidate.id)
            remaining = inference['remaining']
            if not remaining:
                groups.append({'gap': gap, 'reviewer': review.reviewer, 'inference': inference,
                               'hypotheses': (), 'questions': (), 'pd': None, 'math': None})
                continue
            if not questions:
                effects = tuple(dict.fromkeys(h.effect for h in remaining))
                if len(effects) > 1:
                    baseline = effects[0]
                    answers = tuple((h.id, 'NO' if h.effect == baseline else 'YES') for h in remaining)
                    questions = (QuestionProbe(
                        'goal-effect-discriminator', gap.id,
                        'Would resolving this uncertainty change the governing outcome or a protected constraint?',
                        answers, (), 0.15),)
            if not questions:
                hypotheses, questions = _fallback_question(gap)
                inference = math.infer_finite(hypotheses, {}, lambda candidate, key: None,
                                              identity=lambda candidate: candidate.id)
                remaining = inference['remaining']
            groups.append({'gap': gap, 'reviewer': review.reviewer, 'inference': inference,
                           'hypotheses': tuple(remaining), 'questions': questions,
                           'pd': None, 'math': None})
    represented = {group['gap'].id for group in groups if group['hypotheses'] and group['questions']}
    for gap in blocking:
        if gap.id not in represented:
            hypotheses, questions = _fallback_question(gap)
            inference = math.infer_finite(hypotheses, {}, lambda candidate, key: None,
                                          identity=lambda candidate: candidate.id)
            groups.append({'gap': gap, 'reviewer': 'source-coverage', 'inference': inference,
                           'hypotheses': hypotheses, 'questions': questions,
                           'pd': None, 'math': None})

    candidate_rows = []
    analyses = []
    for group_index, group in enumerate(groups):
        cases = group['hypotheses']
        questions = group['questions']
        if not cases or not questions:
            analyses.append({'gap_id': group['gap'].id, 'reviewer': group['reviewer'],
                             'inference': group['inference'], 'status': 'NO_CONSISTENT_HYPOTHESIS'})
            continue
        codes = {'NO': 0, 'YES': 1, 'UNKNOWN': 2}
        answer_maps = {q.id: dict(q.answers) for q in questions}
        representation = lambda hypothesis: tuple(
            codes[answer_maps[q.id].get(hypothesis.id, 'UNKNOWN')] for q in questions)
        pd_result = pd.run_pd(
            cases, rho=lambda hypothesis: hypothesis.effect, approx=lambda left, right: left == right,
            representations={'clarifying_questions': representation})
        minimal_sets = ()
        sensitive = set()
        if pd_result['status'] == 'RELATIVE_CLOSE':
            minimal_sets = pd_result['result']['minimal_sensitive']['clarifying_questions']
            sensitive = {index for support in minimal_sets for index in support}
        candidate_ids = tuple((index,) for index in range(len(cases)))
        best_query = None
        if sensitive:
            best_query = math.minimax_query(
                candidate_ids, tuple(sorted(sensitive)),
                lambda candidate, query: codes[answer_maps[questions[query].id].get(cases[candidate[0]].id, 'UNKNOWN')])
        scored = []
        # The guard above establishes a nonempty hypothesis population.
        population = len(cases)
        for index, question in enumerate(questions):
            buckets = Counter(codes[answer_maps[question.id].get(case.id, 'UNKNOWN')] for case in cases)
            worst = max(buckets.values(), default=population)
            known = population - buckets.get(2, 0)
            split = Fraction(population - worst, population)
            coverage = Fraction(known, population)
            effect_count = len({case.effect for case in cases})
            effect_impact = Fraction(max(0, effect_count - 1), max(1, population - 1))
            is_sensitive = index in sensitive
            benefits = (Fraction(int(is_sensitive), 1), split, coverage, effect_impact)
            burdens = (Fraction(str(question.burden)), Fraction(0))
            identity = f"{group_index}:{question.id}"
            candidate_rows.append(Candidate(identity, question.text, benefits, burdens,
                                             (group['gap'].id, group['reviewer']),
                                             blocked=not is_sensitive))
            scored.append({'id': identity, 'question_id': question.id, 'gap_id': group['gap'].id,
                           'reviewer': group['reviewer'], 'text': question.text, 'yes_no': True,
                           'pd_sensitive': is_sensitive, 'pd_minimal_sets': minimal_sets,
                           'math_worst_bucket': worst, 'information_gain': split,
                           'known_answer_coverage': coverage, 'effect_impact': effect_impact,
                           'burden': question.burden, 'inference_status': group['inference']['status'],
                           'candidate_values': tuple((case.id, case.value, case.effect) for case in cases),
                           'math_best_question': (questions[best_query[0]].id if best_query else None)})
        group['pd'] = pd_result
        group['math'] = {'best_query': best_query,
                         'candidate_count': len(cases),
                         'question_count': len(questions)}
        analyses.append({'gap_id': group['gap'].id, 'reviewer': group['reviewer'],
                         'inference': group['inference'], 'pd': pd_result,
                         'math': group['math'], 'questions': tuple(scored)})
    selection = select(candidate_rows) if candidate_rows else {'status': 'OPEN', 'selected': (), 'frontier': (), 'pending': (), 'worth': None}
    selected = set(selection['selected'])
    flattened = [row for analysis in analyses for row in analysis.get('questions', ())]
    flattened.sort(key=lambda row: (
        not (row['id'] in selected), not row['pd_sensitive'],
        -row['information_gain'], -row['known_answer_coverage'],
        row['burden'], row['text']))
    deduplicated = []
    seen = {}
    for row in flattened:
        key = (row['gap_id'], row['text'])
        if key in seen:
            existing = deduplicated[seen[key]]
            existing['reviewers'] = tuple(sorted(set(existing['reviewers']) | {row['reviewer']}))
            existing['pd_sensitive'] = existing['pd_sensitive'] or row['pd_sensitive']
            existing['selected'] = existing['selected'] or row['id'] in selected
        else:
            row = dict(row)
            row['reviewers'] = (row['reviewer'],)
            row['selected'] = row['id'] in selected
            seen[key] = len(deduplicated)
            deduplicated.append(row)
    clarifying = tuple(deduplicated[:5])
    return {'status': 'OPEN', 'candidate_sets': tuple(analyses),
            'question_analysis': tuple(deduplicated),
            'clarifying_questions': clarifying, 'selection': selection}


def recover_goal_grounded(sources, reviews, *, mt_receipt=None, configured=False):
    """Recover the best-supported provisional goal and rank material clarifications."""
    from Core.semantic import audit
    admission = audit(sources, reviews)
    missing_information = _analyze_missing_information(admission)
    clarifying_questions = missing_information['clarifying_questions']
    question = clarifying_questions[0]['text'] if clarifying_questions else None

    provisional = None
    blocking_review_issues = {
        'INVALID_OR_STALE_REVIEW', 'SOURCE_REVIEW_COVERAGE_OPEN', 'INVALID_REVIEW_COLLECTIONS',
        'MISSING_PROPOSAL', 'INVALID_CLAIM_OR_SPAN', 'NO_ACTUAL_OUTCOME',
        'SECOND_SOURCE_REVIEW_REQUIRED', 'INTERPRETATIONS_NOT_RECONCILED',
        'INVALID_GAP', 'INVALID_INFERENCE_COLLECTIONS', 'INVALID_OBSERVATION',
        'INVALID_HYPOTHESIS', 'INVALID_QUESTION_PROBE',
    }
    if (len(admission['proposal']) == 4 and not (set(admission['issues']) & blocking_review_issues)
            and any(role == 'OUTCOME' for role, _ in admission['claims'].values())):
        goal_object = GoalObject(*admission['proposal'])
        candidate = GoalCandidate('provisional', goal_object,
            tuple(value for role, value in admission['claims'].values() if role == 'CONSTRAINT'),
            (admission['basis'],), True, True, True)
        formal = recover_goal((candidate,))
        provisional = {'status': 'PROVISIONAL_RELATIVE', 'goal': goal_object,
                       'formal_recovery': formal, 'basis': admission['basis'],
                       'unresolved_gaps': tuple(g.id for g in admission['gaps'] if g.route != 'CONTINUE')}

    recovery = None
    if admission['status'] == 'READY_RELATIVE':
        if provisional is None:
            raise ValueError('READY_GOAL_WITHOUT_PROVISIONAL_CANDIDATE')
        candidate = GoalCandidate('reconciled', provisional['goal'],
            tuple(value for role, value in admission['claims'].values() if role == 'CONSTRAINT'),
            (admission['basis'],), True, True, True)
        recovery = recover_goal_configured((candidate,), mt_receipt) if configured else recover_goal((candidate,))
    next_action = admission['next_action'] if recovery is None else (
        'CONTINUE' if recovery.status == 'CLOSED_RELATIVE' else 'REVIEW')
    return {'status': recovery.status if recovery else 'OPEN', 'recovery': recovery,
            'provisional_recovery': provisional if recovery is None or recovery.status != 'CLOSED_RELATIVE' else None,
            'admission': admission, 'next_action': next_action, 'question': question,
            'clarifying_questions': tuple(row['text'] for row in clarifying_questions),
            'missing_information': missing_information}


def _recover_goal_task(sources, *, primary_review, independent_review, retrieve=None,
                      max_recovery_rounds=2, mt_receipt=None, configured=False, context_provider=None):
    """Review all available context first, then recover or ask when a source gap remains.

    For a continuation, an optional context_provider(sources) returns additional
    relevant source records before either review, not another goal or a plan.
    Both independent reviewers receive the same source snapshot, including explicit
    missing-source records. A retrieval callback receives (sources, recoverable_gaps)
    and may add or enrich sources but cannot remove or narrow an original source.
    If no retrieval provider is bound, retrieval makes no progress, or its finite rounds end,
    return a focused ASK action while retaining the best-supported provisional goal.
    """
    from Core.semantic import source_basis
    if (not callable(primary_review) or not callable(independent_review)
            or primary_review is independent_review or (retrieve is not None and not callable(retrieve))
            or type(max_recovery_rounds) is not int or max_recovery_rounds < 0):
        raise ValueError('DISTINCT_REVIEW_CALLBACKS_AND_FINITE_RECOVERY_REQUIRED')
    sources, attempts, rounds = tuple(sources), [], 0
    source_basis(sources)
    # For a continuation, a host may recover project history, prior decisions,
    # observed progress and capability records before either semantic review.
    # Never silently replace a current source with a historical one.
    if context_provider is not None:
        if not callable(context_provider):
            raise ValueError('INVALID_CONTEXT_PROVIDER')
        merged = {s.id: s for s in sources}
        additional = tuple(context_provider(sources))
        if additional:
            source_basis(additional)
        for source in additional:
            if source.id in merged and merged[source.id] != source:
                raise ValueError('CONTEXT_SOURCE_CONFLICT')
            merged[source.id] = source
        sources = tuple(merged.values())
        source_basis(sources)
    while True:
        reviews = (primary_review(sources), independent_review(sources))
        result = recover_goal_grounded(sources, reviews, mt_receipt=mt_receipt, configured=configured)
        if result['next_action'] != 'RECOVER':
            return {**result, 'sources': sources, 'retrieval_attempts': tuple(attempts)}
        if retrieve is None or rounds >= max_recovery_rounds:
            question = result['question']
            # If a review omitted candidate alternatives, preserve a transparent
            # source-completeness question rather than inventing missing content.
            if question is None:
                gap = next((g for g in result['admission']['gaps'] if g.route != 'CONTINUE'), None)
                question = None if gap is None else (
                    'Can you provide the missing source ' + gap.source + '?'
                    if 'MISSING' in gap.reason.upper()
                    else 'Is the supplied material the complete intended scope for ' + gap.source + '?')
            return {**result, 'next_action': 'ASK', 'question': question,
                    'sources': sources, 'retrieval_attempts': tuple(attempts)}
        gaps = tuple(g for g in result['admission']['gaps'] if g.route == 'RECOVER')
        new_sources = tuple(retrieve(sources, gaps))
        old_basis, new_basis = source_basis(sources), source_basis(new_sources)
        before = {s.id: s.scope for s in sources}
        after = {s.id: s.scope for s in new_sources}
        if any(after.get(key) != value for key, value in before.items()):
            raise ValueError('RETRIEVAL_CHANGED_SOURCE_SCOPE')
        current = {s.id: s for s in new_sources}
        if any(s.observed_coverage() == 'COMPLETE' and
               (current[s.id].text != s.text or current[s.id].observed_coverage() != 'COMPLETE')
               for s in sources):
            raise ValueError('RETRIEVAL_CHANGED_COMPLETE_SOURCE')
        attempts.append((old_basis, new_basis, tuple(g.id for g in gaps)))
        rounds += 1
        if old_basis == new_basis:
            return {**result, 'next_action': 'ASK', 'question': result['question'],
                    'sources': sources, 'retrieval_attempts': tuple(attempts)}
        sources = new_sources



# Relevant-file resolution is a distinct output of conversational Goal recovery.
@dataclass(frozen=True)
class GoalFileNeed:
    id: str
    description: str
    role: str  # TARGET, EVIDENCE, CONTEXT
    required: bool = True


@dataclass(frozen=True)
class GoalFileMatch:
    need_id: str
    file_id: str
    location: str
    disposition: str  # MATCH, RELATED, REJECTED, UNKNOWN
    evidence: str
    version: str = ""
    readable: bool | None = None


@dataclass(frozen=True)
class GoalFileInventory:
    needs: tuple[GoalFileNeed, ...]
    candidates: tuple[GoalFileMatch, ...]
    searched: tuple[str, ...]
    scope: str
    coverage: str  # COMPLETE_RELATIVE or OPEN



@dataclass(frozen=True)
class GoalReferentNeed:
    id: str
    description: str
    object_type: str  # Open vocabulary: FILE, PERSON, REPOSITORY, CONCEPT, etc.
    role: str  # TARGET, EVIDENCE, CONTEXT, RESOURCE, CONSTRAINT, INSTRUMENT
    required: bool = True


@dataclass(frozen=True)
class GoalReferentMatch:
    need_id: str
    object_id: str
    object_type: str
    locator: str  # Exact path, URL, record ID, defining source, or other resolvable reference.
    disposition: str  # MATCH, RELATED, REJECTED, UNKNOWN
    evidence: str
    version: str = ""
    accessible: bool | None = None


@dataclass(frozen=True)
class GoalReferentInventory:
    needs: tuple[GoalReferentNeed, ...]
    candidates: tuple[GoalReferentMatch, ...]
    searched: tuple[str, ...]
    scope: str
    coverage: str  # COMPLETE_RELATIVE or OPEN


def assess_goal_objects(inventory: GoalReferentInventory):
    """Resolve material referents independently of goal identity and execution.

    Host judgments and retrieval evidence are declarations, not native proof.
    Each need names one identity; enumerate members for required collections.
    Object types use an open vocabulary rather than a closed domain taxonomy.
    """
    def nonblank(s):
        return isinstance(s, str) and bool(s.strip())
    if (type(inventory) is not GoalReferentInventory or not nonblank(inventory.scope)
            or inventory.coverage not in {"COMPLETE_RELATIVE", "OPEN"}
            or type(inventory.needs) is not tuple or type(inventory.candidates) is not tuple
            or not _text_sequence(inventory.searched)):
        raise ValueError("INVALID_GOAL_OBJECT_INVENTORY")
    needs = {}
    for need in inventory.needs:
        if (type(need) is not GoalReferentNeed or not nonblank(need.id)
                or need.id in needs or not nonblank(need.description)
                or not nonblank(need.object_type)
                or need.role not in {"TARGET", "EVIDENCE", "CONTEXT", "RESOURCE", "CONSTRAINT", "INSTRUMENT"}
                or type(need.required) is not bool):
            raise ValueError("INVALID_GOAL_OBJECT_NEED")
        needs[need.id] = need
    grouped = {key: [] for key in needs}
    seen = set()
    for row in inventory.candidates:
        if (type(row) is not GoalReferentMatch or not nonblank(row.need_id)
                or row.need_id not in needs
                or not all(nonblank(x) for x in (row.object_id, row.object_type, row.locator, row.evidence))
                or row.disposition not in {"MATCH", "RELATED", "REJECTED", "UNKNOWN"}
                or not isinstance(row.version, str)
                or (row.accessible is not None and type(row.accessible) is not bool)):
            raise ValueError("INVALID_GOAL_OBJECT_MATCH")
        if (row.disposition == "MATCH" and needs[row.need_id].object_type != "ANY"
                and row.object_type != needs[row.need_id].object_type):
            raise ValueError("GOAL_OBJECT_TYPE_MISMATCH")
        key = (row.need_id, row.object_type, row.object_id, row.locator, row.version)
        if key in seen:
            raise ValueError("DUPLICATE_GOAL_OBJECT_MATCH")
        seen.add(key)
        grouped[row.need_id].append(row)
    relevant, gaps, access_gaps = [], [], []
    for need in inventory.needs:
        rows = grouped[need.id]
        matches = [r for r in rows if r.disposition == "MATCH"]
        identities = {(r.object_type, r.object_id, r.version) for r in matches}
        unknown = any(r.disposition == "UNKNOWN" for r in rows)
        contradiction = any(r.disposition in {"RELATED", "REJECTED"} and
                            (r.object_type, r.object_id, r.version) in identities for r in rows)
        if len(identities) == 1 and not unknown and not contradiction:
            relevant.extend(matches)
            if not any(r.accessible is True for r in matches):
                access_gaps.append((need.id, "ACCESS_UNAVAILABLE" if all(
                    r.accessible is False for r in matches) else "ACCESS_UNVERIFIED", need.required))
        else:
            reason = ("AMBIGUOUS_OBJECT" if len(identities) > 1 or unknown or contradiction
                      else "OBJECT_NOT_IDENTIFIED")
            gaps.append((need.id, reason, need.required))
    complete = (inventory.coverage == "COMPLETE_RELATIVE"
                and not any(required for _, _, required in gaps)
                and (not inventory.needs or bool(inventory.searched)))
    return {"status": "RESOLVED_RELATIVE" if complete else "OPEN",
            "scope": inventory.scope, "coverage": inventory.coverage,
            "needs": inventory.needs, "relevant_objects": tuple(relevant),
            "candidate_objects": inventory.candidates, "searched": inventory.searched,
            "unresolved": tuple(gaps), "access_gaps": tuple(access_gaps),
            "semantic_judgments": "HOST_ATTESTED_NOT_INDEPENDENTLY_PROVED"}


def _file_inventory_to_objects(inventory):
    if type(inventory) is not GoalFileInventory:
        raise ValueError("INVALID_GOAL_FILE_INVENTORY")
    if (type(inventory.needs) is not tuple or type(inventory.candidates) is not tuple
            or any(type(n) is not GoalFileNeed for n in inventory.needs)
            or any(type(r) is not GoalFileMatch for r in inventory.candidates)):
        raise ValueError("INVALID_GOAL_FILE_INVENTORY")
    return GoalReferentInventory(
        tuple(GoalReferentNeed(n.id, n.description, "FILE", n.role, n.required) for n in inventory.needs),
        tuple(GoalReferentMatch(r.need_id, r.file_id, "FILE", r.location, r.disposition,
                                r.evidence, r.version, r.readable) for r in inventory.candidates),
        inventory.searched, inventory.scope, inventory.coverage)


def _file_projection(report):
    """Compatibility view of the same object inventory, not a second assessment."""
    if report["status"] == "NOT_ASSESSED":
        return {"status": "NOT_ASSESSED", "relevant_files": (), "unresolved": (),
                "reason": report["reason"]}
    needs = tuple(n for n in report["needs"] if n.object_type == "FILE")
    ids = {n.id for n in needs}
    def file_row(r):
        return GoalFileMatch(r.need_id, r.object_id, r.locator, r.disposition,
                             r.evidence, r.version, r.accessible)
    gaps = tuple((i, {"AMBIGUOUS_OBJECT": "AMBIGUOUS_FILE",
                      "OBJECT_NOT_IDENTIFIED": "FILE_NOT_IDENTIFIED"}[reason], required)
                 for i, reason, required in report["unresolved"] if i in ids)
    status = ("OPEN" if report["coverage"] == "OPEN"
              or any(required for _, _, required in gaps)
              or (needs and not report["searched"]) else "RESOLVED_RELATIVE")
    return {"status": status, "scope": report["scope"], "coverage": report["coverage"],
            "needs": tuple(GoalFileNeed(n.id, n.description, n.role, n.required) for n in needs),
            "relevant_files": tuple(file_row(r) for r in report["relevant_objects"] if r.object_type == "FILE"),
            "candidate_files": tuple(file_row(r) for r in report["candidate_objects"]
                                     if r.object_type == "FILE"),
            "searched": report["searched"], "unresolved": gaps,
            "access_gaps": tuple(g for g in report["access_gaps"] if g[0] in ids),
            "semantic_judgments": report["semantic_judgments"]}


def assess_goal_files(inventory: GoalFileInventory):
    """Compatibility interface; all relevance logic lives in assess_goal_objects."""
    return _file_projection(assess_goal_objects(_file_inventory_to_objects(inventory)))


def _discover_goal_objects(sources, result, discover_objects, max_object_rounds):
    if discover_objects is None:
        return {"status": "NOT_ASSESSED", "relevant_objects": (), "unresolved": (),
                "reason": "No object-discovery provider supplied"}
    if not callable(discover_objects) or type(max_object_rounds) is not int or max_object_rounds < 1:
        raise ValueError("INVALID_GOAL_OBJECT_DISCOVERY")
    previous = None
    def key(r):
        return (r.need_id, r.object_type, r.object_id, r.locator, r.version)
    for _ in range(max_object_rounds):
        report = assess_goal_objects(discover_objects(sources, result, previous))
        if previous is not None:
            old = {n.id: n for n in previous["needs"]}
            new = {n.id: n for n in report["needs"]}
            if (previous["scope"] != report["scope"]
                    or any(new.get(k) != v for k, v in old.items())
                    or not set(previous["searched"]) <= set(report["searched"])
                    or not {key(r) for r in previous["candidate_objects"]}
                    <= {key(r) for r in report["candidate_objects"]}):
                raise ValueError("GOAL_OBJECT_DISCOVERY_DROPPED_EVIDENCE")
        if report["status"] == "RESOLVED_RELATIVE" or report == previous:
            return report
        previous = report
    return report


def recover_goal_task(sources, *, primary_review, independent_review, retrieve=None,
                      max_recovery_rounds=2, mt_receipt=None, configured=False,
                      context_provider=None, discover_files=None, max_file_rounds=3,
                      discover_objects=None, max_object_rounds=3, objects_required=False):
    """Recover intent and its material referents, without substituting a related object.

    The host identifies needs and searches actual sources through discover_objects.
    Supply material new intent evidence through existing source-recovery hooks.
    File discovery is retained as a compatibility adapter, not a second engine.
    For a bounded object review, keep the requested target separate from the context that gives it purpose. Inspect the actual object and the nearest governing outcome, real consumers/callers, and any load-bearing constraints; use only the context needed to resolve its role. A support file (test, validator, configuration, documentation) is an instrument unless its improvement is the user's actual outcome. Recover why the object exists, what broader outcome it contributes to, and when its job is already satisfied. Existing checks and restrictions are evidence or methods, not automatically requirements. Preserve the user's target and scope; broader context informs the review but does not authorize a broader audit or new obligations. Prefer no change when the object already serves its purpose. Missing nonmaterial context is not a new execution gate.
    Mark objects_required when a request has material referents; lack of a provider
    then leaves readiness OPEN. Goal identity remains separately recoverable.
    """
    if type(objects_required) is not bool:
        raise ValueError("INVALID_GOAL_OBJECT_REQUIREMENT")
    if discover_files is not None:
        if discover_objects is not None or not callable(discover_files):
            raise ValueError("USE_ONE_GOAL_OBJECT_DISCOVERY_PROVIDER")
        def discover_objects(s, r, previous):
            return _file_inventory_to_objects(discover_files(s, r,
                None if previous is None else _file_projection(previous)))
        max_object_rounds = max_file_rounds
    result = _recover_goal_task(sources, primary_review=primary_review,
        independent_review=independent_review, retrieve=retrieve,
        max_recovery_rounds=max_recovery_rounds, mt_receipt=mt_receipt,
        configured=configured, context_provider=context_provider)
    report = _discover_goal_objects(result["sources"], result, discover_objects, max_object_rounds)
    if objects_required and report["status"] == "RESOLVED_RELATIVE" and not report["needs"]:
        report = {**report, "status": "OPEN",
                  "reason": "Required object needs not identified"}
    files = _file_projection(report)
    result = {**result, "object_resolution": report, "relevant_objects": report["relevant_objects"],
              "objects_required": objects_required or discover_objects is not None,
              "file_resolution": files, "relevant_files": files["relevant_files"]}
    if (report["status"] == "OPEN" or (objects_required and report["status"] == "NOT_ASSESSED")):
        if result["next_action"] == "CONTINUE":
            result["next_action"] = "REVIEW"
    return result


# AI-facing capability discovery. These are independent lenses, not a fixed sequence.
_GOAL_CAPABILITY_GUIDE = {
    "recover": {
        "purpose": "Recover the governing target from admitted source material and typed candidates.",
        "operations": ("recover_goal_task", "recover_goal_grounded", "recover_goal", "recover_goal_configured", "assess_goal_files", "assess_goal_objects"),
        "when": "Use source-bound task recovery for conversational requests. When objects are named, implied, or materially relevant, set objects_required and bind discover_objects to real search and retrieval; do not substitute related objects. File-only callers can use discover_files. Grounded recovery when two source-only reviews already exist; recover_goal for typed candidates; recover_goal_configured only when a valid robust-MT preflight receipt is supplied.",
        "inputs": "A source inventory with honest scope and coverage, two distinct review callbacks or Review records, typed GoalCandidate records, or those candidates plus a valid GoalMTReceipt for the configured boundary. Object-dependent tasks also supply a discovery provider returning GoalReferentInventory (or GoalFileInventory for legacy file-only callers).",
        "returns": "A recovered GoalObject when one target is determined; otherwise OPEN or CONFLICT with alternatives and gaps retained. Task recovery also returns relevant_objects and object_resolution, including types, exact locators, roles, evidence, alternatives, access gaps and unresolved needs; relevant_files is a compatibility projection.",
        "boundary": "The host supplies semantic extraction and candidate generation. Relative recovery does not prove actual achievement or global candidate completeness. For a bounded object review, keep the requested target separate from the context that gives it purpose. Inspect the actual object and the nearest governing outcome, real consumers/callers, and any load-bearing constraints; use only the context needed to resolve its role. A support file (test, validator, configuration, documentation) is an instrument unless its improvement is the user's actual outcome. Recover why the object exists, what broader outcome it contributes to, and when its job is already satisfied. Existing checks and restrictions are evidence or methods, not automatically requirements. Preserve the user's target and scope; broader context informs the review but does not authorize a broader audit or new obligations. Prefer no change when the object already serves its purpose. Missing nonmaterial context is not a new execution gate.",
        "practice": "A user asks to read a draft and tell them whether it is ready. Identify the intended result and resolve the actual draft, not a nearby README, before selecting a method.",
        "self_check": "Can the intended result be stated independently of the proposed action, with bearer, target, scope and satisfaction condition?",
    },
    "distinguish": {
        "purpose": "Separate outcomes from methods, mechanisms, constraints, evidence and optimization preferences.",
        "operations": ("recover_goal", "audit_goal_change", "audit_goal_progress"),
        "when": "Use when a request mixes what is wanted with how to do it, or when a later request may have changed the governing target.",
        "inputs": "Typed candidates and separate constraints; for change review, before/after GoalObjects and authority references.",
        "returns": "A typed goal and distinct constraints, or a coordinate-level drift/authorization report.",
        "boundary": "A method can itself be the target when the user is developing a capability. Classify by typed purpose, not vocabulary alone.",
        "practice": "A user asks for a report in Python by Friday. Separate the report, Python as a method, and Friday as a constraint.",
        "self_check": "Would changing the proposed method leave X, T, I and Sigma intact?",
    },
    "decompose": {
        "purpose": "Separate independent root goals from subordinate work, shared objects, constraints and supporting conditions.",
        "operations": ("recover_goal_frame", "recover_goal_frame_configured", "audit_parent_coverage", "to_multiobject_frozen_objects"),
        "when": "Use GoalFrame for multiple independently governed questions; use the configured wrapper only with a valid robust-MT receipt; use spine nodes for evidenced parent-child decomposition; use the Multi-Object adapter only when relationship analysis is needed.",
        "inputs": "Typed GoalSlots, slot-attributed candidates, evidenced spine nodes and optional frozen relation objects; the configured wrapper additionally requires GoalMTReceipt.",
        "returns": "Separate root-goal statuses, spine statuses, partition gaps and optional relationship/alignment results.",
        "boundary": "A shared method or resource is not automatically another goal. Hierarchy labels do not establish ontology or completion.",
        "practice": "Two independent research papers share one method. Keep two roots and treat the method as a supporting object unless it has its own target.",
        "self_check": "Does each proposed root have its own governing question and satisfaction condition?",
    },
    "disambiguate": {
        "purpose": "Preserve materially different interpretations and select useful clarification without inventing missing information.",
        "operations": ("recover_goal_task", "recover_goal_grounded"),
        "when": "Use when competing interpretations would change the target, constraints, authority or completion condition, or when source coverage is incomplete.",
        "inputs": "Source-bound Observations, Hypotheses and QuestionProbes with predictions, exact spans and user-burden values.",
        "returns": "Candidate explanations, finite elimination results, sensitive questions or a focused ASK after retrieval is exhausted.",
        "boundary": "Uniqueness is relative to the declared candidate language and evidence. Unknown predictions stay unknown.",
        "practice": "A user says, 'Make the Goal tool better.' Compare native capability, AI discoverability and measured AI performance as distinct interpretations.",
        "self_check": "Would different answers change the governing outcome? If not, avoid an unnecessary clarification.",
    },
    "preserve": {
        "purpose": "Keep the governing goal stable across revisions and expose drift, missing links and conflicting evidence.",
        "operations": ("audit_goal_change", "audit_goal_trace", "audit_goal_evidence", "audit_goal_portfolio", "audit_goal_progress"),
        "when": "Use after material changes to the request, scope, authority, work inventory or evidence.",
        "inputs": "Frozen GoalObjects, outcome/work IDs, evidence-linked incidence records, basis-bound witnesses and goal-pair relations.",
        "returns": "Drift or authorized-change results; uncovered outcomes and unlinked work; stale/conflicting evidence; unresolved portfolio pairs.",
        "boundary": "Declared links do not prove contribution. Pairwise compatibility does not prove joint feasibility. Independent verification remains separate.",
        "practice": "A request changes from auditing a release to deploying it. Compare the target change with merely changing the implementation language.",
        "self_check": "Are material changes authorized and completion claims supported by current outcome evidence?",
    },
    "formalize": {
        "purpose": "Produce a typed and usable goal contract for downstream tools.",
        "operations": ("recover_goal", "recover_goal_frame", "assess_goal_dependencies", "goal_dependency_basis", "audit_goal_progress"),
        "when": "Use when the intended goal and relevant alternatives are sufficiently recovered for a downstream decision; use goal_dependency_basis to bind a dependency inventory to a GoalFrame identity and version.",
        "inputs": "G=<X,T,I,Sigma>, separate constraints, scope and authority basis, evidence, reopening conditions and optional typed dependencies; frame ID and version when deriving a dependency basis.",
        "returns": "A relative recovery result, independent root contracts, dependency knowledge/readiness and progress gaps.",
        "boundary": "Goal does not choose a plan, authorize mutation or certify achievement. Plan selects routes; Verify assesses outcome evidence.",
        "practice": "Formalize 'make Goal more reliable for AI use' by identifying the tool, capability, task scope and evidence of reliable use.",
        "self_check": "Can a downstream tool use the contract without guessing scope, constraints or evidence?",
    },
}


def goal_capability_guide(capability=None):
    """Discover Goal's six functional lenses by job, without imposing a workflow."""
    if capability is None:
        selected = tuple(_GOAL_CAPABILITY_GUIDE)
    elif type(capability) is str and capability in _GOAL_CAPABILITY_GUIDE:
        selected = (capability,)
    else:
        raise ValueError("UNKNOWN_GOAL_CAPABILITY")
    return {key: dict(_GOAL_CAPABILITY_GUIDE[key]) for key in selected}

"""Plan: bounded strategy assessment, capability routing and information-gap audit.

The host supplies semantic candidate generation, evidence, current availability,
retrieval/test callbacks, authorization and durable persistence. This module
provides deterministic validation and comparison without network or tool imports.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
from itertools import combinations


EVIDENCE_CLASSES = frozenset({
    "DIRECT_OBSERVATION", "CONTROLLED_TEST", "REPRESENTATIVE_WORKLOAD_TEST",
    "OFFICIAL_DOCUMENTATION", "USER_SESSION_RECORD", "INFERENCE", "UNKNOWN",
})
EVIDENCE_OUTCOMES = frozenset({"PASS", "FAIL", "OPEN", "CONFLICT"})
CLAIM_DISPOSITIONS = frozenset({
    "VERIFIED_RELATIVE", "DOCUMENTED", "REPORTED", "INFERRED",
    "OPEN", "STALE", "CONFLICT",
})
AVAILABILITY_STATUSES = frozenset({"AVAILABLE", "UNAVAILABLE", "UNKNOWN", "STALE", "CONFLICT"})
FIT_STATUSES = frozenset({"PASS", "FAIL", "OPEN", "CONFLICT", "STALE"})
AUDIT_DISPOSITIONS = frozenset({
    "KNOWN_CURRENT", "KNOWN_HISTORICAL", "RETRIEVABLE", "TESTABLE",
    "USER_DECISION_REQUIRED", "AUTHORIZATION_REQUIRED", "INACCESSIBLE",
    "CONFLICT", "NOT_NEEDED", "OPEN",
})
RECEIPT_OUTCOMES = frozenset({"FOUND", "NOT_FOUND", "FAILED", "OPEN", "CONFLICT"})
GATE_STATUSES = frozenset({"PASS", "FAIL", "OPEN", "CONFLICT", "STALE"})
CANDIDATE_STATUSES = frozenset({"ADMISSIBLE", "REJECTED", "OPEN", "CONFLICT", "STALE"})
CRITERION_STATUSES = frozenset({"PASS", "OPEN", "CONFLICT", "STALE"})
CRITERION_DIRECTIONS = frozenset({"MAX", "MIN"})
COMPARISON_STATUSES = frozenset({
    "DOMINATES", "DOMINATED_BY", "EQUAL_ON_DECLARED_CRITERIA",
    "INCOMPARABLE", "OPEN", "CONFLICT", "STALE",
})
DISTINCTNESS_STATUSES = frozenset({"SAME", "DISTINCT", "OPEN", "CONFLICT"})
SYNTHESIS_STATUSES = frozenset({"PASS", "FAIL", "OPEN", "CONFLICT"})


def _text(value):
    return type(value) is str and bool(value.strip())


def _text_tuple(value, *, nonempty=False):
    return (type(value) is tuple and (not nonempty or bool(value))
            and all(_text(item) for item in value))


def _optional_text_tuple(value):
    return type(value) is tuple and all(type(item) is str for item in value)


def _unique_ids(rows, attr, error):
    ids = tuple(getattr(row, attr) for row in rows)
    if any(not _text(item) for item in ids) or len(set(ids)) != len(ids):
        raise ValueError(error)
    return ids


@dataclass(frozen=True)
class EvidenceRecord:
    evidence_id: str
    claim_id: str
    evidence_class: str
    source: str
    basis: str
    workload: str
    environment: str
    outcome: str
    current: bool = True
    limitations: tuple[str, ...] = ()


@dataclass(frozen=True)
class CapabilityClaim:
    claim_id: str
    system: str
    route_id: str
    operations: tuple[str, ...]
    disposition: str
    evidence_ids: tuple[str, ...]
    workloads: tuple[str, ...] = ("*",)
    environments: tuple[str, ...] = ("*",)
    strengths: tuple[str, ...] = ()
    limitations: tuple[str, ...] = ()
    preconditions: tuple[str, ...] = ()


@dataclass(frozen=True)
class CapabilityKnowledgeSnapshot:
    version: str
    commit: str
    claims: tuple[CapabilityClaim, ...]
    evidence: tuple[EvidenceRecord, ...]
    persistence_status: str = "PERSISTED"


@dataclass(frozen=True)
class RouteAvailability:
    route_id: str
    status: str
    permission: bool | None
    satisfied_preconditions: tuple[str, ...] = ()
    missing_preconditions: tuple[str, ...] = ()
    evidence_ids: tuple[str, ...] = ()
    basis: str = ""


@dataclass(frozen=True)
class AvailabilitySnapshot:
    version: str
    basis: str
    routes: tuple[RouteAvailability, ...]


@dataclass(frozen=True)
class WorkUnit:
    candidate_id: str
    work_id: str
    operation: str
    workload: str
    environment: str
    evidence_basis: str
    required_output: str = ""


@dataclass(frozen=True)
class RouteFit:
    work_id: str
    route_id: str
    status: str
    claim_ids: tuple[str, ...] = ()
    evidence_ids: tuple[str, ...] = ()
    reasons: tuple[str, ...] = ()
    candidate_id: str = ""


def validate_capability_snapshot(snapshot, *, require_persisted=False):
    if (type(snapshot) is not CapabilityKnowledgeSnapshot
            or not _text(snapshot.version)
            or (not _text(snapshot.commit) and snapshot.persistence_status != "PENDING_HOST_PERSISTENCE")
            or snapshot.persistence_status not in {"PERSISTED", "PENDING_HOST_PERSISTENCE"}
            or type(snapshot.claims) is not tuple or type(snapshot.evidence) is not tuple
            or any(type(row) is not CapabilityClaim for row in snapshot.claims)
            or any(type(row) is not EvidenceRecord for row in snapshot.evidence)):
        raise ValueError("CAPABILITY_SNAPSHOT_INVALID")
    if require_persisted and snapshot.persistence_status != "PERSISTED":
        raise ValueError("CAPABILITY_SNAPSHOT_NOT_PERSISTED")
    claim_ids = _unique_ids(snapshot.claims, "claim_id", "CAPABILITY_CLAIM_IDS_INVALID")
    evidence_ids = _unique_ids(snapshot.evidence, "evidence_id", "CAPABILITY_EVIDENCE_IDS_INVALID")
    claim_map = {row.claim_id: row for row in snapshot.claims}
    evidence_map = {row.evidence_id: row for row in snapshot.evidence}
    for claim in snapshot.claims:
        if (type(claim) is not CapabilityClaim or not all(_text(x) for x in
                (claim.system, claim.route_id, claim.disposition))
                or claim.disposition not in CLAIM_DISPOSITIONS
                or not _text_tuple(claim.operations, nonempty=True)
                or not _text_tuple(claim.evidence_ids)
                or not _text_tuple(claim.workloads, nonempty=True)
                or not _text_tuple(claim.environments, nonempty=True)
                or not _text_tuple(claim.strengths)
                or not _text_tuple(claim.limitations)
                or not _text_tuple(claim.preconditions)
                or any(len(set(values)) != len(values) for values in (
                    claim.operations, claim.evidence_ids, claim.workloads,
                    claim.environments, claim.strengths, claim.limitations,
                    claim.preconditions))):
            raise ValueError("CAPABILITY_CLAIM_INVALID")
        if any(item not in evidence_map for item in claim.evidence_ids):
            raise ValueError("CAPABILITY_EVIDENCE_REFERENCE_MISSING")
        if any(evidence_map[item].claim_id != claim.claim_id for item in claim.evidence_ids):
            raise ValueError("CAPABILITY_EVIDENCE_WRONG_OWNER")
    for evidence in snapshot.evidence:
        if (type(evidence) is not EvidenceRecord or not all(_text(x) for x in (
                evidence.claim_id, evidence.evidence_class, evidence.source, evidence.basis,
                evidence.workload, evidence.environment, evidence.outcome))
                or evidence.claim_id not in claim_map
                or evidence.evidence_class not in EVIDENCE_CLASSES
                or evidence.outcome not in EVIDENCE_OUTCOMES
                or type(evidence.current) is not bool
                or not _text_tuple(evidence.limitations)):
            raise ValueError("CAPABILITY_EVIDENCE_INVALID")
    return {"claim_ids": claim_ids, "evidence_ids": evidence_ids}


def validate_availability_snapshot(snapshot):
    if (type(snapshot) is not AvailabilitySnapshot or not _text(snapshot.version)
            or not _text(snapshot.basis) or type(snapshot.routes) is not tuple):
        raise ValueError("AVAILABILITY_SNAPSHOT_INVALID")
    if any(type(row) is not RouteAvailability for row in snapshot.routes):
        raise ValueError("AVAILABILITY_ROUTE_INVALID")
    _unique_ids(snapshot.routes, "route_id", "AVAILABILITY_ROUTE_IDS_INVALID")
    for route in snapshot.routes:
        if (type(route) is not RouteAvailability or route.status not in AVAILABILITY_STATUSES
                or (route.permission is not None and type(route.permission) is not bool)
                or not _text_tuple(route.satisfied_preconditions)
                or not _text_tuple(route.missing_preconditions)
                or not _text_tuple(route.evidence_ids)
                or not _text(route.basis)
                or (route.status == "AVAILABLE" and
                    (route.permission is None or not route.evidence_ids))
                or len(set(route.satisfied_preconditions)) != len(route.satisfied_preconditions)
                or len(set(route.missing_preconditions)) != len(route.missing_preconditions)
                or set(route.satisfied_preconditions) & set(route.missing_preconditions)
                or len(set(route.evidence_ids)) != len(route.evidence_ids)):
            raise ValueError("AVAILABILITY_ROUTE_INVALID")
    return {row.route_id: row for row in snapshot.routes}


def _matches(values, requested):
    return "*" in values or requested in values


def assess_route_fit(work, route_id, knowledge, availability):
    """Assess one exact route against a work unit and a current host snapshot.

    A PASS requires a verified-relative claim, matching positive test evidence,
    an AVAILABLE route, explicit permission and satisfied preconditions.
    """
    if (type(work) is not WorkUnit or not all(_text(x) for x in (
            work.candidate_id, work.work_id, work.operation, work.workload,
            work.environment, work.evidence_basis))
            or not isinstance(work.required_output, str) or not _text(route_id)):
        raise ValueError("WORK_UNIT_OR_ROUTE_INVALID")
    validate_capability_snapshot(knowledge, require_persisted=True)
    route_map = validate_availability_snapshot(availability)

    def result(status, claim_ids=(), evidence_ids=(), reasons=()):
        return RouteFit(work.work_id, route_id, status, tuple(claim_ids),
                        tuple(evidence_ids), tuple(reasons), work.candidate_id)

    claims = tuple(c for c in knowledge.claims
                   if c.route_id == route_id and work.operation in c.operations)
    if not claims:
        return result("OPEN", reasons=("NO_MATCHING_CAPABILITY_CLAIM",))
    applicable = tuple(c for c in claims
                       if _matches(c.workloads, work.workload)
                       and _matches(c.environments, work.environment))
    if not applicable:
        return result("OPEN", tuple(c.claim_id for c in claims),
                      reasons=("NO_CLAIM_COVERS_WORKLOAD_AND_ENVIRONMENT",))
    if any(c.disposition == "CONFLICT" for c in applicable):
        return result("CONFLICT", tuple(c.claim_id for c in applicable),
                      reasons=("CAPABILITY_CLAIM_CONFLICT",))
    if all(c.disposition == "STALE" for c in applicable):
        return result("STALE", tuple(c.claim_id for c in applicable),
                      reasons=("CAPABILITY_CLAIMS_STALE",))
    evidence_map = {e.evidence_id: e for e in knowledge.evidence}
    scoped = tuple(e for c in applicable for eid in c.evidence_ids
                   for e in (evidence_map[eid],)
                   if e.workload in ("*", work.workload)
                   and e.environment in ("*", work.environment))
    relevant = tuple(e for e in scoped if e.current
                     and e.basis in ("*", work.evidence_basis))
    stale_evidence = tuple(e for e in scoped if not e.current
                           or e.basis not in ("*", work.evidence_basis))
    positive = tuple(e for e in relevant if e.outcome == "PASS"
                     and e.evidence_class in {
                         "DIRECT_OBSERVATION", "CONTROLLED_TEST", "REPRESENTATIVE_WORKLOAD_TEST"
                     })
    negative = tuple(e for e in relevant if e.outcome == "FAIL")
    evidence_conflicts = tuple(e for e in relevant if e.outcome == "CONFLICT")
    if evidence_conflicts:
        return result("CONFLICT", tuple(c.claim_id for c in applicable),
                      tuple(e.evidence_id for e in evidence_conflicts),
                      ("EXPLICIT_EVIDENCE_CONFLICT",))
    if positive and negative:
        return result("CONFLICT", tuple(c.claim_id for c in applicable),
                      tuple(e.evidence_id for e in relevant),
                      ("POSITIVE_AND_NEGATIVE_EVIDENCE_ON_APPLICABLE_SCOPE",))
    if negative and not positive:
        return result("FAIL", tuple(c.claim_id for c in applicable),
                      tuple(e.evidence_id for e in negative),
                      ("APPLICABLE_NEGATIVE_EVIDENCE",))
    if not positive and stale_evidence:
        return result("STALE", tuple(c.claim_id for c in applicable),
                      tuple(e.evidence_id for e in stale_evidence),
                      ("ONLY_STALE_APPLICABLE_EVIDENCE",))
    if not positive or not all(c.disposition == "VERIFIED_RELATIVE" for c in applicable):
        return result("OPEN", tuple(c.claim_id for c in applicable),
                      tuple(e.evidence_id for e in relevant),
                      ("REPRESENTATIVE_CAPABILITY_EVIDENCE_NOT_ESTABLISHED",))
    current = route_map.get(route_id)
    if current is None:
        return result("OPEN", tuple(c.claim_id for c in applicable),
                      tuple(e.evidence_id for e in positive),
                      ("CURRENT_AVAILABILITY_NOT_CHECKED",))
    if current.basis != availability.basis:
        status, reason = "STALE", "AVAILABILITY_BASIS_MISMATCH"
    elif current.status == "CONFLICT":
        status, reason = "CONFLICT", "AVAILABILITY_CONFLICT"
    elif current.status == "STALE":
        status, reason = "STALE", "AVAILABILITY_STALE"
    elif current.status == "UNAVAILABLE":
        status, reason = "FAIL", "ROUTE_UNAVAILABLE_NOW"
    elif current.status != "AVAILABLE":
        status, reason = "OPEN", "CURRENT_AVAILABILITY_UNKNOWN"
    elif current.permission is False:
        status, reason = "FAIL", "AUTHORIZATION_DENIED"
    elif current.permission is None:
        status, reason = "OPEN", "AUTHORIZATION_NOT_CONFIRMED"
    elif current.missing_preconditions:
        status, reason = "OPEN", "PRECONDITIONS_UNRESOLVED"
    elif not set(current.satisfied_preconditions).issuperset(
            {p for c in applicable for p in c.preconditions}):
        status, reason = "OPEN", "CAPABILITY_PRECONDITIONS_NOT_WITNESSED"
    else:
        status, reason = "PASS", "VERIFIED_CAPABILITY_AND_CURRENT_ROUTE"
    return result(status, tuple(c.claim_id for c in applicable),
                  tuple(e.evidence_id for e in positive) + current.evidence_ids,
                  (reason,))


@dataclass(frozen=True)
class InformationRoute:
    route_id: str
    kind: str  # RETRIEVE or TEST


@dataclass(frozen=True)
class InformationNeed:
    need_id: str
    fact: str
    why_material: str
    affected_decisions: tuple[str, ...]
    sources_checked: tuple[str, ...] = ()
    retrieval_routes: tuple[str, ...] = ()
    test_routes: tuple[str, ...] = ()
    escalation: str = ""
    material: bool = True
    blocking: bool = True


@dataclass(frozen=True)
class InformationReceipt:
    need_id: str
    route_id: str
    outcome: str
    evidence_ref: str = ""
    summary: str = ""
    freshness: str = "CURRENT"


@dataclass(frozen=True)
class InformationAuditEntry:
    need_id: str
    disposition: str
    sources_checked: tuple[str, ...]
    actions: tuple[str, ...]
    evidence_refs: tuple[str, ...]
    next_action: str
    blocking: bool = True


@dataclass(frozen=True)
class InformationAuditResult:
    status: str
    entries: tuple[InformationAuditEntry, ...]


def _validate_information_need(need):
    if (type(need) is not InformationNeed or not all(_text(x) for x in (
            need.need_id, need.fact, need.why_material))
            or not _text_tuple(need.affected_decisions, nonempty=True)
            or not _text_tuple(need.sources_checked)
            or not _text_tuple(need.retrieval_routes)
            or not _text_tuple(need.test_routes)
            or len(set(need.sources_checked)) != len(need.sources_checked)
            or len(set(need.retrieval_routes)) != len(need.retrieval_routes)
            or len(set(need.test_routes)) != len(need.test_routes)
            or need.escalation not in {"", "USER_DECISION_REQUIRED", "AUTHORIZATION_REQUIRED"}
            or type(need.material) is not bool or type(need.blocking) is not bool):
        raise ValueError("INFORMATION_NEED_INVALID")
    if set(need.retrieval_routes) & set(need.test_routes):
        raise ValueError("INFORMATION_ROUTE_KIND_CONFLICT")


def audit_missing_information(needs, *, retrievers=None, testers=None):
    """Attempt declared retrieval and test routes before escalating to a user.

    Providers are host-supplied mappings from route IDs to callables accepting
    one InformationNeed and returning an InformationReceipt. This function
    never invents a receipt or grants action authority.
    """
    if isinstance(needs, (str, bytes)):
        raise ValueError("INFORMATION_NEED_COLLECTION_REQUIRED")
    rows = tuple(needs)
    if any(type(need) is not InformationNeed for need in rows):
        raise ValueError("INFORMATION_NEED_INVALID")
    _unique_ids(rows, "need_id", "INFORMATION_NEED_IDS_INVALID")
    retrievers = {} if retrievers is None else dict(retrievers)
    testers = {} if testers is None else dict(testers)
    if any(not _text(k) or not callable(v) for mapping in (retrievers, testers)
           for k, v in mapping.items()):
        raise ValueError("INFORMATION_PROVIDER_INVALID")
    entries = []
    for need in rows:
        _validate_information_need(need)
        checked = list(need.sources_checked)
        actions = []
        evidence = []
        disposition = None
        pending_retrieval = False
        pending_test = False
        conflict = False
        open_receipt = False
        if not need.material:
            entries.append(InformationAuditEntry(
                need.need_id, "NOT_NEEDED", need.sources_checked, (), (), "NONE", need.blocking
            ))
            continue
        for route_id, providers, action_kind in (
                *((route, retrievers, "RETRIEVE") for route in need.retrieval_routes),
                *((route, testers, "TEST") for route in need.test_routes)):
            provider = providers.get(route_id)
            if provider is None:
                if action_kind == "RETRIEVE":
                    pending_retrieval = True
                else:
                    pending_test = True
                actions.append(action_kind + "_PENDING:" + route_id)
                continue
            receipt = provider(need)
            if (type(receipt) is not InformationReceipt or receipt.need_id != need.need_id
                    or receipt.route_id != route_id or receipt.outcome not in RECEIPT_OUTCOMES
                    or not isinstance(receipt.evidence_ref, str)
                    or (receipt.evidence_ref and not _text(receipt.evidence_ref))
                    or not isinstance(receipt.summary, str)
                    or receipt.freshness not in {"CURRENT", "HISTORICAL", "UNKNOWN"}):
                raise ValueError("INFORMATION_RECEIPT_INVALID")
            actions.append(action_kind + ":" + route_id + ":" + receipt.outcome)
            checked.append(route_id)
            if receipt.evidence_ref:
                evidence.append(receipt.evidence_ref)
            if receipt.outcome == "CONFLICT":
                conflict = True
            elif receipt.outcome == "OPEN":
                open_receipt = True
            elif receipt.outcome == "FOUND" and receipt.evidence_ref:
                found_disposition = ("KNOWN_CURRENT" if receipt.freshness == "CURRENT"
                                     else "KNOWN_HISTORICAL" if receipt.freshness == "HISTORICAL"
                                     else "OPEN")
                if found_disposition == "KNOWN_CURRENT":
                    disposition = found_disposition
                    break
                if found_disposition in {"KNOWN_HISTORICAL", "OPEN"} and disposition is None:
                    disposition = found_disposition
            elif receipt.outcome == "FOUND":
                raise ValueError("FOUND_RECEIPT_REQUIRES_EVIDENCE_REFERENCE")
        if conflict:
            disposition = "CONFLICT"
        elif disposition == "KNOWN_CURRENT":
            pass
        elif pending_retrieval:
            disposition = "RETRIEVABLE"
        elif pending_test:
            disposition = "TESTABLE"
        elif need.escalation:
            disposition = need.escalation
        elif disposition == "KNOWN_HISTORICAL":
            pass
        elif open_receipt:
            disposition = "OPEN"
        elif disposition is None:
            disposition = "INACCESSIBLE"
        if disposition in {"KNOWN_CURRENT", "NOT_NEEDED"}:
            next_action = "NONE"
        elif disposition == "KNOWN_HISTORICAL":
            next_action = "CHECK_CURRENTNESS"
        elif disposition == "USER_DECISION_REQUIRED":
            next_action = "ASK_AUTHORIZED_USER_FOR_DECISION"
        elif disposition == "AUTHORIZATION_REQUIRED":
            next_action = "REQUEST_EXPLICIT_AUTHORIZATION"
        elif disposition == "RETRIEVABLE":
            next_action = "RUN_AVAILABLE_RETRIEVAL_ROUTE"
        elif disposition == "TESTABLE":
            next_action = "RUN_AVAILABLE_SAFE_TEST"
        elif disposition == "CONFLICT":
            next_action = "RECONCILE_CONFLICTING_EVIDENCE"
        elif disposition == "OPEN":
            next_action = "RESOLVE_FRESHNESS_OR_EVIDENCE"
        else:
            next_action = "IDENTIFY_ACCESS_OR_EVIDENCE_GAP"
        entries.append(InformationAuditEntry(
            need.need_id, disposition, tuple(dict.fromkeys(checked)),
            tuple(actions), tuple(evidence), next_action, need.blocking
        ))
    statuses = {entry.disposition for entry in entries}
    blocking_statuses = {
        entry.disposition for entry in entries if entry.blocking
    }
    if blocking_statuses & {"CONFLICT", "INACCESSIBLE", "OPEN"}:
        status = "OPEN"
    elif blocking_statuses & {"USER_DECISION_REQUIRED", "AUTHORIZATION_REQUIRED"}:
        status = "ESCALATION_REQUIRED"
    elif blocking_statuses & {"RETRIEVABLE", "TESTABLE", "KNOWN_HISTORICAL"}:
        status = "ACTIONS_PENDING"
    else:
        status = "COMPLETE_RELATIVE"
    return InformationAuditResult(status, tuple(entries))


@dataclass(frozen=True)
class CapabilityUpdate:
    claim_id: str
    evidence: EvidenceRecord
    new_disposition: str
    new_version: str
    rationale: str
    affected_claim_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class CapabilityUpdateResult:
    snapshot: CapabilityKnowledgeSnapshot
    updated_claim_id: str
    stale_claim_ids: tuple[str, ...]
    persistence_status: str
    rationale: str


def confirm_capability_persistence(snapshot, commit):
    """Bind a host-confirmed Git commit to a pending knowledge snapshot."""
    validate_capability_snapshot(snapshot)
    if snapshot.persistence_status != "PENDING_HOST_PERSISTENCE" or not _text(commit):
        raise ValueError("CAPABILITY_PERSISTENCE_CONFIRMATION_INVALID")
    persisted = replace(snapshot, commit=commit, persistence_status="PERSISTED")
    validate_capability_snapshot(persisted, require_persisted=True)
    return persisted


def apply_capability_update(snapshot, update):
    """Create a new evidence-preserving snapshot; host persistence remains separate."""
    validate_capability_snapshot(snapshot, require_persisted=True)
    if (type(update) is not CapabilityUpdate or not _text(update.claim_id)
            or type(update.evidence) is not EvidenceRecord
            or update.new_disposition not in CLAIM_DISPOSITIONS
            or not _text(update.new_version) or update.new_version == snapshot.version
            or not _text(update.rationale)
            or not _text_tuple(update.affected_claim_ids)
            or len(set(update.affected_claim_ids)) != len(update.affected_claim_ids)):
        raise ValueError("CAPABILITY_UPDATE_INVALID")
    claims = {c.claim_id: c for c in snapshot.claims}
    if update.claim_id not in claims:
        raise ValueError("CAPABILITY_UPDATE_TARGET_UNKNOWN")
    if (update.evidence.claim_id != update.claim_id
            or not all(_text(x) for x in (
                update.evidence.evidence_id, update.evidence.evidence_class,
                update.evidence.source, update.evidence.basis,
                update.evidence.workload, update.evidence.environment,
                update.evidence.outcome))
            or update.evidence.evidence_class not in EVIDENCE_CLASSES
            or update.evidence.outcome not in EVIDENCE_OUTCOMES
            or type(update.evidence.current) is not bool
            or not _text_tuple(update.evidence.limitations)):
        raise ValueError("CAPABILITY_UPDATE_EVIDENCE_INVALID")
    if update.evidence.evidence_id in {e.evidence_id for e in snapshot.evidence}:
        raise ValueError("CAPABILITY_UPDATE_EVIDENCE_DUPLICATE")
    prior_evidence = tuple(e for e in snapshot.evidence
                           if e.claim_id == update.claim_id and e.current
                           and e.workload == update.evidence.workload
                           and e.environment == update.evidence.environment
                           and e.basis == update.evidence.basis)
    contradictory = any(
        {prior.outcome, update.evidence.outcome} == {"PASS", "FAIL"}
        for prior in prior_evidence
    )
    if (contradictory or update.evidence.outcome == "CONFLICT") and update.new_disposition != "CONFLICT":
        raise ValueError("CONTRADICTORY_EVIDENCE_REQUIRES_CONFLICT")
    if any(cid not in claims or cid == update.claim_id for cid in update.affected_claim_ids):
        raise ValueError("CAPABILITY_UPDATE_DEPENDENCY_INVALID")
    if update.new_disposition == "VERIFIED_RELATIVE" and not (
            update.evidence.outcome == "PASS" and update.evidence.current
            and update.evidence.evidence_class in {
                "DIRECT_OBSERVATION", "CONTROLLED_TEST", "REPRESENTATIVE_WORKLOAD_TEST"
            }):
        raise ValueError("VERIFIED_RELATIVE_REQUIRES_POSITIVE_TEST_EVIDENCE")
    target = claims[update.claim_id]
    claims[update.claim_id] = replace(
        target, disposition=update.new_disposition,
        evidence_ids=target.evidence_ids + (update.evidence.evidence_id,)
    )
    for claim_id in update.affected_claim_ids:
        claims[claim_id] = replace(claims[claim_id], disposition="STALE")
    updated = CapabilityKnowledgeSnapshot(
        update.new_version, "", tuple(claims[c.claim_id] for c in snapshot.claims),
        snapshot.evidence + (update.evidence,), "PENDING_HOST_PERSISTENCE"
    )
    return CapabilityUpdateResult(updated, update.claim_id, update.affected_claim_ids,
                                  "PENDING_HOST_PERSISTENCE", update.rationale)


@dataclass(frozen=True)
class Gate:
    gate_id: str
    status: str
    evidence_ids: tuple[str, ...] = ()
    reason: str = ""
    disposition: str = ""  # explicit contextual decision in grounded planning


@dataclass(frozen=True)
class Criterion:
    criterion_id: str
    direction: str


@dataclass(frozen=True)
class CriterionValue:
    criterion_id: str
    status: str
    value: object = None
    evidence_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class PlanCandidate:
    candidate_id: str
    frame_id: str
    gates: tuple[Gate, ...]
    criteria: tuple[CriterionValue, ...]
    lineage: tuple[str, ...] = ()


@dataclass(frozen=True)
class CandidateAssessment:
    candidate_id: str
    status: str
    reasons: tuple[str, ...]


@dataclass(frozen=True)
class CandidateComparison:
    left_id: str
    right_id: str
    status: str
    reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class FrontierResult:
    status: str
    assessments: tuple[CandidateAssessment, ...]
    comparisons: tuple[CandidateComparison, ...]
    possible_frontier: tuple[str, ...]
    certified_frontier: tuple[str, ...]
    open_pairs: tuple[tuple[str, str], ...]


def assess_candidate(candidate):
    if (type(candidate) is not PlanCandidate or not _text(candidate.candidate_id)
            or not _text(candidate.frame_id) or type(candidate.gates) is not tuple
            or type(candidate.criteria) is not tuple or not _text_tuple(candidate.lineage)
            or any(type(g) is not Gate for g in candidate.gates)
            or any(type(v) is not CriterionValue for v in candidate.criteria)):
        raise ValueError("PLAN_CANDIDATE_INVALID")
    if not candidate.gates:
        return CandidateAssessment(candidate.candidate_id, "OPEN", ("HARD_GATE_INVENTORY_EMPTY",))
    _unique_ids(candidate.gates, "gate_id", "PLAN_GATE_IDS_INVALID")
    _unique_ids(candidate.criteria, "criterion_id", "PLAN_CRITERION_IDS_INVALID")
    if any(g.status not in GATE_STATUSES
           or not _text_tuple(g.evidence_ids) or not isinstance(g.reason, str)
           or not isinstance(g.disposition, str)
           or (g.status != "OPEN" and not g.evidence_ids)
           for g in candidate.gates):
        raise ValueError("PLAN_GATE_INVALID")
    if any(v.status not in CRITERION_STATUSES
           or not _text_tuple(v.evidence_ids)
           or (v.status == "PASS" and not v.evidence_ids)
           for v in candidate.criteria):
        raise ValueError("PLAN_CRITERION_VALUE_INVALID")
    for value in candidate.criteria:
        if value.status == "PASS":
            if type(value.value) not in (int, str, Fraction) or isinstance(value.value, bool):
                raise ValueError("PLAN_CRITERION_VALUE_REQUIRES_EXACT_RATIONAL")
            try:
                Fraction(value.value)
            except (ValueError, ZeroDivisionError, TypeError) as exc:
                raise ValueError("PLAN_CRITERION_VALUE_REQUIRES_EXACT_RATIONAL") from exc
    gate_statuses = {g.status for g in candidate.gates}
    if "FAIL" in gate_statuses:
        status = "REJECTED"
    elif "CONFLICT" in gate_statuses:
        status = "CONFLICT"
    elif "STALE" in gate_statuses:
        status = "STALE"
    elif "OPEN" in gate_statuses:
        status = "OPEN"
    else:
        status = "ADMISSIBLE"
    return CandidateAssessment(candidate.candidate_id, status,
                               tuple(g.gate_id + ":" + g.status for g in candidate.gates
                                     if g.status != "PASS"))


def compare_candidates(left, right, criteria):
    if (type(left) is not PlanCandidate or type(right) is not PlanCandidate
            or isinstance(criteria, (str, bytes))):
        raise ValueError("PLAN_COMPARISON_INPUT_INVALID")
    definitions = tuple(criteria)
    if left.candidate_id == right.candidate_id:
        raise ValueError("PLAN_CANDIDATE_IDENTITIES_MUST_DIFFER")
    if not definitions or any(type(c) is not Criterion or not _text(c.criterion_id)
                              or c.direction not in CRITERION_DIRECTIONS for c in definitions):
        raise ValueError("PLAN_CRITERIA_INVALID")
    _unique_ids(definitions, "criterion_id", "PLAN_CRITERION_IDS_INVALID")
    if left.frame_id != right.frame_id:
        return CandidateComparison(left.candidate_id, right.candidate_id, "STALE",
                                   ("COMPARISON_FRAME_MISMATCH",))
    la, ra = assess_candidate(left), assess_candidate(right)
    if la.status != "ADMISSIBLE" or ra.status != "ADMISSIBLE":
        return CandidateComparison(left.candidate_id, right.candidate_id, "OPEN",
                                   ("BOTH_CANDIDATES_MUST_BE_ADMISSIBLE",))
    lvalues = {v.criterion_id: v for v in left.criteria}
    rvalues = {v.criterion_id: v for v in right.criteria}
    ids = tuple(c.criterion_id for c in definitions)
    if set(lvalues) != set(ids) or set(rvalues) != set(ids):
        return CandidateComparison(left.candidate_id, right.candidate_id, "OPEN",
                                   ("CRITERION_INVENTORY_MISMATCH",))
    left_better = right_better = False
    unknown = conflict = stale = False
    for definition in definitions:
        lv, rv = lvalues[definition.criterion_id], rvalues[definition.criterion_id]
        if "CONFLICT" in (lv.status, rv.status):
            conflict = True
            continue
        if "STALE" in (lv.status, rv.status):
            stale = True
            continue
        if lv.status != "PASS" or rv.status != "PASS":
            unknown = True
            continue
        a, b = Fraction(lv.value), Fraction(rv.value)
        if definition.direction == "MIN":
            a, b = -a, -b
        if a > b:
            left_better = True
        elif b > a:
            right_better = True
    if conflict:
        status = "CONFLICT"
    elif stale:
        status = "STALE"
    elif left_better and right_better:
        status = "INCOMPARABLE"
    elif unknown:
        status = "OPEN"
    elif left_better:
        status = "DOMINATES"
    elif right_better:
        status = "DOMINATED_BY"
    else:
        status = "EQUAL_ON_DECLARED_CRITERIA"
    return CandidateComparison(left.candidate_id, right.candidate_id, status)


def evaluate_frontier(candidates, criteria):
    if isinstance(candidates, (str, bytes)):
        raise ValueError("PLAN_CANDIDATE_COLLECTION_REQUIRED")
    rows = tuple(candidates)
    if any(type(row) is not PlanCandidate for row in rows):
        raise ValueError("PLAN_CANDIDATE_INVALID")
    ids = _unique_ids(rows, "candidate_id", "PLAN_CANDIDATE_IDS_INVALID")
    definitions = tuple(criteria)
    if not definitions or any(type(c) is not Criterion or not _text(c.criterion_id)
                              or c.direction not in CRITERION_DIRECTIONS for c in definitions):
        raise ValueError("PLAN_CRITERIA_INVALID")
    _unique_ids(definitions, "criterion_id", "PLAN_CRITERION_IDS_INVALID")
    candidates_by_id = {row.candidate_id: row for row in rows}
    assessments = tuple(assess_candidate(c) for c in rows)
    expected_criteria = {item.criterion_id for item in definitions}
    checked_assessments = []
    for assessment in assessments:
        candidate = candidates_by_id[assessment.candidate_id]
        actual_criteria = {value.criterion_id for value in candidate.criteria}
        if actual_criteria != expected_criteria:
            assessment = replace(
                assessment, status="OPEN",
                reasons=assessment.reasons + ("CRITERION_INVENTORY_MISMATCH",)
            )
        checked_assessments.append(assessment)
    assessments = tuple(checked_assessments)
    assessment_map = {a.candidate_id: a for a in assessments}
    comparisons = []
    admissible_rows = tuple(row for row in rows if assessment_map[row.candidate_id].status == "ADMISSIBLE")
    for left, right in combinations(admissible_rows, 2):
        comparisons.append(compare_candidates(left, right, definitions))
    dominated = set()
    uncertain_pairs = []
    compared_ids = set()
    uncertain_ids = set()
    for result in comparisons:
        compared_ids.update((result.left_id, result.right_id))
        if result.status == "DOMINATES":
            dominated.add(result.right_id)
        elif result.status == "DOMINATED_BY":
            dominated.add(result.left_id)
        elif result.status in {"OPEN", "CONFLICT", "STALE"}:
            uncertain_pairs.append((result.left_id, result.right_id))
            uncertain_ids.update((result.left_id, result.right_id))
    possible = tuple(cid for cid in ids
                     if assessment_map[cid].status != "REJECTED" and cid not in dominated)
    certified = []
    admissible_ids = tuple(a.candidate_id for a in assessments if a.status == "ADMISSIBLE")
    for cid in admissible_ids:
        candidate = candidates_by_id[cid]
        own_values_complete = all(value.status == "PASS" for value in candidate.criteria)
        if (cid not in dominated
                and cid not in uncertain_ids
                and (cid in compared_ids or own_values_complete)):
            certified.append(cid)
    single_assessment_open = (
        len(admissible_ids) == 1
        and not all(value.status == "PASS" for value in
                    candidates_by_id[admissible_ids[0]].criteria)
    )
    criterion_conflict = any(
        value.status == "CONFLICT" for candidate in rows for value in candidate.criteria
    )
    if not rows:
        status = "OPEN"
    elif all(a.status == "REJECTED" for a in assessments):
        status = "NO_ADMISSIBLE_CANDIDATE_RELATIVE"
    elif criterion_conflict or any(a.status == "CONFLICT" for a in assessments):
        status = "CONFLICT"
    else:
        status = "OPEN" if (uncertain_pairs or single_assessment_open
                            or any(a.status in {"OPEN", "STALE"} for a in assessments)) else "CLOSED_RELATIVE"
    return FrontierResult(status, assessments, tuple(comparisons), possible,
                          tuple(certified), tuple(uncertain_pairs))


@dataclass(frozen=True)
class StrategySlate:
    basis: str
    reviewed_candidates: tuple[PlanCandidate, ...]
    evidence_ids: tuple[str, ...]
    unresolved_ids: tuple[str, ...] = ()


def select_strategy(candidates, criteria, *, basis, slate_evidence):
    """Compare strategies on the same reviewed candidate snapshot.

    The host owns the meaning and completeness of its candidate review. A
    receipt binds that review to the basis and exact candidate records; an
    arbitrary sentence cannot close the slate. Legacy strings remain OPEN.
    """
    if not _text(basis) or not isinstance(slate_evidence, (StrategySlate, str)):
        raise ValueError("STRATEGY_BASIS_AND_SLATE_EVIDENCE_REQUIRED")
    rows = tuple(candidates)
    gates = {"coverage", "authority", "protection", "inputs", "not_exhausted"}
    for row in rows:
        if type(row) is not PlanCandidate or row.frame_id != basis:
            raise ValueError("STRATEGY_CURRENT_BASIS_REQUIRED")
        if not gates.issubset(g.gate_id for g in row.gates):
            raise ValueError("STRATEGY_GATE_INVENTORY_REQUIRED")
    frontier = evaluate_frontier(rows, criteria)
    closed = False
    if isinstance(slate_evidence, StrategySlate):
        reviewed = slate_evidence.reviewed_candidates
        if (type(reviewed) is not tuple or any(type(row) is not PlanCandidate for row in reviewed)
                or not _text_tuple(slate_evidence.evidence_ids, nonempty=True)
                or not _text_tuple(slate_evidence.unresolved_ids)):
            raise ValueError("STRATEGY_SLATE_INVALID")
        _unique_ids(reviewed, "candidate_id", "STRATEGY_SLATE_DUPLICATE_CANDIDATE")
        # Equality of finite maps is invariant under order and detects a
        # changed assessment even if the host reuses its candidate ID.
        closed = (slate_evidence.basis == basis and not slate_evidence.unresolved_ids
                  and {r.candidate_id: r for r in reviewed} == {r.candidate_id: r for r in rows})
    selected = None
    if (closed and frontier.status == "CLOSED_RELATIVE"
            and len(frontier.certified_frontier) == 1
            and frontier.certified_frontier == frontier.possible_frontier):
        selected = frontier.certified_frontier[0]
    status = "SELECTED_RELATIVE" if selected is not None else (
        frontier.status if closed and frontier.status in {"CONFLICT", "NO_ADMISSIBLE_CANDIDATE_RELATIVE"}
        else "OPEN")
    return {"status": status, "selected": selected, "basis": basis,
            "slate_evidence": slate_evidence, "frontier": frontier}


@dataclass(frozen=True)
class DistinctnessJudgment:
    left_id: str
    right_id: str
    status: str


@dataclass(frozen=True)
class DistinctnessResult:
    status: str
    classes: tuple[tuple[str, ...], ...] | None
    missing_pairs: tuple[tuple[str, str], ...]
    conflicts: tuple[tuple[str, str], ...]


def audit_distinctness(candidate_ids, judgments):
    if isinstance(candidate_ids, (str, bytes)) or isinstance(judgments, (str, bytes)):
        raise ValueError("DISTINCTNESS_COLLECTION_REQUIRED")
    ids = tuple(candidate_ids)
    if not ids or any(not _text(x) for x in ids) or len(set(ids)) != len(ids):
        raise ValueError("DISTINCTNESS_CANDIDATE_IDS_INVALID")
    positions = {item: i for i, item in enumerate(ids)}
    pairs = tuple(combinations(ids, 2))
    by_pair = {}
    for row in judgments:
        if (type(row) is not DistinctnessJudgment or (row.left_id not in positions if type(row.left_id) is str else row.left_id not in ids)
                or (row.right_id not in positions if type(row.right_id) is str else row.right_id not in ids) or row.left_id == row.right_id
                or row.status not in DISTINCTNESS_STATUSES):
            raise ValueError("DISTINCTNESS_JUDGMENT_INVALID")
        key = frozenset((row.left_id, row.right_id))
        if key in by_pair:
            raise ValueError("DISTINCTNESS_PAIR_DUPLICATE")
        by_pair[key] = row.status
    missing = tuple(pair for pair in pairs if frozenset(pair) not in by_pair)
    parent = {item: item for item in ids}
    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item
    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra
    for pair, status in by_pair.items():
        if status == "SAME":
            a, b = tuple(pair)
            union(a, b)
    conflicts = []
    for pair, status in by_pair.items():
        if status == "DISTINCT":
            a, b = sorted(pair, key=positions.__getitem__)
            if find(a) == find(b):
                conflicts.append((a, b))
    if conflicts or any(value == "CONFLICT" for value in by_pair.values()):
        return DistinctnessResult("CONFLICT", None, missing, tuple(conflicts))
    if missing or any(value == "OPEN" for value in by_pair.values()):
        return DistinctnessResult("OPEN", None, missing, ())
    groups = {}
    for item in ids:
        groups.setdefault(find(item), []).append(item)
    classes = tuple(tuple(group) for group in groups.values())
    return DistinctnessResult("CLOSED_RELATIVE", classes, (), ())


@dataclass(frozen=True)
class SynthesisCertificate:
    candidate_id: str
    parent_ids: tuple[str, ...]
    component_sources: tuple[str, ...]
    pairwise_statuses: tuple[str, ...]
    pairwise_evidence: tuple[str, ...]
    joint_status: str
    joint_evidence: tuple[str, ...]
    resource_status: str
    resource_evidence: tuple[str, ...]
    gate_status: str
    gate_evidence: tuple[str, ...]
    unresolved: tuple[str, ...] = ()


def validate_synthesis_certificate(certificate):
    if (type(certificate) is not SynthesisCertificate or not _text(certificate.candidate_id)
            or not _text_tuple(certificate.parent_ids, nonempty=True)
            or len(certificate.parent_ids) < 2
            or len(set(certificate.parent_ids)) != len(certificate.parent_ids)
            or not _text_tuple(certificate.component_sources, nonempty=True)
            or type(certificate.pairwise_statuses) is not tuple
            or len(certificate.pairwise_statuses) != len(certificate.parent_ids) * (len(certificate.parent_ids) - 1) // 2
            or not _optional_text_tuple(certificate.pairwise_evidence)
            or len(certificate.pairwise_evidence) != len(certificate.pairwise_statuses)
            or not isinstance(certificate.joint_evidence, str)
            or not isinstance(certificate.resource_evidence, str)
            or not isinstance(certificate.gate_evidence, str)
            or not _text_tuple(certificate.unresolved)):
        raise ValueError("SYNTHESIS_CERTIFICATE_INVALID")
    statuses = certificate.pairwise_statuses + (
        certificate.joint_status, certificate.resource_status, certificate.gate_status
    )
    if any(status not in SYNTHESIS_STATUSES for status in statuses):
        raise ValueError("SYNTHESIS_STATUS_INVALID")
    evidence = certificate.pairwise_evidence + (
        certificate.joint_evidence, certificate.resource_evidence,
        certificate.gate_evidence
    )
    if any(status != "OPEN" and not _text(ref)
           for status, ref in zip(statuses, evidence)):
        raise ValueError("SYNTHESIS_EVIDENCE_REQUIRED")
    if any(status == "CONFLICT" for status in statuses):
        return "CONFLICT"
    if any(status == "FAIL" for status in statuses):
        return "FAIL"
    if certificate.unresolved or any(status != "PASS" for status in statuses):
        return "OPEN"
    return "PASS"


@dataclass(frozen=True)
class WorkPackage:
    package_id: str
    dependencies: tuple[str, ...] = ()


@dataclass(frozen=True)
class WorkGraphResult:
    status: str
    order: tuple[str, ...]
    cycles: tuple[tuple[str, ...], ...]
    missing_dependencies: tuple[tuple[str, str], ...]


def _cyclic_components(graph):
    """Return deterministic cyclic SCCs of the validated closed graph."""
    from Core.core import cyclic_components
    return cyclic_components(graph)


def validate_work_graph(packages):
    """Check declared dependency references and return a possible topological order.

    VALID_RELATIVE concerns the graph, not execution, resource availability,
    adequacy of the work inventory or completion of any work package.
    A missing dependency remains OPEN; a cycle is reported separately.
    """
    if isinstance(packages, (str, bytes)):
        raise ValueError("WORK_PACKAGE_COLLECTION_REQUIRED")
    rows = tuple(packages)
    if not rows:
        return WorkGraphResult("OPEN", (), (), ())
    if any(type(row) is not WorkPackage for row in rows):
        raise ValueError("WORK_PACKAGE_INVALID")
    ids = _unique_ids(rows, "package_id", "WORK_PACKAGE_IDS_INVALID")
    by_id = {row.package_id: row for row in rows}
    for row in rows:
        if (not _text_tuple(row.dependencies)
                or len(set(row.dependencies)) != len(row.dependencies)
                or row.package_id in row.dependencies):
            raise ValueError("WORK_PACKAGE_INVALID")
    missing = tuple((row.package_id, dep) for row in rows for dep in row.dependencies if dep not in by_id)
    graph = {row.package_id: tuple(dep for dep in row.dependencies if dep in by_id) for row in rows}
    # In-degree is the cardinality of each admitted predecessor set.
    indegree = {item: len(deps) for item, deps in graph.items()}
    outgoing = {item: [] for item in ids}
    for item, deps in graph.items():
        for dep in deps:
            outgoing[dep].append(item)
    from collections import deque
    ready = deque(item for item in ids if indegree[item] == 0)
    order = []
    while ready:
        item = ready.popleft()
        order.append(item)
        for nxt in outgoing[item]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                ready.append(nxt)
    cycles = _cyclic_components(graph)
    status = "OPEN" if missing else "CYCLE" if cycles else "VALID_RELATIVE"
    return WorkGraphResult(status, tuple(order), cycles, missing)


@dataclass(frozen=True)
class DependencyReview:
    """Host-admitted prerequisite discovery, independent of graph validation."""
    package_id: str
    evidence: tuple[str, ...]
    required_predecessors: tuple[str, ...] = ()
    unresolved: tuple[str, ...] = ()
    coverage: str = "OPEN"


@dataclass(frozen=True)
class DependencyAudit:
    candidate_id: str
    evidence_basis: str
    reviews: tuple[DependencyReview, ...]


@dataclass(frozen=True)
class DependencyAuditResult:
    status: str
    missing_reviews: tuple[str, ...] = ()
    missing_precedence: tuple[tuple[str, str], ...] = ()
    unresolved: tuple[tuple[str, str], ...] = ()
    reasons: tuple[str, ...] = ()


def audit_dependencies(plan, audit):
    """Check discovered prerequisites, not just the supplied graph's syntax.

    Review the operation's inputs, effects, consumers, permissions, resources
    and verification needs as applicable. Evidence and semantic coverage are
    host judgments; this function cannot prove that all dependencies exist.
    Empty predecessor sets are valid only with an evidenced coverage verdict.
    A scheduled discovery/check can be a predecessor rather than a global block.
    """
    ids = tuple(p.package_id for p in plan.work_packages)
    if audit is None:
        return DependencyAuditResult("OPEN", ids, reasons=("DEPENDENCY_AUDIT_NOT_SUPPLIED",))
    if (type(audit) is not DependencyAudit or not _text(audit.candidate_id)
            or not _text(audit.evidence_basis) or type(audit.reviews) is not tuple
            or any(type(r) is not DependencyReview for r in audit.reviews)):
        raise ValueError("DEPENDENCY_AUDIT_INVALID")
    _unique_ids(audit.reviews, "package_id", "DEPENDENCY_REVIEW_IDS_INVALID")
    for r in audit.reviews:
        if (r.coverage not in {"COMPLETE_RELATIVE", "OPEN", "CONFLICT"}
                or not _text_tuple(r.evidence) or not _text_tuple(r.required_predecessors)
                or not _text_tuple(r.unresolved) or r.package_id in r.required_predecessors
                or len(set(r.required_predecessors)) != len(r.required_predecessors)):
            raise ValueError("DEPENDENCY_REVIEW_INVALID")
    if (audit.candidate_id != plan.candidate_id or audit.evidence_basis != plan.evidence_basis
            or any(r.package_id not in ids for r in audit.reviews)):
        return DependencyAuditResult("STALE", reasons=("DEPENDENCY_AUDIT_BASIS_OR_SCOPE_MISMATCH",))
    graph = {p.package_id: p.dependencies for p in plan.work_packages}
    by_id = {r.package_id: r for r in audit.reviews}
    missing = tuple(i for i in ids if i not in by_id)
    gaps, unresolved = [], []
    for i, r in by_id.items():
        ancestors, pending = set(), list(graph[i])
        while pending:
            j = pending.pop()
            if j in ancestors:
                continue
            ancestors.add(j)
            pending.extend(graph.get(j, ()))
        gaps.extend((i, j) for j in r.required_predecessors if j not in graph or j not in ancestors)
        unresolved.extend((i, x) for x in r.unresolved)
        if r.coverage != "COMPLETE_RELATIVE" or not r.evidence:
            unresolved.append((i, "DEPENDENCY_COVERAGE_OR_EVIDENCE_OPEN"))
    status = ("CONFLICT" if any(r.coverage == "CONFLICT" for r in audit.reviews)
              else "OPEN" if missing or gaps or unresolved else "PASS_RELATIVE")
    return DependencyAuditResult(status, missing, tuple(gaps), tuple(unresolved))


@dataclass(frozen=True)
class FinalPlan:
    candidate_id: str
    strategy: str
    goal_ids: tuple[str, ...]
    work_packages: tuple[WorkPackage, ...]
    actors: tuple[str, ...]
    resources: tuple[str, ...]
    milestones: tuple[str, ...]
    acceptance_criteria: tuple[str, ...]
    risks: tuple[str, ...]
    contingencies: tuple[str, ...]
    evidence_basis: str
    verification_obligations: tuple[str, ...]
    unresolved: tuple[str, ...] = ()
    dependency_audit: DependencyAudit | None = None


@dataclass(frozen=True)
class FinalPlanResult:
    status: str
    missing_fields: tuple[str, ...]
    work_graph: WorkGraphResult | None
    dependency_result: DependencyAuditResult | None = None


def validate_final_plan(plan, *, dependency_reviewer=None):
    if (type(plan) is not FinalPlan
            or any(not isinstance(value, str) for value in (
                plan.candidate_id, plan.strategy, plan.evidence_basis))
            or any(type(value) is not tuple for value in (
                plan.goal_ids, plan.work_packages, plan.actors, plan.resources,
                plan.milestones, plan.acceptance_criteria, plan.risks,
                plan.contingencies, plan.verification_obligations, plan.unresolved))
            or len(set(plan.goal_ids)) != len(plan.goal_ids)
            or any(not _text(item) for group in (
                plan.goal_ids, plan.actors, plan.resources, plan.milestones,
                plan.acceptance_criteria, plan.risks, plan.contingencies,
                plan.verification_obligations, plan.unresolved) for item in group)
            or any(type(item) is not WorkPackage for item in plan.work_packages)):
        raise ValueError("FINAL_PLAN_INVALID")
    required = {
        "candidate_id": plan.candidate_id, "strategy": plan.strategy,
        "goal_ids": plan.goal_ids, "work_packages": plan.work_packages,
        "actors": plan.actors, "resources": plan.resources,
        "milestones": plan.milestones, "acceptance_criteria": plan.acceptance_criteria,
        "risks": plan.risks, "contingencies": plan.contingencies,
        "evidence_basis": plan.evidence_basis,
        "verification_obligations": plan.verification_obligations,
    }
    missing = tuple(key for key, value in required.items()
                    if (not value if isinstance(value, str) else not value))
    graph = validate_work_graph(plan.work_packages) if plan.work_packages else None
    if graph is not None and graph.status != "VALID_RELATIVE":
        missing += ("work_package_graph:" + graph.status,)
    if plan.unresolved:
        missing += ("unresolved_obligations",)
    audit = plan.dependency_audit
    if dependency_reviewer is not None:
        discovered = dependency_reviewer(plan)
        if audit is not None and discovered != audit:
            dependency = DependencyAuditResult("CONFLICT", reasons=("DEPENDENCY_REVIEWS_DISAGREE",))
        else:
            dependency = audit_dependencies(plan, discovered)
    else:
        dependency = audit_dependencies(plan, audit)
    if dependency.status != "PASS_RELATIVE":
        missing += ("dependency_audit:" + dependency.status,)
    return FinalPlanResult("PASS_RELATIVE" if not missing else "OPEN",
                            tuple(dict.fromkeys(missing)), graph, dependency)


@dataclass(frozen=True)
class RouteAssignment:
    candidate_id: str
    work_id: str
    route_id: str


@dataclass(frozen=True)
class PlanRequest:
    goal_bundle_id: str
    goal_ids: tuple[str, ...]
    authority_basis: str
    frame_id: str
    candidates: tuple[PlanCandidate, ...]
    criteria: tuple[Criterion, ...]
    work_units: tuple[WorkUnit, ...]
    route_assignments: tuple[RouteAssignment, ...]
    capability_knowledge: CapabilityKnowledgeSnapshot
    availability: AvailabilitySnapshot
    information_needs: tuple[InformationNeed, ...] = ()
    candidate_generation_status: str = "OPEN"
    candidate_generation_evidence: tuple[str, ...] = ()
    information_inventory_status: str = "OPEN"
    information_inventory_evidence: tuple[str, ...] = ()
    final_plan: FinalPlan | None = None


@dataclass(frozen=True)
class PlanResult:
    status: str
    goal_bundle_id: str
    goal_ids: tuple[str, ...]
    authority_basis: str
    frame_id: str
    candidate_generation_status: str
    candidate_generation_evidence: tuple[str, ...]
    information_inventory_status: str
    information_inventory_evidence: tuple[str, ...]
    capability_knowledge_version: str
    capability_knowledge_commit: str
    availability_version: str
    availability_basis: str
    frontier: FrontierResult
    route_fits: tuple[RouteFit, ...]
    work_route_statuses: tuple[tuple[str, str, str], ...]
    information_audit: InformationAuditResult
    final_plan_result: FinalPlanResult | None
    reasons: tuple[str, ...]
    phases: tuple[tuple[str, ...], ...] = ()


def run_plan(request, *, retrievers=None, testers=None, dependency_reviewer=None):
    """Run the deterministic Plan core over host-admitted candidates and routes.

    Candidate generation, semantic goal-fit judgments, current availability,
    retrieval/test callbacks and final outcome evidence remain host supplied.
    No external mutation or durable persistence is performed here.
    """
    if (type(request) is not PlanRequest
            or not all(_text(x) for x in (
                request.goal_bundle_id, request.authority_basis, request.frame_id))
            or not _text_tuple(request.goal_ids, nonempty=True)
            or len(set(request.goal_ids)) != len(request.goal_ids)
            or type(request.candidates) is not tuple or type(request.criteria) is not tuple
            or type(request.work_units) is not tuple or type(request.route_assignments) is not tuple
            or type(request.information_needs) is not tuple
            or not _text_tuple(request.candidate_generation_evidence)
            or len(set(request.candidate_generation_evidence)) != len(request.candidate_generation_evidence)
            or not _text_tuple(request.information_inventory_evidence)
            or len(set(request.information_inventory_evidence)) != len(request.information_inventory_evidence)
            or request.candidate_generation_status not in {"COMPLETE_RELATIVE", "OPEN", "CONFLICT"}
            or request.information_inventory_status not in {"COMPLETE_RELATIVE", "OPEN", "CONFLICT"}
            or (request.candidate_generation_status == "COMPLETE_RELATIVE"
                and not request.candidate_generation_evidence)
            or (request.information_inventory_status == "COMPLETE_RELATIVE"
                and not request.information_inventory_evidence)):
        raise ValueError("PLAN_REQUEST_INVALID")
    validate_capability_snapshot(request.capability_knowledge, require_persisted=True)
    validate_availability_snapshot(request.availability)
    if any(type(row) is not WorkUnit for row in request.work_units):
        raise ValueError("PLAN_WORK_UNITS_INVALID")
    if any(type(row) is not RouteAssignment for row in request.route_assignments):
        raise ValueError("PLAN_ROUTE_ASSIGNMENTS_INVALID")
    if any(type(candidate) is not PlanCandidate for candidate in request.candidates):
        raise ValueError("PLAN_CANDIDATE_INVALID")
    candidate_ids = _unique_ids(request.candidates, "candidate_id", "PLAN_CANDIDATE_IDS_INVALID")
    candidate_set = set(candidate_ids)
    work_keys = tuple((row.candidate_id, row.work_id) for row in request.work_units)
    if (any(not _text(candidate_id) or not _text(work_id) for candidate_id, work_id in work_keys)
            or len(set(work_keys)) != len(work_keys)
            or any(row.candidate_id not in candidate_set for row in request.work_units)
            or any(not all(_text(x) for x in (
                row.operation, row.workload, row.environment, row.evidence_basis))
                for row in request.work_units)):
        raise ValueError("PLAN_WORK_UNIT_INVENTORY_INVALID")
    assignment_keys = tuple((row.candidate_id, row.work_id, row.route_id)
                            for row in request.route_assignments)
    if (any(not all(_text(x) for x in key) for key in assignment_keys)
            or len(set(assignment_keys)) != len(assignment_keys)):
        raise ValueError("PLAN_ROUTE_ASSIGNMENT_KEYS_INVALID")
    work_key_set = set(work_keys)
    if any((candidate_id, work_id) not in work_key_set
           or candidate_id not in candidate_set
           for candidate_id, work_id, _ in assignment_keys):
        raise ValueError("PLAN_ROUTE_ASSIGNMENT_UNKNOWN_WORK")
    frontier = evaluate_frontier(request.candidates, request.criteria)
    if any(candidate.frame_id != request.frame_id for candidate in request.candidates):
        stale_assessments = tuple(
            replace(a, status="STALE", reasons=a.reasons + ("REQUEST_FRAME_MISMATCH",))
            if next(c for c in request.candidates if c.candidate_id == a.candidate_id).frame_id != request.frame_id
            else a for a in frontier.assessments
        )
        stale_comparisons = tuple(
            CandidateComparison(left.candidate_id, right.candidate_id, "STALE",
                                ("REQUEST_FRAME_MISMATCH",))
            for left, right in combinations(request.candidates, 2)
        )
        frontier = replace(
            frontier, status="OPEN", assessments=stale_assessments,
            comparisons=stale_comparisons, certified_frontier=(),
            open_pairs=tuple((c.left_id, c.right_id) for c in stale_comparisons)
        )
    audit = audit_missing_information(request.information_needs,
                                      retrievers=retrievers, testers=testers)
    work_map = {(row.candidate_id, row.work_id): row for row in request.work_units}
    route_fits = tuple(
        replace(
            assess_route_fit(work_map[(assignment.candidate_id, assignment.work_id)],
                             assignment.route_id, request.capability_knowledge,
                             request.availability),
            candidate_id=assignment.candidate_id
        )
        for assignment in request.route_assignments
    )
    possible = set(frontier.possible_frontier)
    grouped = {key: [] for key in work_keys if key[0] in possible}
    for fit in route_fits:
        key = (fit.candidate_id, fit.work_id)
        if key in grouped:
            grouped[key].append(fit.status)
    work_statuses = []
    for candidate_id, work_id in work_keys:
        if candidate_id not in possible:
            continue
        statuses = grouped[(candidate_id, work_id)]
        if "PASS" in statuses:
            status = "PASS"
        elif "CONFLICT" in statuses:
            status = "CONFLICT"
        elif "STALE" in statuses:
            status = "STALE"
        elif "OPEN" in statuses or not statuses:
            status = "OPEN"
        elif statuses and all(item == "FAIL" for item in statuses):
            status = "FAIL"
        else:
            status = "OPEN"
        work_statuses.append((candidate_id, work_id, status))
    final_result = None
    if request.final_plan is not None:
        if (type(request.final_plan) is not FinalPlan
                or request.final_plan.candidate_id not in candidate_set
                or set(request.final_plan.goal_ids) != set(request.goal_ids)):
            raise ValueError("PLAN_FINAL_CANDIDATE_OR_GOAL_BUNDLE_MISMATCH")
        final_result = validate_final_plan(request.final_plan, dependency_reviewer=dependency_reviewer)
        if request.final_plan.candidate_id not in set(frontier.certified_frontier):
            final_result = replace(final_result, status="OPEN", missing_fields=
                final_result.missing_fields + ("candidate_not_in_certified_frontier",))
    reasons = []
    if request.candidate_generation_status != "COMPLETE_RELATIVE":
        reasons.append("CANDIDATE_GENERATION_NOT_CLOSED_RELATIVE")
    if request.information_inventory_status != "COMPLETE_RELATIVE":
        reasons.append("INFORMATION_NEED_INVENTORY_NOT_CLOSED_RELATIVE")
    if audit.status != "COMPLETE_RELATIVE":
        reasons.append("MISSING_INFORMATION_AUDIT_" + audit.status)
    possible_without_work = possible - {candidate_id for candidate_id, _ in work_keys}
    if possible_without_work:
        reasons.extend("WORK_UNIT_INVENTORY_MISSING:" + candidate_id
                       for candidate_id in sorted(possible_without_work))
    if any(status != "PASS" for _, _, status in work_statuses):
        reasons.extend("ROUTE_FIT_" + candidate_id + "/" + work_id + ":" + status
                       for candidate_id, work_id, status in work_statuses if status != "PASS")
    if frontier.status != "CLOSED_RELATIVE":
        reasons.append("CANDIDATE_FRONTIER_" + frontier.status)
    if len(frontier.certified_frontier) == 1 and final_result is None:
        reasons.append("FINAL_ACTIONABLE_PLAN_NOT_SUPPLIED")
    elif final_result is not None and final_result.status != "PASS_RELATIVE":
        reasons.append("FINAL_ACTIONABLE_PLAN_OPEN")
    if (final_result is not None and final_result.dependency_result is not None
            and final_result.dependency_result.status == "CONFLICT"
            or request.candidate_generation_status == "CONFLICT"
            or request.information_inventory_status == "CONFLICT"
            or any(entry.disposition == "CONFLICT" and entry.blocking for entry in audit.entries)
            or any(status == "CONFLICT" for _, _, status in work_statuses)
            or any(item.status == "CONFLICT" for item in frontier.assessments)):
        status = "CONFLICT"
    elif (any(entry.disposition == "AUTHORIZATION_REQUIRED" and entry.blocking
              for entry in audit.entries)
          or any(status == "FAIL" for _, _, status in work_statuses)):
        status = "BLOCKED"
    elif reasons:
        status = "OPEN"
    elif len(frontier.certified_frontier) == 1:
        status = "PLAN_SELECTED_RELATIVE"
    elif len(frontier.certified_frontier) > 1:
        status = "PORTFOLIO_PRESERVED_RELATIVE"
    else:
        status = "NO_ADMISSIBLE_CANDIDATE_RELATIVE"
    return PlanResult(
        status, request.goal_bundle_id, request.goal_ids, request.authority_basis,
        request.frame_id, request.candidate_generation_status,
        request.candidate_generation_evidence, request.information_inventory_status,
        request.information_inventory_evidence, request.capability_knowledge.version,
        request.capability_knowledge.commit, request.availability.version,
        request.availability.basis, frontier, route_fits, tuple(work_statuses),
        audit, final_result, tuple(reasons),
        dependency_phases(request.final_plan) if status == "PLAN_SELECTED_RELATIVE" else ()
    )


def audit_route_assignments(work, routes, knowledge, availability, *, expected_commit, expected_availability_basis=None):
    """Compare declared routes against one explicitly identified persisted basis.

    No automatic retrieval or authorization is implied. Preserve every OPEN
    alternative rather than choosing a route on stale capability knowledge.
    """
    validate_capability_snapshot(knowledge, require_persisted=True)
    validate_availability_snapshot(availability)
    if not _text(expected_commit) or isinstance(routes,(str,bytes)):
        raise ValueError('route audit basis and inventory required')
    routes = tuple(routes)
    if not routes or not _text_tuple(routes) or len(set(routes)) != len(routes):
        raise ValueError('unique route inventory required')
    if expected_availability_basis is not None and not _text(expected_availability_basis):
        raise ValueError("availability basis must be nonblank")
    if expected_commit != knowledge.commit or (expected_availability_basis is not None and expected_availability_basis != availability.basis):
        return {'status':'STALE','basis':knowledge.commit,'expected_commit':expected_commit,'availability_basis':availability.basis,
                'selection_status':'OPEN','fits':(), 'eligible':(), 'unresolved':routes}
    fits = tuple(assess_route_fit(work, r, knowledge, availability) for r in routes)
    eligible = tuple(f.route_id for f in fits if f.status=='PASS')
    unresolved = tuple(f.route_id for f in fits if f.status not in ('PASS','FAIL'))
    return {'status':'OPEN' if unresolved else 'EVALUATED_RELATIVE','basis':knowledge.commit,
            'expected_commit':expected_commit,'availability_basis':availability.basis,
            'selection_status':'ELIGIBLE_ROUTES' if eligible else 'OPEN' if unresolved else 'NO_ELIGIBLE_ROUTE',
            'fits':fits,'eligible':eligible,'unresolved':unresolved}


@dataclass(frozen=True)
class PlanningObservation:
    """Host-observed current state; fingerprint excludes mere attempt counters."""
    basis: str
    fingerprint: str
    evidence: tuple[str, ...]


@dataclass(frozen=True)
class PhasePlan:
    status: str
    observation: PlanningObservation
    assessment: PlanResult | None = None
    plan: FinalPlan | None = None
    phases: tuple[tuple[str, ...], ...] = ()


def plan_phases(observation, request, *, goal_verified=False, **providers):
    """Reassess on the observed basis and derive dependency-ready phase groups.

    goal_verified is an independent host verdict, not a Plan proof. A fresh
    request must be generated for each nonterminal observation. No execution.
    """
    if (type(observation) is not PlanningObservation
            or not _text(observation.basis) or not _text(observation.fingerprint)
            or not _text_tuple(observation.evidence, nonempty=True)
            or type(goal_verified) is not bool):
        raise ValueError("PLANNING_OBSERVATION_INVALID")
    if goal_verified:
        return PhasePlan("COMPLETE_RELATIVE", observation)
    if (type(request) is not PlanRequest or request.frame_id != observation.basis
            or (request.final_plan is not None
                and request.final_plan.evidence_basis != observation.basis)):
        raise ValueError("PLAN_OBSERVATION_BASIS_MISMATCH")
    assessment = run_plan(request, **providers)
    if assessment.status != "PLAN_SELECTED_RELATIVE":
        return PhasePlan(assessment.status, observation, assessment)
    return PhasePlan("READY_RELATIVE", observation, assessment, request.final_plan, assessment.phases)


def dependency_phases(plan):
    """Derive parallel readiness groups from an admitted acyclic work graph."""
    pending = {p.package_id: set(p.dependencies) for p in plan.work_packages}
    outgoing = {key: [] for key in pending}
    for key, deps in pending.items():
        for dep in deps:
            if dep in outgoing:
                outgoing[dep].append(key)
    ready = tuple(sorted(key for key, deps in pending.items() if not deps))
    phases = []
    while ready:
        phases.append(ready)
        next_ready = []
        for key in ready:
            del pending[key]
            for target in outgoing[key]:
                pending[target].remove(key)
                if not pending[target]:
                    next_ready.append(target)
        ready = tuple(sorted(next_ready))
    if pending:
        raise ValueError("PHASE_GRAPH_NOT_ACTIONABLE")
    return tuple(phases)



def run_plan_grounded(goal_result, request, *, sources, **providers):
    """Bind a native Plan request to the reviewed source basis and actual outcomes."""
    from Core.semantic import check_goal_binding
    admission = check_goal_binding(goal_result, sources)
    if (goal_result['status'] != 'CLOSED_RELATIVE'
            or goal_result.get('file_resolution', {}).get('status') == 'OPEN'
            or (goal_result.get('objects_required') and
                goal_result.get('object_resolution', {}).get('status') != 'RESOLVED_RELATIVE')):
        return {'status': 'OPEN', 'next_action': goal_result['next_action'], 'question': goal_result['question'], 'plan': None}
    outcomes = {k for k, v in admission['claims'].items() if v[0] == 'OUTCOME'}
    if type(request) is not PlanRequest or request.goal_bundle_id != admission['basis'] or set(request.goal_ids) != outcomes:
        raise ValueError('PLAN_NOT_BOUND_TO_RECOVERED_GOAL')
    # A source-bound candidate must explicitly account for the actual outcomes,
    # constraints and material context, rather than merely echo the goal IDs.
    # A context PASS means a reasoned disposition, not proven availability.
    prefixes = {'OUTCOME': 'outcome:', 'CONSTRAINT': 'constraint:',
                'STATE': 'context:', 'RESOURCE': 'context:', 'PREFERENCE': 'context:'}
    expected = {prefixes[role] + key: role for key, (role, _) in admission['claims'].items()
                if role in prefixes}
    dispositions = {'STATE': {'PRESERVE', 'REUSE_COMPLETED', 'REVALIDATE', 'SUPERSEDE', 'IRRELEVANT'},
                    'RESOURCE': {'REUSE', 'ALTERNATIVE', 'REPLACE', 'IRRELEVANT'},
                    'PREFERENCE': {'HONOUR', 'TRADE_OFF', 'IRRELEVANT'}}
    if type(request.candidates) is not tuple:
        raise ValueError('PLAN_REQUEST_INVALID')
    candidates = []
    for candidate in request.candidates:
        assess_candidate(candidate)  # preserve the normal input checks
        gates = {gate.gate_id: gate for gate in candidate.gates}
        for gate_id, role in expected.items():
            gate = gates.get(gate_id)
            if gate is None or (gate.status in {'PASS', 'FAIL'} and
                    (admission['basis'] not in gate.evidence_ids or not gate.reason.strip()
                     or (gate.status == 'PASS' and role in dispositions
                         and gate.disposition not in dispositions[role]))):
                gates[gate_id] = Gate(gate_id, 'OPEN', reason='Source-bound disposition missing: ' + role)
        candidates.append(replace(candidate, gates=tuple(gates.values())))
    request = replace(request, candidates=tuple(candidates))
    result = run_plan(request, **providers)
    # Discover existing matching capability routes even when the proposed plan
    # omitted them. Return the options, not an unreviewed execution substitution.
    assigned = {(a.candidate_id, a.work_id, a.route_id) for a in request.route_assignments}
    options = []
    for work in request.work_units:
        route_ids = {c.route_id for c in request.capability_knowledge.claims
                     if work.operation in c.operations}
        for route_id in sorted(route_ids):
            if (work.candidate_id, work.work_id, route_id) not in assigned:
                options.append(replace(assess_route_fit(work, route_id, request.capability_knowledge,
                    request.availability), candidate_id=work.candidate_id))
    blocked_work = {(c, w) for c, w, status in result.work_route_statuses if status != 'PASS'}
    replan = result.status in {'OPEN', 'BLOCKED'} and any(
        fit.status == 'PASS' and (fit.candidate_id, fit.work_id) in blocked_work for fit in options)
    return {'status': 'OPEN' if replan else result.status, 'goal_basis': admission['basis'],
            'plan': result, 'existing_route_options': tuple(options),
            'next_action': 'REPLAN' if replan else None}



def review_work_readiness(packages, *, basis, completion_evidence=None):
    """Explain declared dependency readiness on a named observation basis.

    Evidence maps package IDs to {"basis": ..., "evidence": ...} records.
    A reported current completion is accepted for this projection only if
    all its declared predecessors are also accepted. Stale and inconsistent
    claims stay visible. READY_RELATIVE does not imply resource availability,
    complete dependency discovery, authorization, or permission to execute.
    """
    if not _text(basis):
        raise ValueError("WORK_READINESS_BASIS_REQUIRED")
    rows = tuple(packages)
    graph = validate_work_graph(rows)
    by_id = {p.package_id:p for p in rows}
    evidence = {} if completion_evidence is None else completion_evidence
    if type(evidence) is not dict or set(evidence)-set(by_id):
        raise ValueError("INVALID_WORK_COMPLETION_INVENTORY")
    for item, record in evidence.items():
        if (type(record) is not dict or not _text(record.get("basis"))
                or not _text(record.get("evidence"))):
            raise ValueError("INVALID_WORK_COMPLETION_EVIDENCE")
    accepted = set()
    for item in graph.order:
        row = evidence.get(item)
        if row is not None and row["basis"] == basis and set(by_id[item].dependencies) <= accepted:
            accepted.add(item)
    report = {}
    for item, package in by_id.items():
        row = evidence.get(item)
        pending = tuple(dep for dep in package.dependencies if dep not in accepted)
        current = row is not None and row["basis"] == basis
        if item in accepted:
            status = "COMPLETION_REPORTED_RELATIVE"
        elif current:
            status = "RECONCILE_COMPLETION"
        elif pending:
            status = "WAITING_RELATIVE"
        else:
            status = "READY_RELATIVE"
        report[item] = {"status":status,"pending_predecessors":pending,
                        "missing_predecessors":tuple(d for d in pending if d not in by_id),
                        "completion_evidence":None if row is None else dict(row),
                        "evidence_state":"MISSING" if row is None else "CURRENT" if current else "STALE"}
    return {"basis":basis,"graph_status":graph.status,"cycles":graph.cycles,
            "packages":report,"ready":tuple(k for k,v in report.items() if v["status"]=="READY_RELATIVE"),
            "completed_reported":tuple(k for k in by_id if k in accepted),
            "reconcile":tuple(k for k,v in report.items() if v["status"]=="RECONCILE_COMPLETION"),
            "limitation":"Declared prerequisites and host-reported evidence only; not operational actionability or verified execution."}

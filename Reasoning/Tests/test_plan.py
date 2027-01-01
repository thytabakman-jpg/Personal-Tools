import sys
from dataclasses import replace
import unittest
from fractions import Fraction
from itertools import product

sys.path.insert(0, "/mnt/data")
from Tools.plan import (
    EvidenceRecord, CapabilityClaim, CapabilityKnowledgeSnapshot, RouteAvailability,
    AvailabilitySnapshot, WorkUnit, assess_route_fit, InformationNeed,
    InformationReceipt, audit_missing_information, CapabilityUpdate,
    apply_capability_update, confirm_capability_persistence,
    Gate, Criterion, CriterionValue, PlanCandidate,
    assess_candidate, compare_candidates, evaluate_frontier, select_strategy, StrategySlate, DistinctnessJudgment,
    audit_distinctness, SynthesisCertificate, validate_synthesis_certificate,
    WorkPackage, validate_work_graph, FinalPlan, validate_final_plan,
    DependencyReview, DependencyAudit,
    RouteAssignment, PlanRequest, run_plan, validate_capability_snapshot,
    validate_availability_snapshot,
)

class CapabilityFitTests(unittest.TestCase):
    def setUp(self):
        self.claim = CapabilityClaim(
            "local-file-processing", "COMPUTER", "desktop-python",
            ("process-local-files",), "VERIFIED_RELATIVE", ("e1",),
            ("representative-csv",), ("windows-10",),
            strengths=("local filesystem access",),
            preconditions=("python-installed",)
        )
        self.evidence = EvidenceRecord(
            "e1", "local-file-processing", "REPRESENTATIVE_WORKLOAD_TEST",
            "receipt://test-1", "basis-1", "representative-csv", "windows-10", "PASS"
        )
        self.knowledge = CapabilityKnowledgeSnapshot(
            "1.0", "commit-kb-1", (self.claim,), (self.evidence,)
        )
        self.availability = AvailabilitySnapshot(
            "availability-1", "basis-1",
            (RouteAvailability("desktop-python", "AVAILABLE", True,
                               ("python-installed",), (), ("a1",), "basis-1"),)
        )
        self.work = WorkUnit(
            "candidate-a", "files", "process-local-files", "representative-csv",
            "windows-10", "basis-1", "Windows local file transformation"
        )

    def test_verified_claim_and_live_authorized_route_pass(self):
        result = assess_route_fit(self.work, "desktop-python", self.knowledge, self.availability)
        self.assertEqual(result.status, "PASS")
        self.assertEqual(result.claim_ids, ("local-file-processing",))

    def test_route_fit_retains_candidate_identity(self):
        result = assess_route_fit(self.work, "desktop-python", self.knowledge, self.availability)
        self.assertEqual(result.candidate_id, "candidate-a")

    def test_no_matching_claim_is_open_not_failure(self):
        result = assess_route_fit(self.work, "github-hosted-runner",
                                  self.knowledge, self.availability)
        self.assertEqual(result.status, "OPEN")

    def test_synthetic_test_does_not_cover_representative_workload(self):
        claim = CapabilityClaim(
            "synthetic-only", "COMPUTER", "desktop-python",
            ("process-local-files",), "VERIFIED_RELATIVE", ("e2",),
            ("synthetic-fixture",), ("windows-10",)
        )
        evidence = EvidenceRecord(
            "e2", "synthetic-only", "CONTROLLED_TEST", "fixture-test",
            "basis-1", "synthetic-fixture", "windows-10", "PASS"
        )
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-kb-1", (claim,), (evidence,))
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          knowledge, self.availability).status, "OPEN")

    def test_documentation_alone_does_not_certify_live_workload_fit(self):
        claim = CapabilityClaim(
            "documented-only", "COMPUTER", "desktop-python",
            ("process-local-files",), "DOCUMENTED", ("e3",),
            ("representative-csv",), ("windows-10",)
        )
        evidence = EvidenceRecord(
            "e3", "documented-only", "OFFICIAL_DOCUMENTATION", "docs",
            "basis-1", "representative-csv", "windows-10", "PASS"
        )
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-kb-1", (claim,), (evidence,))
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          knowledge, self.availability).status, "OPEN")

    def test_negative_evidence_blocks_route(self):
        evidence = EvidenceRecord(
            "e1", "local-file-processing", "REPRESENTATIVE_WORKLOAD_TEST",
            "receipt://test-2", "basis-1", "representative-csv", "windows-10", "FAIL"
        )
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-kb-1", (self.claim,), (evidence,))
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          knowledge, self.availability).status, "FAIL")

    def test_conflicting_positive_and_negative_evidence_remains_conflict(self):
        negative = EvidenceRecord(
            "e2", "local-file-processing", "REPRESENTATIVE_WORKLOAD_TEST",
            "receipt://test-2", "basis-1", "representative-csv", "windows-10", "FAIL"
        )
        claim = self.claim
        knowledge = CapabilityKnowledgeSnapshot(
            "1.0", "commit-kb-1", (claim,),
            (self.evidence, negative)
        )
        claim = CapabilityClaim(
            claim.claim_id, claim.system, claim.route_id, claim.operations,
            claim.disposition, ("e1", "e2"), claim.workloads, claim.environments,
            claim.strengths, claim.limitations, claim.preconditions
        )
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-kb-1", (claim,), (self.evidence, negative))
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          knowledge, self.availability).status, "CONFLICT")

    def test_unavailable_route_is_current_failure_not_capability_rewrite(self):
        unavailable = AvailabilitySnapshot(
            "availability-2", "basis-1",
            (RouteAvailability("desktop-python", "UNAVAILABLE", False,
                               (), (), ("a2",), "basis-1"),)
        )
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          self.knowledge, unavailable).status, "FAIL")
        self.assertEqual(self.knowledge.claims[0].disposition, "VERIFIED_RELATIVE")

    def test_evidence_from_another_basis_is_stale(self):
        old_basis_work = WorkUnit(
            "candidate-a", "files", "process-local-files", "representative-csv",
            "windows-10", "basis-2", "Windows local file transformation"
        )
        result = assess_route_fit(old_basis_work, "desktop-python",
                                  self.knowledge, self.availability)
        self.assertEqual(result.status, "STALE")

    def test_missing_availability_is_open(self):
        empty = AvailabilitySnapshot("availability-2", "basis-1", ())
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          self.knowledge, empty).status, "OPEN")

    def test_stale_only_evidence_is_stale(self):
        stale = EvidenceRecord(
            "e1", "local-file-processing", "REPRESENTATIVE_WORKLOAD_TEST",
            "receipt://old", "basis-old", "representative-csv", "windows-10", "PASS", False
        )
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-kb-1", (self.claim,), (stale,))
        self.assertEqual(assess_route_fit(self.work, "desktop-python",
                                          knowledge, self.availability).status, "STALE")

    def test_available_route_requires_evidence_and_permission(self):
        invalid = AvailabilitySnapshot("a", "basis-1", (
            RouteAvailability("desktop-python", "AVAILABLE", True,
                             ("python-installed",), (), (), "basis-1"),
        ))
        with self.assertRaises(ValueError):
            validate_availability_snapshot(invalid)


class MissingInformationTests(unittest.TestCase):
    def test_retrieval_runs_before_test_and_stops_on_current_evidence(self):
        calls = []
        need = InformationNeed(
            "n1", "current runner status", "Changes route choice",
            ("route selection",), retrieval_routes=("github-api",),
            test_routes=("desktop-probe",), escalation="USER_DECISION_REQUIRED"
        )
        def retrieve(item):
            calls.append("retrieve")
            return InformationReceipt(item.need_id, "github-api", "FOUND", "receipt-1",
                                      "runner status", "CURRENT")
        def test(item):
            calls.append("test")
            return InformationReceipt(item.need_id, "desktop-probe", "FOUND", "receipt-2")
        result = audit_missing_information((need,),
            retrievers={"github-api": retrieve}, testers={"desktop-probe": test})
        self.assertEqual(calls, ["retrieve"])
        self.assertEqual(result.entries[0].disposition, "KNOWN_CURRENT")
        self.assertEqual(result.status, "COMPLETE_RELATIVE")

    def test_test_route_is_used_when_retrieval_does_not_find(self):
        need = InformationNeed(
            "n1", "desktop availability", "Changes route feasibility",
            ("route selection",), retrieval_routes=("inventory",),
            test_routes=("probe",)
        )
        result = audit_missing_information((need,),
            retrievers={"inventory": lambda n: InformationReceipt(n.need_id, "inventory", "NOT_FOUND")},
            testers={"probe": lambda n: InformationReceipt(n.need_id, "probe", "FOUND", "test-receipt")}
        )
        self.assertEqual(result.entries[0].disposition, "KNOWN_CURRENT")

    def test_pending_retrieval_prevents_premature_user_question(self):
        need = InformationNeed(
            "n1", "current permissions", "Determines authorization",
            ("execution",), retrieval_routes=("permission-api",),
            escalation="USER_DECISION_REQUIRED"
        )
        result = audit_missing_information((need,))
        self.assertEqual(result.entries[0].disposition, "RETRIEVABLE")
        self.assertEqual(result.status, "ACTIONS_PENDING")

    def test_user_decision_only_after_retrieval_and_test_routes_are_exhausted(self):
        need = InformationNeed(
            "n1", "priority between actors", "Changes goal ordering",
            ("candidate selection",), escalation="USER_DECISION_REQUIRED"
        )
        result = audit_missing_information((need,))
        self.assertEqual(result.entries[0].disposition, "USER_DECISION_REQUIRED")
        self.assertEqual(result.status, "ESCALATION_REQUIRED")

    def test_authorization_escalation_is_separate(self):
        need = InformationNeed(
            "n1", "permission to write", "External mutation requires permission",
            ("repository update",), escalation="AUTHORIZATION_REQUIRED"
        )
        result = audit_missing_information((need,))
        self.assertEqual(result.entries[0].disposition, "AUTHORIZATION_REQUIRED")

    def test_conflicting_receipt_is_not_overwritten_by_later_positive_receipt(self):
        need = InformationNeed(
            "n1", "repository state", "Changes next operation",
            ("plan",), retrieval_routes=("source-a", "source-b")
        )
        result = audit_missing_information((need,), retrievers={
            "source-a": lambda n: InformationReceipt(n.need_id, "source-a", "CONFLICT", "e1"),
            "source-b": lambda n: InformationReceipt(n.need_id, "source-b", "FOUND", "e2")
        })
        self.assertEqual(result.entries[0].disposition, "CONFLICT")
        self.assertEqual(result.status, "OPEN")

    def test_nonmaterial_need_is_not_retrieved(self):
        called = []
        need = InformationNeed("n1", "unused", "No effect", ("none",),
                               retrieval_routes=("r",), material=False)
        result = audit_missing_information((need,),
            retrievers={"r": lambda n: called.append(True)})
        self.assertEqual(called, [])
        self.assertEqual(result.entries[0].disposition, "NOT_NEEDED")

    def test_historical_evidence_remains_actionable_for_currentness(self):
        need = InformationNeed("n1", "runner registration", "Changes route choice",
                               ("runner route",), retrieval_routes=("history",))
        result = audit_missing_information((need,), retrievers={
            "history": lambda n: InformationReceipt(n.need_id, "history", "FOUND",
                                                     "old-receipt", freshness="HISTORICAL")
        })
        self.assertEqual(result.entries[0].disposition, "KNOWN_HISTORICAL")
        self.assertEqual(result.entries[0].next_action, "CHECK_CURRENTNESS")
        self.assertEqual(result.status, "ACTIONS_PENDING")

    def test_nonblocking_gap_does_not_block_audit(self):
        need = InformationNeed("n1", "optional detail", "Does not affect selection",
                               ("formatting",), retrieval_routes=("optional",),
                               blocking=False)
        result = audit_missing_information((need,))
        self.assertEqual(result.entries[0].disposition, "RETRIEVABLE")
        self.assertEqual(result.status, "COMPLETE_RELATIVE")

    def test_unknown_freshness_is_open_not_current(self):
        need = InformationNeed("n1", "host state", "Changes execution route",
                               ("route",), retrieval_routes=("source",))
        result = audit_missing_information((need,), retrievers={
            "source": lambda n: InformationReceipt(n.need_id, "source", "FOUND",
                                                    "unknown-age", freshness="UNKNOWN")
        })
        self.assertEqual(result.entries[0].disposition, "OPEN")
        self.assertEqual(result.status, "OPEN")

    def test_open_receipt_remains_open_not_inaccessible(self):
        need = InformationNeed("n1", "host state", "Changes route selection",
                               ("route",), retrieval_routes=("source",))
        result = audit_missing_information((need,), retrievers={
            "source": lambda n: InformationReceipt(n.need_id, "source", "OPEN", "partial")
        })
        self.assertEqual(result.entries[0].disposition, "OPEN")
        self.assertEqual(result.status, "OPEN")

    def test_invalid_receipt_is_rejected(self):
        need = InformationNeed("n1", "fact", "matters", ("decision",),
                               retrieval_routes=("r",))
        with self.assertRaises(ValueError):
            audit_missing_information((need,), retrievers={"r": lambda n: "found"})


class CapabilityUpdateTests(unittest.TestCase):
    def test_update_preserves_history_and_stales_only_declared_dependents(self):
        e1 = EvidenceRecord("e1", "c1", "CONTROLLED_TEST", "test", "b1",
                            "small", "python", "FAIL")
        c1 = CapabilityClaim("c1", "COMPUTER", "local", ("read",), "OPEN", ("e1",))
        c2 = CapabilityClaim("c2", "PLAN", "plan", ("route",), "DOCUMENTED", ())
        snapshot = CapabilityKnowledgeSnapshot("1.0", "commit-1", (c1, c2), (e1,))
        e2 = EvidenceRecord("e2", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "receipt",
                            "b2", "large", "windows", "PASS")
        update = CapabilityUpdate("c1", e2, "VERIFIED_RELATIVE", "1.1",
                                  "Representative workload passed", ("c2",))
        result = apply_capability_update(snapshot, update)
        self.assertEqual(result.persistence_status, "PENDING_HOST_PERSISTENCE")
        self.assertEqual(result.snapshot.persistence_status, "PENDING_HOST_PERSISTENCE")
        self.assertEqual(result.snapshot.claims[0].evidence_ids, ("e1", "e2"))
        self.assertEqual(result.snapshot.claims[1].disposition, "STALE")
        self.assertEqual(len(result.snapshot.evidence), 2)
        validate_capability_snapshot(result.snapshot)

    def test_pending_update_requires_host_commit_before_route_use(self):
        evidence = EvidenceRecord("e1", "c1", "CONTROLLED_TEST", "test", "b1",
                                  "work", "env", "PASS")
        claim = CapabilityClaim("c1", "COMPUTER", "local", ("read",), "OPEN", ())
        snapshot = CapabilityKnowledgeSnapshot("1.0", "commit-1", (claim,), ())
        update = CapabilityUpdate("c1", evidence, "VERIFIED_RELATIVE", "1.1",
                                  "Controlled test passed")
        pending = apply_capability_update(snapshot, update).snapshot
        with self.assertRaises(ValueError):
            validate_capability_snapshot(pending, require_persisted=True)
        persisted = confirm_capability_persistence(pending, "commit-2")
        validate_capability_snapshot(persisted, require_persisted=True)
        self.assertEqual(persisted.commit, "commit-2")

    def test_contradictory_new_evidence_requires_conflict_disposition(self):
        prior = EvidenceRecord("e1", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "old",
                               "basis", "work", "env", "PASS")
        claim = CapabilityClaim("c1", "COMPUTER", "local", ("read",),
                                "VERIFIED_RELATIVE", ("e1",), ("work",), ("env",))
        snapshot = CapabilityKnowledgeSnapshot("1.0", "commit-1", (claim,), (prior,))
        negative = EvidenceRecord("e2", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "new",
                                  "basis", "work", "env", "FAIL")
        update = CapabilityUpdate("c1", negative, "OPEN", "1.1",
                                  "Contradictory result")
        with self.assertRaises(ValueError):
            apply_capability_update(snapshot, update)
        conflict_update = CapabilityUpdate("c1", negative, "CONFLICT", "1.1",
                                            "Contradictory result")
        result = apply_capability_update(snapshot, conflict_update)
        self.assertEqual(result.snapshot.claims[0].disposition, "CONFLICT")

    def test_inference_cannot_be_promoted_to_verified_relative(self):
        e1 = EvidenceRecord("e1", "c1", "INFERENCE", "model", "b1",
                            "*", "*", "PASS")
        c1 = CapabilityClaim("c1", "CHATGPT", "reasoning", ("reason",), "INFERRED", ())
        snapshot = CapabilityKnowledgeSnapshot("1.0", "commit-1", (c1,), ())
        update = CapabilityUpdate("c1", e1, "VERIFIED_RELATIVE", "1.1",
                                  "Try to promote inference")
        with self.assertRaises(ValueError):
            apply_capability_update(snapshot, update)


class CandidateFrontierTests(unittest.TestCase):
    criteria = (Criterion("quality", "MAX"), Criterion("cost", "MIN"))

    def candidate(self, cid, quality, cost, frame="frame-1", *,
                  gate="PASS", quality_status="PASS", cost_status="PASS"):
        gates = (Gate("goal-fit", gate, ("g-" + cid,) if gate != "OPEN" else ()),)
        values = (
            CriterionValue("quality", quality_status, Fraction(quality) if quality_status == "PASS" else None,
                           ("q-" + cid,) if quality_status == "PASS" else ()),
            CriterionValue("cost", cost_status, Fraction(cost) if cost_status == "PASS" else None,
                           ("c-" + cid,) if cost_status == "PASS" else ()),
        )
        return PlanCandidate(cid, frame, gates, values)

    def test_frontier_preserves_incomparable_candidates_and_removes_dominated(self):
        rows = (self.candidate("a", 3, 3), self.candidate("b", 2, 2),
                self.candidate("c", 1, 5))
        result = evaluate_frontier(rows, self.criteria)
        self.assertEqual(result.status, "CLOSED_RELATIVE")
        self.assertEqual(result.certified_frontier, ("a", "b"))
        self.assertEqual(result.possible_frontier, ("a", "b"))
        self.assertEqual(result.comparisons[0].status, "INCOMPARABLE")

    def test_unknown_criterion_preserves_open_pair(self):
        rows = (self.candidate("a", 3, 3),
                self.candidate("b", 2, 2, cost_status="OPEN"))
        result = evaluate_frontier(rows, self.criteria)
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.certified_frontier, ())
        self.assertEqual(result.open_pairs, (("a", "b"),))

    def test_single_candidate_with_open_criterion_is_not_certified(self):
        result = evaluate_frontier((self.candidate("a", 3, 3, cost_status="OPEN"),), self.criteria)
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.certified_frontier, ())

    def test_hard_gate_failure_rejects_candidate(self):
        rows = (self.candidate("a", 100, 100, gate="FAIL"),
                self.candidate("b", 1, 1))
        result = evaluate_frontier(rows, self.criteria)
        self.assertEqual(result.assessments[0].status, "REJECTED")
        self.assertEqual(result.certified_frontier, ("b",))

    def test_frame_mismatch_is_stale(self):
        result = compare_candidates(self.candidate("a", 1, 1),
                                    self.candidate("b", 2, 2, frame="frame-2"),
                                    self.criteria)
        self.assertEqual(result.status, "STALE")

    def test_exact_rational_values_reject_floats(self):
        bad = PlanCandidate("a", "frame-1", (Gate("g", "PASS", ("e",)),),
                            (CriterionValue("quality", "PASS", 0.1, ("q",)),
                             CriterionValue("cost", "PASS", 1, ("c",))))
        with self.assertRaises(ValueError):
            assess_candidate(bad)

    def test_non_numeric_rational_string_is_rejected(self):
        bad = PlanCandidate("a", "frame-1", (Gate("g", "PASS", ("e",)),),
                            (CriterionValue("quality", "PASS", "not-a-number", ("q",)),
                             CriterionValue("cost", "PASS", 1, ("c",))))
        with self.assertRaises(ValueError):
            assess_candidate(bad)

    def test_exhaustive_two_dimensional_frontier_matches_oracle(self):
        points = tuple(product(range(3), repeat=2))
        for flags in product((False, True), repeat=len(points)):
            chosen = [(str(i), point) for i, (point, flag) in enumerate(zip(points, flags)) if flag]
            rows = tuple(self.candidate(cid, point[0], point[1]) for cid, point in chosen)
            result = evaluate_frontier(rows, self.criteria)
            expected = set()
            for cid, (x, y) in chosen:
                dominated = any(
                    other_id != cid and ox >= x and oy <= y and (ox > x or oy < y)
                    for other_id, (ox, oy) in chosen
                )
                if not dominated:
                    expected.add(cid)
            self.assertEqual(set(result.certified_frontier), expected)


class DistinctnessAndSynthesisTests(unittest.TestCase):
    def test_complete_equivalence_classes(self):
        result = audit_distinctness(("a", "b", "c"), (
            DistinctnessJudgment("a", "b", "SAME"),
            DistinctnessJudgment("a", "c", "DISTINCT"),
            DistinctnessJudgment("b", "c", "DISTINCT"),
        ))
        self.assertEqual(result.status, "CLOSED_RELATIVE")
        self.assertEqual(result.classes, (("a", "b"), ("c",)))

    def test_incomplete_pair_inventory_is_open(self):
        result = audit_distinctness(("a", "b", "c"), (
            DistinctnessJudgment("a", "b", "SAME"),
        ))
        self.assertEqual(result.status, "OPEN")
        self.assertIsNone(result.classes)
        self.assertEqual(len(result.missing_pairs), 2)

    def test_nontransitive_same_claim_conflicts_with_distinct_claim(self):
        result = audit_distinctness(("a", "b", "c"), (
            DistinctnessJudgment("a", "b", "SAME"),
            DistinctnessJudgment("b", "c", "SAME"),
            DistinctnessJudgment("a", "c", "DISTINCT"),
        ))
        self.assertEqual(result.status, "CONFLICT")

    def test_synthesis_requires_joint_pairwise_and_resource_pass(self):
        cert = SynthesisCertificate("s", ("a", "b"), ("a:1", "b:2"),
                                    ("PASS",), ("pair-evidence",),
                                    "OPEN", "", "PASS", "resource-evidence",
                                    "PASS", "gate-evidence")
        self.assertEqual(validate_synthesis_certificate(cert), "OPEN")
        passed = SynthesisCertificate("s", ("a", "b"), ("a:1", "b:2"),
                                      ("PASS",), ("pair-evidence",),
                                      "PASS", "joint-evidence", "PASS",
                                      "resource-evidence", "PASS", "gate-evidence")
        self.assertEqual(validate_synthesis_certificate(passed), "PASS")


class WorkGraphAndFinalPlanTests(unittest.TestCase):
    def test_empty_work_graph_is_open(self):
        self.assertEqual(validate_work_graph(()).status, "OPEN")

    def test_work_graph_topological_order(self):
        result = validate_work_graph((
            WorkPackage("a"), WorkPackage("b", ("a",)), WorkPackage("c", ("b",))
        ))
        self.assertEqual(result.status, "VALID_RELATIVE")
        self.assertEqual(result.order, ("a", "b", "c"))

    def test_work_graph_detects_actual_cycle_component(self):
        result = validate_work_graph((
            WorkPackage("a", ("b",)), WorkPackage("b", ("a",)),
            WorkPackage("c", ("b",))
        ))
        self.assertEqual(result.status, "CYCLE")
        self.assertEqual(result.cycles, (("a", "b"),))

    def test_missing_dependency_is_open(self):
        result = validate_work_graph((WorkPackage("a", ("missing",)),))
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.missing_dependencies, (("a", "missing"),))

    def test_complete_final_plan_passes_relative_validation(self):
        plan = FinalPlan(
            "a", "Use route A", ("goal-1",),
            (WorkPackage("build"), WorkPackage("verify", ("build",))),
            ("operator",), ("local python",), ("milestone-1",),
            ("output hash matches",), ("data loss",), ("restore backup",),
            "frame-1", ("independent output verification",)
        )
        audit = DependencyAudit("a", "frame-1", (
            DependencyReview("build", ("input review",), coverage="COMPLETE_RELATIVE"),
            DependencyReview("verify", ("output review",), ("build",), coverage="COMPLETE_RELATIVE"),
        ))
        self.assertEqual(validate_final_plan(replace(plan, dependency_audit=audit)).status, "PASS_RELATIVE")

    def test_missing_final_plan_fields_remain_open(self):
        plan = FinalPlan("a", "x", ("goal-1",), (), (), (), (), (), (), (), "", ())
        self.assertEqual(validate_final_plan(plan).status, "OPEN")


class DependencyDiscoveryTests(unittest.TestCase):
    def plan(self):
        return FinalPlan("migration", "copy then retire", ("preserve",),
            (WorkPackage("copy"), WorkPackage("verify", ("copy",)),
             WorkPackage("census"), WorkPackage("retire", ("verify",))),
            ("operator",), ("local",), ("done",), ("preserved",), ("broken consumer",),
            ("restore",), "frame", ("hash",))

    def audit(self):
        return DependencyAudit("migration", "frame", tuple(
            DependencyReview(p, ("independent effect review",), deps, coverage="COMPLETE_RELATIVE")
            for p, deps in (("copy", ()), ("verify", ("copy",)), ("census", ()),
                            ("retire", ("copy", "verify", "census")))))

    def test_valid_graph_without_review_is_not_actionable(self):
        result = validate_final_plan(self.plan())
        self.assertEqual(result.work_graph.status, "VALID_RELATIVE")
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.dependency_result.missing_reviews, ("copy", "verify", "census", "retire"))

    def test_independently_discovered_missing_edge(self):
        result = validate_final_plan(self.plan(), dependency_reviewer=lambda p: self.audit())
        self.assertEqual(result.dependency_result.missing_precedence, (("retire", "census"),))
        self.assertEqual(result.status, "OPEN")

    def test_transitive_prerequisite_and_parallel_work_preserved(self):
        p = self.plan()
        p = replace(p, work_packages=p.work_packages[:-1]+(WorkPackage("retire", ("verify", "census")),))
        self.assertEqual(validate_final_plan(p, dependency_reviewer=lambda p: self.audit()).status, "PASS_RELATIVE")

    def test_discovered_missing_job(self):
        p = self.plan()
        p = replace(p, work_packages=tuple(w for w in p.work_packages if w.package_id != "census"))
        a = self.audit(); a = replace(a, reviews=tuple(r for r in a.reviews if r.package_id != "census"))
        self.assertEqual(validate_final_plan(p, dependency_reviewer=lambda p: a).dependency_result.missing_precedence, (("retire", "census"),))

    def test_stale_partial_and_unresolved_evidence(self):
        p = self.plan(); a = self.audit()
        self.assertEqual(validate_final_plan(p, dependency_reviewer=lambda p: replace(a, evidence_basis="old")).dependency_result.status, "STALE")
        self.assertEqual(validate_final_plan(p, dependency_reviewer=lambda p: replace(a, reviews=a.reviews[:-1])).dependency_result.missing_reviews, ("retire",))
        row = replace(a.reviews[0], evidence=(), unresolved=("unknown external reader",))
        result = validate_final_plan(p, dependency_reviewer=lambda p: replace(a, reviews=(row,)+a.reviews[1:]))
        self.assertIn(("copy", "unknown external reader"), result.dependency_result.unresolved)
        self.assertEqual(result.status, "OPEN")

    def test_conflicting_reviews_remain_open(self):
        a = self.audit(); p = replace(self.plan(), dependency_audit=a)
        result = validate_final_plan(p, dependency_reviewer=lambda p: replace(a, reviews=a.reviews[:-1]))
        self.assertEqual(result.dependency_result.status, "CONFLICT")


class IntegratedPlanTests(unittest.TestCase):
    def test_single_candidate_requires_route_and_final_plan(self):
        claim = CapabilityClaim("c1", "COMPUTER", "desktop-python", ("process",),
                                "VERIFIED_RELATIVE", ("e1",), ("work",), ("win",),
                                preconditions=("python",))
        evidence = EvidenceRecord("e1", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "receipt",
                                  "basis", "work", "win", "PASS")
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-1", (claim,), (evidence,))
        availability = AvailabilitySnapshot("av1", "basis", (
            RouteAvailability("desktop-python", "AVAILABLE", True, ("python",), (), ("av",), "basis"),
        ))
        candidate = PlanCandidate("p1", "frame", (Gate("goal", "PASS", ("g",)),), (
            CriterionValue("quality", "PASS", 1, ("q",)),
        ))
        criteria = (Criterion("quality", "MAX"),)
        unit = WorkUnit("p1", "w1", "process", "work", "win", "basis")
        assignment = RouteAssignment("p1", "w1", "desktop-python")
        final_plan = FinalPlan(
            "p1", "process local files", ("goal",), (WorkPackage("do"),),
            ("operator",), ("computer",), ("done",), ("verified output",),
            ("failure",), ("restore",), "frame", ("verify output",),
            dependency_audit=DependencyAudit("p1", "frame", (
                DependencyReview("do", ("input/output review",), coverage="COMPLETE_RELATIVE"),))
        )
        request = PlanRequest(
            goal_bundle_id="goal-bundle-1", goal_ids=("goal",), authority_basis="user-authorized",
            frame_id="frame", candidates=(candidate,), criteria=criteria,
            work_units=(unit,), route_assignments=(assignment,),
            capability_knowledge=knowledge, availability=availability,
            information_needs=(), candidate_generation_status="COMPLETE_RELATIVE",
            candidate_generation_evidence=("generation-receipt",),
            information_inventory_status="COMPLETE_RELATIVE",
            information_inventory_evidence=("inventory-receipt",), final_plan=final_plan
        )
        result = run_plan(request)
        self.assertEqual(result.status, "PLAN_SELECTED_RELATIVE")
        self.assertEqual(result.route_fits[0].status, "PASS")

    def test_multiple_incomparable_plans_are_preserved_as_a_portfolio(self):
        claim = CapabilityClaim("c1", "COMPUTER", "desktop-python", ("process",),
                                "VERIFIED_RELATIVE", ("e1",), ("work",), ("win",),
                                preconditions=("python",))
        evidence = EvidenceRecord("e1", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "receipt",
                                  "basis", "work", "win", "PASS")
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-1", (claim,), (evidence,))
        availability = AvailabilitySnapshot("av1", "basis", (
            RouteAvailability("desktop-python", "AVAILABLE", True, ("python",), (), ("av",), "basis"),
        ))
        def candidate(cid, quality, cost):
            return PlanCandidate(cid, "frame", (Gate("goal", "PASS", ("g-" + cid,)),), (
                CriterionValue("quality", "PASS", quality, ("q-" + cid,)),
                CriterionValue("cost", "PASS", cost, ("c-" + cid,)),
            ))
        candidates = (candidate("a", 3, 5), candidate("b", 2, 2))
        units = (
            WorkUnit("a", "w1", "process", "work", "win", "basis"),
            WorkUnit("b", "w1", "process", "work", "win", "basis"),
        )
        assignments = (
            RouteAssignment("a", "w1", "desktop-python"),
            RouteAssignment("b", "w1", "desktop-python"),
        )
        request = PlanRequest(
            goal_bundle_id="bundle", goal_ids=("goal",), authority_basis="authorized",
            frame_id="frame", candidates=candidates,
            criteria=(Criterion("quality", "MAX"), Criterion("cost", "MIN")),
            work_units=units, route_assignments=assignments,
            capability_knowledge=knowledge, availability=availability,
            candidate_generation_status="COMPLETE_RELATIVE",
            candidate_generation_evidence=("generation",),
            information_inventory_status="COMPLETE_RELATIVE",
            information_inventory_evidence=("inventory",)
        )
        result = run_plan(request)
        self.assertEqual(result.status, "PORTFOLIO_PRESERVED_RELATIVE")
        self.assertEqual(result.frontier.certified_frontier, ("a", "b"))
        self.assertEqual(result.capability_knowledge_commit, "commit-1")

    def test_request_frame_change_reopens_old_candidate(self):
        claim = CapabilityClaim("c1", "COMPUTER", "desktop-python", ("process",),
                                "VERIFIED_RELATIVE", ("e1",), ("work",), ("win",),
                                preconditions=("python",))
        evidence = EvidenceRecord("e1", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "receipt",
                                  "basis", "work", "win", "PASS")
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-1", (claim,), (evidence,))
        availability = AvailabilitySnapshot("av1", "basis", (
            RouteAvailability("desktop-python", "AVAILABLE", True, ("python",), (), ("av",), "basis"),
        ))
        candidate = PlanCandidate("a", "old-frame", (Gate("goal", "PASS", ("g",)),), (
            CriterionValue("quality", "PASS", 1, ("q",)),
        ))
        request = PlanRequest(
            goal_bundle_id="bundle", goal_ids=("goal",), authority_basis="authorized",
            frame_id="new-frame", candidates=(candidate,),
            criteria=(Criterion("quality", "MAX"),),
            work_units=(WorkUnit("a", "w", "process", "work", "win", "basis"),),
            route_assignments=(RouteAssignment("a", "w", "desktop-python"),),
            capability_knowledge=knowledge, availability=availability,
            candidate_generation_status="COMPLETE_RELATIVE",
            candidate_generation_evidence=("generation",),
            information_inventory_status="COMPLETE_RELATIVE",
            information_inventory_evidence=("inventory",)
        )
        result = run_plan(request)
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.frontier.assessments[0].status, "STALE")

    def test_missing_assignment_keeps_plan_open(self):
        claim = CapabilityClaim("c1", "COMPUTER", "desktop-python", ("process",),
                                "VERIFIED_RELATIVE", ("e1",), ("work",), ("win",),
                                preconditions=("python",))
        evidence = EvidenceRecord("e1", "c1", "REPRESENTATIVE_WORKLOAD_TEST", "receipt",
                                  "basis", "work", "win", "PASS")
        knowledge = CapabilityKnowledgeSnapshot("1.0", "commit-1", (claim,), (evidence,))
        availability = AvailabilitySnapshot("av1", "basis", (
            RouteAvailability("desktop-python", "AVAILABLE", True, ("python",), (), ("av",), "basis"),
        ))
        candidate = PlanCandidate("p1", "frame", (Gate("goal", "PASS", ("g",)),), (
            CriterionValue("quality", "PASS", 1, ("q",)),
        ))
        request = PlanRequest(
            goal_bundle_id="goal-bundle-1", goal_ids=("goal",), authority_basis="user-authorized",
            frame_id="frame", candidates=(candidate,),
            criteria=(Criterion("quality", "MAX"),),
            work_units=(WorkUnit("p1", "w1", "process", "work", "win", "basis"),),
            route_assignments=(), capability_knowledge=knowledge, availability=availability,
            information_needs=(), candidate_generation_status="COMPLETE_RELATIVE",
            candidate_generation_evidence=("generation-receipt",),
            information_inventory_status="COMPLETE_RELATIVE",
            information_inventory_evidence=("inventory-receipt",), final_plan=None
        )
        result = run_plan(request)
        self.assertEqual(result.status, "OPEN")
        self.assertIn(("p1", "w1", "OPEN"), result.work_route_statuses)

class StrategicSelectionTests(unittest.TestCase):
    def route(self, name, cost, *, basis="b", authority="PASS", not_exhausted="PASS", quality=1):
        gates = tuple(Gate(k, v, ("fixture",) if v != "OPEN" else ()) for k, v in (
            ("coverage", "PASS"), ("authority", authority), ("protection", "PASS"),
            ("inputs", "PASS"), ("not_exhausted", not_exhausted)))
        return PlanCandidate(name, basis, gates, (CriterionValue("cost", "PASS", cost, ("fixture",)),
            CriterionValue("quality", "PASS", quality, ("fixture",))))

    def select(self, *routes, slate=None):
        if slate is None:
            slate = StrategySlate("b", routes, ("review-record",))
        return select_strategy(routes, (Criterion("cost", "MIN"), Criterion("quality", "MAX")),
            basis="b", slate_evidence=slate)

    def test_slate_is_bound_to_reviewed_candidate_records(self):
        a, b = self.route("a", 0), self.route("b", 1)
        self.assertEqual(self.select(a, b, slate="reviewed")["status"], "OPEN")
        self.assertEqual(self.select(a, b, slate=StrategySlate("b", (b, a), ("e",)))["selected"], "a")
        for slate in (StrategySlate("old", (a, b), ("e",)),
                      StrategySlate("b", (a,), ("e",)),
                      StrategySlate("b", (a, self.route("b", 3)), ("e",)),
                      StrategySlate("b", (a, b), ("e",), ("missing-rival",))):
            self.assertEqual(self.select(a, b, slate=slate)["status"], "OPEN")
        with self.assertRaisesRegex(ValueError, "DUPLICATE_CANDIDATE"):
            self.select(a, b, slate=StrategySlate("b", (a, a, b), ("e",)))

    def test_direct_and_order_invariance(self):
        direct, full = self.route("direct", 0), self.route("full", 50)
        self.assertEqual(self.select(direct, full)["selected"], "direct")
        self.assertEqual(self.select(full, direct)["selected"], "direct")

    def test_more_work_can_be_valuable_or_incomparable(self):
        self.assertEqual(self.select(self.route("cheap", 1), self.route("deep", 2, quality=2))["status"], "OPEN")
        self.assertEqual(self.select(self.route("cheap", 1), self.route("better", 1, quality=2))["selected"], "better")

    def test_unknown_and_incomplete_slate_remain_open(self):
        route = self.route("known", 1)
        self.assertEqual(self.select(route, slate="")["status"], "OPEN")
        self.assertEqual(self.select(route, self.route("unknown", 0, authority="OPEN"))["status"], "OPEN")

    def test_switch_after_exhaustion_and_preserve_authority(self):
        self.assertEqual(self.select(self.route("exhausted", 0, not_exhausted="FAIL"),
            self.route("unapproved", 0, authority="FAIL"), self.route("alternative", 2))["selected"], "alternative")

    def test_stale_and_incomplete_gates_rejected(self):
        with self.assertRaisesRegex(ValueError, "CURRENT_BASIS"):
            self.select(self.route("stale", 0, basis="old"))
        with self.assertRaisesRegex(ValueError, "GATE_INVENTORY"):
            self.select(replace(self.route("missing", 0), gates=()))

    def test_tied_routes_not_selected_by_order(self):
        self.assertEqual(self.select(self.route("one", 1), self.route("two", 1))["status"], "OPEN")

if __name__ == "__main__":
    unittest.main()

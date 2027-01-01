import unittest
from Tools import plan as p
from ICC.icc import PhaseReview, run_adaptive_plan


def observation(n, fingerprint=None):
    return p.PlanningObservation(f"basis-{n}", fingerprint or f"state-{n}", (f"e-{n}",))


def request(obs, packages, authority="approved"):
    b = obs.basis
    claim = p.CapabilityClaim("c", "COMPUTER", "local", ("process",),
                              "VERIFIED_RELATIVE", ("e",), ("work",), ("win",))
    evidence = p.EvidenceRecord("e", "c", "REPRESENTATIVE_WORKLOAD_TEST",
                                "receipt", b, "work", "win", "PASS")
    knowledge = p.CapabilityKnowledgeSnapshot("1", "commit", (claim,), (evidence,))
    availability = p.AvailabilitySnapshot("1", b, (
        p.RouteAvailability("local", "AVAILABLE", True, (), (), ("av",), b),))
    candidate = p.PlanCandidate("p", b, (p.Gate("goal", "PASS", ("g",)),), (
        p.CriterionValue("quality", "PASS", 1, ("q",)),))
    graph = tuple(p.WorkPackage(k, deps) for k, deps in packages)
    final = p.FinalPlan("p", "process", ("goal",), graph, ("operator",), ("local",),
        ("done",), ("verified",), ("failure",), ("recover",), b, ("verify",),
        dependency_audit=p.DependencyAudit("p", b, tuple(
            p.DependencyReview(k, ("review",), required_predecessors=deps,
                               coverage="COMPLETE_RELATIVE") for k, deps in packages)))
    units = tuple(p.WorkUnit("p", k, "process", "work", "win", b) for k, _ in packages)
    routes = tuple(p.RouteAssignment("p", k, "local") for k, _ in packages)
    return p.PlanRequest("bundle", ("goal",), authority, b, (candidate,),
        (p.Criterion("quality", "MAX"),), units, routes, knowledge, availability,
        candidate_generation_status="COMPLETE_RELATIVE", candidate_generation_evidence=("g",),
        information_inventory_status="COMPLETE_RELATIVE", information_inventory_evidence=("i",),
        final_plan=final)


class AdaptivePlanTests(unittest.TestCase):
    def run_case(self, graphs, *, done_at=None, admit=lambda *a: True,
                 fingerprint=None, max_phases=12, review_status="PASS", authority="approved",
                 execute=None, review=None):
        count = [0]
        dispatched, events = [], []
        def dispatch(revision, phase):
            dispatched.append(phase)
            if execute is not None:
                return execute(revision, phase)
            count[0] += 1
            return (count[0], phase)
        def review_default(revision, phase, receipt):
            return PhaseReview(review_status, observation(count[0], fingerprint), "verified receipt")
        result = run_adaptive_plan(plan_api=p, goal_bundle_id="bundle", goal_ids=("goal",),
            authority_basis="approved", observe=lambda: observation(0, fingerprint),
            request_plan=lambda obs, revisions, reviews: request(obs, graphs[min(count[0], len(graphs)-1)], authority),
            verify_goal=lambda obs, receipts: (done_at is not None and count[0] >= done_at, "goal review"),
            admit_phase=admit, execute_phase=dispatch, review_phase=review or review_default,
            max_phases=max_phases, checkpoint=lambda event, payload: events.append(event))
        return result, dispatched, events

    def test_parallel_ready_groups(self):
        obs = observation(0)
        revision = p.plan_phases(obs, request(obs, [("a", ()), ("b", ()), ("c", ("a", "b"))]))
        self.assertEqual(revision.phases, (("a", "b"), ("c",)))
        self.assertEqual(revision.assessment.phases, revision.phases)

    def test_replan_changes_remaining_route(self):
        r, calls, events = self.run_case([[ ("a", ()), ("old", ("a",)) ],
                                         [("new", ()), ("last", ("new",))], [("last", ())]], done_at=3)
        self.assertEqual(calls, [("a",), ("new",), ("last",)])
        self.assertEqual(r.status, "COMPLETE_RELATIVE")
        self.assertEqual(len(r.revisions), 4)
        self.assertEqual(events.count("DISPATCH_INTENT"), 3)

    def test_retain_route(self):
        r, calls, _ = self.run_case([[ ("a", ()), ("b", ("a",)) ], [("b", ())]], done_at=2)
        self.assertEqual(calls, [("a",), ("b",)])
        self.assertEqual(r.status, "COMPLETE_RELATIVE")

    def test_early_completion(self):
        r, calls, _ = self.run_case([[ ("a", ()), ("b", ("a",)) ]], done_at=1)
        self.assertEqual(calls, [("a",)])
        self.assertEqual(r.revisions[-1].status, "COMPLETE_RELATIVE")

    def test_failed_phase_replans(self):
        r, calls, _ = self.run_case([[ ("a", ()) ], [("repair", ())]], done_at=2, review_status="FAIL")
        self.assertEqual(calls, [("a",), ("repair",)])
        self.assertEqual(r.reviews[0].status, "FAIL")

    def test_unchanged_state_stops_replay(self):
        r, calls, _ = self.run_case([[ ("a", ()) ]], fingerprint="same")
        self.assertEqual(r.status, "OPEN")
        self.assertEqual(len(calls), 1)

    def test_scope_and_budget(self):
        for kwargs, status in [({"authority":"other"}, "BLOCKED"), ({"admit":lambda *a: False}, "BLOCKED"), ({"max_phases":0}, "BUDGET")]:
            r, calls, _ = self.run_case([[ ("a", ()) ]], **kwargs)
            self.assertEqual(r.status, status)
            self.assertFalse(calls)

    def test_budget_replans_before_stopping(self):
        r, calls, _ = self.run_case([[ ("a", ()) ], [("new", ())]], max_phases=1)
        self.assertEqual(r.status, "BUDGET")
        self.assertEqual(r.revisions[-1].phases, (("new",),))

    def test_stale_basis_rejected(self):
        with self.assertRaisesRegex(ValueError, "BASIS_MISMATCH"):
            p.plan_phases(observation(1), request(observation(0), [("a", ())]))

    def test_conflicting_evidence_blocks(self):
        r, calls, _ = self.run_case([[ ("a", ()) ]], review_status="CONFLICT")
        self.assertEqual(r.status, "CONFLICT")
        self.assertEqual(len(calls), 1)

    def test_dispatch_exception_never_replayed(self):
        def fail(*args):
            raise RuntimeError("unknown external effect")
        r, calls, events = self.run_case([[ ("a", ()) ]], execute=fail)
        self.assertEqual(r.status, "BLOCKED")
        self.assertEqual(len(calls), 1)
        self.assertEqual(events[-1], "DISPATCH_INTENT")

    def test_stale_phase_review_blocks(self):
        r, calls, _ = self.run_case([[ ("a", ()) ]], review=lambda *a: PhaseReview("PASS", observation(0), "stale"))
        self.assertEqual(r.status, "BLOCKED")
        self.assertEqual(len(calls), 1)

import json
import tempfile
import unittest
from pathlib import Path
from Infrastructure.Maintenance.portfolio_feedback import collect_feedback, plan_snapshot, ROUTE, SCOPE
from Tools.plan import AvailabilitySnapshot, WorkUnit, assess_route_fit


class FeedbackTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name)
        self.job = "project-example"
        self.target = {"id": self.job, "repository": "Example", "commit": "a"*40,
                       "operation": "example-preflight", "route": ROUTE}
        self.projects = {self.job: self.target}
        self.operations = {"example-preflight": ("Example", ("test.js",))}
        self.summary = {"source_commit": "b"*40, "fingerprint": "c"*64,
                        "status": "PASS", "attempts": 1, "run_id": "123"}
        self.state = {"jobs": {self.job: self.summary}}
        self.receipt = {**self.summary, "job": self.job, "target": self.target,
                        "details": {"target": self.target, "scope": SCOPE,
                                    "source_sha256": {"test.js": "d"*64}}}
        self.fingerprints = {self.job: "c"*64}

    def collect(self):
        (self.path / (self.job + ".json")).write_text(json.dumps(self.receipt))
        return collect_feedback(self.path, self.state, self.fingerprints, self.projects, self.operations)

    def test_pinned_feedback_is_deterministic_and_not_live_availability(self):
        a = self.collect()
        self.assertEqual(a, self.collect())
        self.assertEqual(a["rows"][self.job]["status"], "RECORDED")
        self.assertEqual(a["rows"][self.job]["availability"], "UNKNOWN")

    def test_changed_input_is_stale(self):
        self.fingerprints[self.job] = "e"*64
        self.assertEqual(self.collect()["rows"][self.job]["status"], "STALE")

    def test_mismatched_receipt_not_admitted(self):
        self.receipt["status"] = "FAIL"
        self.assertEqual(self.collect()["rows"][self.job]["status"], "OPEN")

    def test_incomplete_proof_not_admitted(self):
        self.receipt["details"]["source_sha256"] = {}
        self.assertEqual(self.collect()["rows"][self.job]["status"], "OPEN")

    def test_plan_requires_authenticated_run_and_current_availability(self):
        feedback = self.collect()
        self.assertEqual(plan_snapshot(feedback, state_commit="f"*40, verified_runs={}).claims, ())
        snapshot = plan_snapshot(feedback, state_commit="f"*40, verified_runs={"123": "b"*40})
        work = WorkUnit("candidate", self.job, "example-preflight", "Example@"+"a"*40,
                        "public-linux", "c"*64)
        fit = assess_route_fit(work, ROUTE, snapshot, AvailabilitySnapshot("1", "now", ()))
        self.assertEqual(fit.status, "OPEN")
        self.assertIn("CURRENT_AVAILABILITY_NOT_CHECKED", fit.reasons)

    def test_no_cross_workload_promotion(self):
        snapshot = plan_snapshot(self.collect(), state_commit="f"*40, verified_runs={"123": "b"*40})
        work = WorkUnit("candidate", self.job, "full-tests", "Example@"+"a"*40,
                        "public-linux", "c"*64)
        self.assertEqual(assess_route_fit(work, ROUTE, snapshot, AvailabilitySnapshot("1", "now", ())).status, "OPEN")

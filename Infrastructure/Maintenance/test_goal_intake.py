import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from Infrastructure.Maintenance.goal_intake import generate_intake
from Infrastructure.Maintenance.portfolio_feedback import ROUTE
from Tools.plan import (CapabilityKnowledgeSnapshot, CapabilityClaim, EvidenceRecord,
                        AvailabilitySnapshot, RouteAvailability)


class GoalIntakeTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.goals = [{"id": "g", "revision": "r", "lane": "Ready",
                       "closed": False, "complete": False}]
        self.binding = {"goal_id": "g", "goal_revision": "r", "job_id": "project-test",
                        "repository": "PaperForge", "operation": "paperforge-regression-preflight",
                        "authorized": True}
        self.heads = {"PaperForge": {"visibility": "public", "commit": "a"*40}}
        self.target = {"id": "project-test", "repository": "PaperForge", "commit": "a"*40,
                       "operation": "paperforge-regression-preflight", "route": ROUTE}
        self.knowledge = CapabilityKnowledgeSnapshot("v", "c"*40,
            (CapabilityClaim("claim", "GITHUB", ROUTE, (self.target["operation"],),
             "VERIFIED_RELATIVE", ("e",), ("PaperForge@"+"a"*40,), ("public-linux",)),),
            (EvidenceRecord("e", "claim", "CONTROLLED_TEST", "receipt", "f"*64,
             "PaperForge@"+"a"*40, "public-linux", "PASS"),))
        self.availability = AvailabilitySnapshot("v", "now", (
            RouteAvailability(ROUTE, "AVAILABLE", True, evidence_ids=("route-e",), basis="now"),))
        self.state = {"jobs": {}}
        self.runs = {}

    def run_intake(self, existing=(), bindings=None):
        with patch("Infrastructure.Maintenance.goal_intake.project_fingerprint", return_value="f"*64):
            return generate_intake(self.root, self.goals, [self.binding] if bindings is None else bindings,
                                   self.heads, existing, self.state, self.knowledge,
                                   self.availability, self.runs, execution_python="3.12.12")

    def test_generate_uses_native_plan_and_public_projection(self):
        result = self.run_intake()
        self.assertEqual(result["dispositions"][0]["status"], "GENERATED")
        self.assertEqual(result["manifest"]["jobs"], [self.target])
        self.assertNotIn("goal_id", result["manifest"]["jobs"][0])

    def test_existing_exact_verified_result_not_regenerated(self):
        row = {"fingerprint": "f"*64, "status": "PASS", "source_commit": "c"*40,
               "run_id": "123", "attempts": 1}
        self.state = {"jobs": {"project-test": row},
                      "route_feedback": {"rows": {"project-test": {**row, "status": "RECORDED",
                       "outcome": "PASS", "target": self.target}}}}
        self.runs = {"123": "c"*40}
        self.assertEqual(self.run_intake([self.target])["dispositions"][0]["status"], "SATISFIED")
        self.runs = {}
        self.assertEqual(self.run_intake([self.target])["dispositions"][0]["status"], "ENROLLED")

    def test_shared_target_not_duplicated(self):
        self.goals.append({**self.goals[0], "id": "g2"})
        result = self.run_intake(bindings=[self.binding, {**self.binding, "goal_id": "g2",
                                                        "job_id": "project-second"}])
        self.assertEqual(len(result["manifest"]["jobs"]), 1)
        self.assertEqual(result["dispositions"][1]["status"], "ENROLLED")

    def test_hold_unknown_availability(self):
        self.availability = AvailabilitySnapshot("v", "now", ())
        self.assertEqual(self.run_intake()["dispositions"][0]["status"], "OPEN")
        self.assertEqual(self.run_intake()["manifest"]["jobs"], [])

    def test_hold_changed_goal_and_private_source(self):
        self.goals[0]["revision"] = "changed"
        self.assertEqual(self.run_intake()["dispositions"][0]["reason"], "GOAL_CHANGED_REVIEW_BINDING")
        self.goals[0]["revision"] = "r"
        self.heads["PaperForge"]["visibility"] = "private"
        self.assertEqual(self.run_intake()["manifest"]["jobs"], [])

    def test_closed_blocked_backlog_and_unbound_goals_not_dispatched(self):
        for lane in ("Blocked", "Backlog"):
            self.goals[0]["lane"] = lane
            self.assertEqual(self.run_intake()["dispositions"][0]["status"], "DEFERRED")
        self.goals[0]["lane"] = "Ready"
        self.assertEqual(self.run_intake(bindings=[])["dispositions"][0]["status"], "OPEN")

    def test_existing_private_fields_never_exported(self):
        with self.assertRaises(ValueError):
            self.run_intake([{**self.target, "private_note": "do not publish"}])

    def test_changed_pin_does_not_overwrite_existing_job(self):
        self.heads["PaperForge"]["commit"] = "b"*40
        result = self.run_intake([self.target])
        self.assertEqual(result["dispositions"][0]["reason"], "EXISTING_JOB_PIN_OR_SCOPE_CHANGED")
        self.assertEqual(result["manifest"]["jobs"], [self.target])


if __name__ == "__main__":
    unittest.main()

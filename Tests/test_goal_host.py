import unittest
from Tools.goal_host import assess_observations, make_discovery


class GoalHostBridgeTests(unittest.TestCase):
    def payload(self, disposition="MATCH", coverage="COMPLETE_RELATIVE"):
        return {"needs": [{"id": "map", "description": "Central routing map",
                           "object_type": "FILE", "role": "TARGET"}],
                "candidates": [{"need_id": "map", "object_id": "file-id",
                                "object_type": "FILE", "locator": "/Map.md",
                                "disposition": disposition, "evidence": "Read actual file",
                                "accessible": True}],
                "searched": ["Library search and file read"], "scope": "Library map",
                "coverage": coverage}

    def test_receipt_is_native_assessment(self):
        result = assess_observations(self.payload())
        self.assertEqual(result["status"], "RESOLVED_RELATIVE")
        self.assertEqual(result["relevant_objects"][0].locator, "/Map.md")

    def test_related_and_failed_search_remain_open(self):
        self.assertEqual(assess_observations(self.payload("RELATED"))["status"], "OPEN")
        self.assertEqual(assess_observations(self.payload(coverage="OPEN"))["status"], "OPEN")

    def test_host_provider_is_invoked_with_prior_report(self):
        seen = []
        def host(s, g, p):
            seen.append((s, g, p))
            return self.payload()
        discover = make_discovery(host)
        self.assertEqual(discover(("s",), {"goal": "g"}, {"prior": 1}).needs[0].id, "map")
        self.assertEqual(seen, [(("s",), {"goal": "g"}, {"prior": 1})])

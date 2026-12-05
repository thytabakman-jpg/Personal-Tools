import unittest
from Tools.goal import recover_goal, recover_goal_configured

class GoalTests(unittest.TestCase):
    def test_no_evidence_remains_open(self):
        self.assertEqual(recover_goal([]).status, "OPEN")

    def test_missing_mt_is_not_bypassed(self):
        result = recover_goal_configured([], None)
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.blocker, "MT_PREREQUISITE_REQUIRED")

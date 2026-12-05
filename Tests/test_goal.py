import unittest
from itertools import product
from Tools.goal import GoalCandidate, GoalMTReceipt, GoalObject, recover_goal, recover_goal_configured

class GoalTests(unittest.TestCase):
    def test_no_evidence_remains_open(self):
        self.assertEqual(recover_goal([]).status, "OPEN")

    def test_missing_mt_is_not_bypassed(self):
        result = recover_goal_configured([], None)
        self.assertEqual(result.status, "OPEN")
        self.assertEqual(result.blocker, "MT_PREREQUISITE_REQUIRED")


class GoalCandidateCoverageTests(unittest.TestCase):
    def setUp(self):
        self.goal = GoalObject("tool", "predict integer squares", "finite integer domain", "exact")
        self.other = GoalObject("tool", "predict parity", "finite integer domain", "exact")

    def row(self, key, *, typed=True, grounded=True, goal=None):
        return GoalCandidate(key, goal or self.goal, evidence=("explicit task statement",),
                             grounded=grounded, authority_typed=typed, determinate_enough=True)

    def test_declared_inventory_uses_ids_before_admission(self):
        for typed, grounded in product((False, True), repeat=2):
            row = self.row("a", typed=typed, grounded=grounded)
            result = recover_goal([row], expected_candidate_ids=["a"])
            self.assertEqual(result.coverage.status, "MATCHED_DECLARED_SET")
            self.assertEqual(result.status == "CLOSED_RELATIVE", typed and grounded)
            self.assertEqual(result.rejected_candidate_ids, () if typed and grounded else ("a",))

    def test_unexamined_alternative_blocks_declared_frame_only(self):
        row = self.row("a")
        local = recover_goal([row])
        self.assertEqual(local.status, "CLOSED_RELATIVE")
        self.assertEqual(local.coverage.status, "UNDECLARED")
        partial = recover_goal([row], expected_candidate_ids=("a", "b"))
        self.assertEqual(partial.status, "OPEN")
        self.assertEqual(partial.blocker, "GOAL_CANDIDATE_FRAME_MISMATCH")
        self.assertEqual(partial.coverage.missing_ids, ("b",))
        self.assertEqual(partial.admitted_candidate_ids, ("a",))
        self.assertIsNone(partial.active_goal)
        complete = recover_goal([row, self.row("b", goal=self.other)],
                                expected_candidate_ids=("a", "b"))
        self.assertEqual(complete.coverage.status, "MATCHED_DECLARED_SET")
        self.assertEqual(complete.blocker, "PLURAL_GOVERNING_GOALS")

    def test_all_small_id_frames_against_membership_oracle(self):
        keys = ("a", "bb", "c")
        frames = [tuple(k for k, present in zip(keys, flags) if present)
                  for flags in product((False, True), repeat=len(keys))]
        for expected, actual in product(frames, repeat=2):
            r = recover_goal((self.row(k) for k in reversed(actual)),
                             expected_candidate_ids=iter(expected))
            self.assertEqual(r.coverage.missing_ids, tuple(k for k in expected if k not in actual))
            self.assertEqual(r.coverage.unexpected_ids, tuple(k for k in actual if k not in expected))
            self.assertEqual(r.coverage.status, "MATCHED_DECLARED_SET" if actual == expected else "MISMATCH")
            self.assertEqual(r.status == "CLOSED_RELATIVE", bool(actual) and actual == expected)

    def test_mt_gate_and_identity_conflict_are_preserved(self):
        def not_read():
            self.fail("An unmet MT prerequisite must not consume the candidate provider.")
            yield
        blocked = recover_goal_configured(not_read(), None, expected_candidate_ids=("a",))
        self.assertEqual(blocked.coverage.status, "NOT_EVALUATED")
        receipt_fixture = GoalMTReceipt(evidence=("test fixture",))
        mismatch = recover_goal_configured([self.row("a")], receipt_fixture,
                                           expected_candidate_ids=("a", "b"))
        self.assertEqual(mismatch.coverage.missing_ids, ("b",))
        self.assertEqual(mismatch.blocker, "GOAL_CANDIDATE_FRAME_MISMATCH")
        self.assertIn("MT_PREFLIGHT:OPEN", mismatch.evidence)
        conflict = recover_goal([self.row("a"), self.row("a", goal=self.other)],
                                expected_candidate_ids=("a",))
        self.assertEqual(conflict.status, "CONFLICT")
        self.assertIsNone(conflict.active_goal)

    def test_rejects_bare_text_expected_ids(self):
        with self.assertRaisesRegex(ValueError, "CANDIDATE_ID_COLLECTION_REQUIRED"):
            recover_goal([self.row("a")], expected_candidate_ids="a")

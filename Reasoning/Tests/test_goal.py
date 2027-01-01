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


class ParentCoverageTests(unittest.TestCase):
    def test_or_routes_do_not_borrow_each_others_coverage(self):
        from Tools.goal import audit_parent_coverage
        basis = dict(required=("product", "verification"), retained=(),
                     child_coverage={"build": ("product",), "test": ("verification",)})
        self.assertEqual(audit_parent_coverage(**basis, routes=[("build",), ("test",)]),
                         {"status": "GAP", "missing_by_route": (("verification",), ("product",)), "sufficiency": "OPEN"})
        self.assertEqual(audit_parent_coverage(**basis, routes=[("build", "test")])["status"], "COVERED_IN_DECLARATIONS")
        basis["retained"] = ("verification",)
        self.assertEqual(audit_parent_coverage(**basis, routes=[("build",)])["sufficiency"], "OPEN")
        with self.assertRaises(ValueError):
            audit_parent_coverage(**basis, routes=[("unknown",)])

    def test_all_two_dimension_routes_against_oracle(self):
        from Tools.goal import audit_parent_coverage
        dimensions = ("a", "b")
        subsets = [tuple(d for d, f in zip(dimensions, flags) if f) for flags in product((False, True), repeat=2)]
        for retained, x, y in product(subsets, repeat=3):
            for routes in (((),), (("x",), ("y",)), (("x", "y"),)):
                r = audit_parent_coverage(required=dimensions, retained=retained, child_coverage={"x":x,"y":y}, routes=routes)
                oracle = tuple(tuple(d for d in dimensions if d not in retained and
                    not ("x" in route and d in x) and not ("y" in route and d in y)) for route in routes)
                self.assertEqual(r["missing_by_route"], oracle)
                self.assertEqual(r["status"], "GAP" if any(oracle) else "COVERED_IN_DECLARATIONS")


class GoalProgressValidityTests(unittest.TestCase):
    def test_invalid_coordinates_cannot_certify_progress(self):
        from Tools.goal import audit_goal_progress
        valid = GoalObject("tool", "deliver", "bounded", "verified")
        frame = dict(outcomes=("delivery",), constraints=("preservation",),
                     intermediates=(), witnessed=("delivery", "preservation"),
                     claims_complete=True)
        self.assertEqual(audit_goal_progress(governing=valid, current=valid, **frame)["status"], "PASS_RELATIVE")
        for index in range(4):
            for invalid in ("", "  ", None, 1, False, []):
                coordinates = ["tool", "deliver", "bounded", "verified"]
                coordinates[index] = invalid
                malformed = GoalObject(*coordinates)
                for governing, current in ((malformed, malformed), (valid, malformed), (malformed, valid)):
                    with self.subTest(index=index, invalid=invalid, governing=governing, current=current):
                        with self.assertRaisesRegex(ValueError, "INVALID_GOAL_PROGRESS_FRAME"):
                            audit_goal_progress(governing=governing, current=current, **frame)


class GoalMTResidualTests(unittest.TestCase):
    def setUp(self):
        self.row = GoalCandidate("a", GoalObject("tool", "deliver", "bounded", "verified"),
                                 constraints=("preserve source",), evidence=("admitted goal",),
                                 grounded=True, authority_typed=True, determinate_enough=True)

    def test_configured_residue_preserved_separately_from_goal(self):
        for status in ("OPEN", "CLOSED_RELATIVE"):
            residuals = ["source identity", "independent verification"]
            receipt = GoalMTReceipt(status=status, evidence=("MT executed",), open_objects=residuals)
            result = recover_goal_configured([self.row], receipt)
            residuals.append("later mutation")
            self.assertEqual(result.mt_open_objects, ("source identity", "independent verification"))
            self.assertEqual(result.status, "CLOSED_RELATIVE")
            self.assertEqual(result.constraint_sets, (("preserve source",),))
            self.assertEqual(result.active_goal, self.row.goal)

    def test_goal_nonclosure_and_conflict_preserve_mt_residue(self):
        receipt = GoalMTReceipt(evidence=("MT executed",), open_objects=("unknown",))
        opened = recover_goal_configured([], receipt)
        conflicting = GoalCandidate("a", GoalObject("other", "deliver", "bounded", "verified"),
                                    evidence=("other",), grounded=True, authority_typed=True,
                                    determinate_enough=True)
        conflict = recover_goal_configured([self.row, conflicting], receipt)
        self.assertEqual((opened.status, conflict.status), ("OPEN", "CONFLICT"))
        self.assertEqual(opened.mt_open_objects, ("unknown",))
        self.assertEqual(conflict.mt_open_objects, ("unknown",))

    def test_independent_and_invalid_receipts_do_not_claim_mt_residue(self):
        self.assertEqual(recover_goal([self.row]).mt_open_objects, ())
        for malformed in (None, "unknown", ("",), (1,)):
            receipt = GoalMTReceipt(evidence=("MT executed",), open_objects=malformed)
            result = recover_goal_configured([self.row], receipt)
            self.assertEqual(result.blocker, "MT_PREREQUISITE_REQUIRED")
            self.assertEqual(result.mt_open_objects, ())

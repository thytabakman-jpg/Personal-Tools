import unittest
from Core.semantic import Source, Span, Claim, Review, source_basis
from Tools.goal import (GoalReferentNeed, GoalReferentMatch, GoalReferentInventory,
                        assess_goal_objects, recover_goal_task)
from Tools.plan import run_plan_grounded
from ICC.icc import run_grounded


class GoalObjectResolutionTests(unittest.TestCase):
    def need(self, kind="REPOSITORY"):
        return GoalReferentNeed("target", "Canonical project repository", kind, "TARGET")

    def row(self, identity="repo-1", kind="REPOSITORY", locator="repo:canonical",
            disposition="MATCH", version="commit-a", access=True):
        return GoalReferentMatch("target", identity, kind, locator, disposition,
                                 "Inspected canonical reference", version, access)

    def inventory(self, rows=(), kind="REPOSITORY", coverage="COMPLETE_RELATIVE"):
        return GoalReferentInventory((self.need(kind),), tuple(rows), ("project index",),
                                     "project sources", coverage)

    def test_related_site_does_not_replace_repository(self):
        result = assess_goal_objects(self.inventory((self.row(kind="SITE", disposition="RELATED"),)))
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(result["relevant_objects"], ())

    def test_open_type_vocabulary_and_locator(self):
        for kind in ("PERSON", "FOLDER", "CONCEPT", "DEPLOYMENT", "CUSTOM_TYPE"):
            row = self.row(kind=kind, locator="reference:record")
            result = assess_goal_objects(self.inventory((row,), kind))
            self.assertEqual(result["status"], "RESOLVED_RELATIVE")
            self.assertEqual(result["relevant_objects"], (row,))

    def test_wrong_type_cannot_be_a_match(self):
        with self.assertRaisesRegex(ValueError, "TYPE_MISMATCH"):
            assess_goal_objects(self.inventory((self.row(kind="SITE"),)))

    def test_distinct_versions_and_unknown_candidates_remain_open(self):
        for row in (self.row(version="commit-b"), self.row(identity="other"),
                    self.row(identity="other", disposition="UNKNOWN")):
            self.assertEqual(assess_goal_objects(self.inventory((self.row(), row)))["status"], "OPEN")

    def test_same_identity_multiple_locators_and_access_gap(self):
        a, b = self.row(access=False), self.row(locator="repo:alias", access=None)
        result = assess_goal_objects(self.inventory((a, b)))
        self.assertEqual(result["status"], "RESOLVED_RELATIVE")
        self.assertEqual(result["relevant_objects"], (a, b))
        self.assertEqual(result["access_gaps"], (("target", "ACCESS_UNVERIFIED", True),))

    def fixture(self):
        source = Source("request", "Verify the canonical repository.", coverage="COMPLETE")
        def review(name, sources):
            return Review(name, source_basis(sources), ("user", "verify", "repository", "verified"),
                          (Claim("verify", "OUTCOME", source.text,
                                 (Span(source.id, 0, len(source.text), source.text),)),),
                          reviewed_sources=tuple(s.id for s in sources))
        return (source,), lambda s: review("primary", s), lambda s: review("independent", s)

    def test_required_discovery_missing_blocks_consumers(self):
        s, a, b = self.fixture()
        result = recover_goal_task(s, primary_review=a, independent_review=b, objects_required=True)
        self.assertEqual((result["status"], result["next_action"]), ("CLOSED_RELATIVE", "REVIEW"))
        self.assertEqual(run_plan_grounded(result, None, sources=s)["status"], "OPEN")
        self.assertEqual(run_grounded(result, sources=s, session=None, producer="p",
                                     observe_outcomes=None, review_action=None, review_support=None,
                                     propose=None, consume=None)["status"], "OPEN")

    def test_iterative_discovery_and_file_projection(self):
        s, a, b = self.fixture()
        related = self.row(identity="site", kind="SITE", disposition="RELATED")
        def discover(sources, result, previous):
            return self.inventory((related,) if previous is None else (related, self.row()))
        result = recover_goal_task(s, primary_review=a, independent_review=b,
                                   objects_required=True, discover_objects=discover)
        self.assertEqual(result["object_resolution"]["status"], "RESOLVED_RELATIVE")
        self.assertEqual(result["relevant_objects"], (self.row(),))
        self.assertEqual(result["relevant_files"], ())

    def test_discovery_cannot_drop_prior_candidates(self):
        s, a, b = self.fixture()
        related = self.row(identity="site", kind="SITE", disposition="RELATED")
        def discover(sources, result, previous):
            return self.inventory((related,) if previous is None else (self.row(),))
        with self.assertRaisesRegex(ValueError, "DROPPED_EVIDENCE"):
            recover_goal_task(s, primary_review=a, independent_review=b, discover_objects=discover)

    def test_nonfile_open_resolution_blocks_consumers(self):
        s, a, b = self.fixture()
        result = recover_goal_task(s, primary_review=a, independent_review=b,
                                   discover_objects=lambda *args: self.inventory())
        self.assertEqual(result["file_resolution"]["status"], "RESOLVED_RELATIVE")
        self.assertEqual(run_plan_grounded(result, None, sources=s)["status"], "OPEN")

    def test_required_objects_cannot_be_replaced_with_empty_inventory(self):
        s, a, b = self.fixture()
        result = recover_goal_task(s, primary_review=a, independent_review=b,
            objects_required=True, discover_objects=lambda *args:
            GoalReferentInventory((), (), (), "empty search", "COMPLETE_RELATIVE"))
        self.assertEqual(result["object_resolution"]["status"], "OPEN")
        self.assertEqual(result["next_action"], "REVIEW")

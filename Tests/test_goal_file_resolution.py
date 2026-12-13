import unittest
from Core.semantic import Source, Span, Claim, Review, source_basis
from Tools.goal import (GoalFileNeed, GoalFileMatch, GoalFileInventory,
                        assess_goal_files, recover_goal_task)


class GoalFileResolutionTests(unittest.TestCase):
    def fixture(self, rows=(), coverage="COMPLETE_RELATIVE"):
        return GoalFileInventory((GoalFileNeed("map", "Canonical project map", "TARGET"),),
                                 tuple(rows), ("library",), "project map search", coverage)

    def match(self, identity="map-id", location="/Projects/Map.md", disposition="MATCH"):
        return GoalFileMatch("map", identity, location, disposition, "Inspected metadata and content")

    def test_related_file_cannot_replace_target(self):
        result = assess_goal_files(self.fixture((self.match("readme", "/Projects/README.md", "RELATED"),)))
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(result["relevant_files"], ())
        self.assertEqual(result["unresolved"], (("map", "FILE_NOT_IDENTIFIED", True),))

    def test_exact_file_and_location(self):
        row = self.match()
        result = assess_goal_files(self.fixture((row, self.match("readme", "/Projects/README.md", "RELATED"))))
        self.assertEqual(result["status"], "RESOLVED_RELATIVE")
        self.assertEqual(result["relevant_files"], (row,))

    def test_ambiguity_and_open_coverage(self):
        for inventory in (self.fixture((self.match(), self.match("another", "/Other/Map.md"))),
                          self.fixture((self.match(), self.match("another", "/Other/Map.md", "UNKNOWN"))),
                          self.fixture((self.match(),), "OPEN")):
            self.assertEqual(assess_goal_files(inventory)["status"], "OPEN")

    def test_no_file_task_explicit(self):
        result = assess_goal_files(GoalFileInventory((), (), (), "no file requirements", "COMPLETE_RELATIVE"))
        self.assertEqual(result["status"], "RESOLVED_RELATIVE")

    def reviews(self):
        source = Source("request", "Verify the canonical project map.", coverage="COMPLETE")
        def review(name, sources):
            return Review(name, source_basis(sources), ("user", "verify map", "project", "map verified"),
                          (Claim("verify", "OUTCOME", source.text,
                                 (Span(source.id, 0, len(source.text), source.text),)),),
                          reviewed_sources=tuple(s.id for s in sources))
        return (source,), lambda s: review("primary", s), lambda s: review("independent", s)

    def test_task_discovers_until_exact_target_found(self):
        sources, primary, independent = self.reviews()
        readme = self.match("readme", "/Projects/README.md", "RELATED")
        def discover(sources, result, previous):
            return self.fixture((readme,) if previous is None else (readme, self.match()))
        result = recover_goal_task(sources, primary_review=primary, independent_review=independent,
                                   discover_files=discover)
        self.assertEqual(result["status"], "CLOSED_RELATIVE")
        self.assertEqual(result["file_resolution"]["status"], "RESOLVED_RELATIVE")
        self.assertEqual(result["relevant_files"][0].location, "/Projects/Map.md")

    def test_unresolved_preserves_goal_and_prevents_continuation(self):
        sources, primary, independent = self.reviews()
        result = recover_goal_task(sources, primary_review=primary, independent_review=independent,
                                   discover_files=lambda *args: self.fixture())
        self.assertEqual(result["status"], "CLOSED_RELATIVE")
        self.assertEqual(result["next_action"], "REVIEW")
        self.assertEqual(result["file_resolution"]["status"], "OPEN")

    def test_legacy_provider_absence_disclosed(self):
        sources, primary, independent = self.reviews()
        result = recover_goal_task(sources, primary_review=primary, independent_review=independent)
        self.assertEqual(result["file_resolution"]["status"], "NOT_ASSESSED")
        self.assertEqual(result["next_action"], "CONTINUE")

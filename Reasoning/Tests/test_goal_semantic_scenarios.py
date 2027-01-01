"""Native Goal behaviour across the frozen semantic benchmark scenarios."""
import unittest

from Core.semantic import Claim, Review, Source, Span, source_basis
from Tools import goal
from Benchmarks.goal_evaluation import CASE_BY_ID


def _review(source_rows, reviewer, proposal, claims, *, gaps=()):
    sources = tuple(source_rows)
    basis = source_basis(sources)
    return Review(reviewer, basis, tuple(proposal), tuple(claims), tuple(gaps),
                  reviewed_sources=tuple(s.id for s in sources))


def _claim(source, claim_id, role, text):
    start = source.text.index(text)
    span = Span(source.id, start, start + len(text), text)
    return Claim(claim_id, role, text, (span,))


class GoalSemanticScenarioTests(unittest.TestCase):
    def test_straightforward_outcome_method_constraint_separation(self):
        case = CASE_BY_ID["direct-outcome-method"]
        source = Source("brief", case.sources[0][1], coverage="COMPLETE")
        claims = (
            _claim(source, "outcome", "OUTCOME", "one-page handout for staff explaining the updated emergency contact process"),
            _claim(source, "length", "CONSTRAINT", "one-page handout"),
            _claim(source, "deadline", "CONSTRAINT", "Have it ready by Friday"),
            _claim(source, "format", "INSTRUMENT", "Word is fine; PDF also works"),
        )
        proposal = ("staff", "prepare staff handout", "staff communication", "one-page handout ready by Friday")
        primary = _review((source,), "primary", proposal, claims)
        challenger = _review((source,), "challenger", proposal, claims)
        result = goal.recover_goal_task((source,), primary_review=lambda _: primary,
                                        independent_review=lambda _: challenger)
        self.assertEqual(result["status"], "CLOSED_RELATIVE")
        self.assertEqual(result["next_action"], "CONTINUE")
        admitted = result["admission"]["claims"]
        self.assertEqual(admitted["format"][0], "INSTRUMENT")
        self.assertEqual(admitted["deadline"][0], "CONSTRAINT")

    def test_ambiguous_readiness_stays_open_and_asks(self):
        case = CASE_BY_ID["readiness-criteria-ambiguous"]
        source = Source("draft", case.sources[0][1], coverage="PARTIAL")
        claims = (_claim(source, "outcome", "OUTCOME", "draft for board use"),)
        proposal = ("board", "determine report readiness", "draft", "acceptance criteria")
        primary = _review((source,), "primary", proposal, claims)
        challenger = _review((source,), "challenger", proposal, claims)
        result = goal.recover_goal_task((source,), primary_review=lambda _: primary,
                                        independent_review=lambda _: challenger)
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(result["next_action"], "ASK")
        self.assertIsNotNone(result["provisional_recovery"])
        self.assertTrue(result["question"])

    def test_conflicting_source_reviews_do_not_choose_a_winner(self):
        case = CASE_BY_ID["release-target-conflict"]
        sources = tuple(Source(key, text, coverage="COMPLETE") for key, text in case.sources)
        claims_a = (_claim(sources[0], "audit", "OUTCOME", "Audit the release for readiness"),)
        claims_b = (_claim(sources[1], "deploy", "OUTCOME", "Deploy the release to production"),)
        primary = _review(sources, "primary", ("release owner", "audit release", "release process", "readiness criteria"), claims_a)
        challenger = _review(sources, "challenger", ("release owner", "deploy release", "production process", "deployment confirmed"), claims_b)
        result = goal.recover_goal_grounded(sources, (primary, challenger))
        self.assertEqual(result["status"], "OPEN")
        self.assertEqual(CASE_BY_ID["release-target-conflict"].expected_status, result["status"])
        self.assertIn("INTERPRETATIONS_NOT_RECONCILED", result["admission"]["issues"])

    def test_evolving_target_requires_authorized_change(self):
        before = goal.GoalObject("release owner", "audit current release", "current release", "readiness assessed")
        after = goal.GoalObject("release owner", "deploy release", "production", "deployment confirmed")
        unauthorized = goal.audit_goal_change(before=before, after=after)
        authorized = goal.audit_goal_change(before=before, after=after,
                                            authorized_changes={"T": "explicit target-change approval",
                                                                "I": "approved production scope",
                                                                "Sigma": "approved deployment condition"})
        self.assertEqual(unauthorized["status"], "DRIFT")
        self.assertEqual(set(unauthorized["unapproved"]), {"T", "I", "Sigma"})
        self.assertEqual(authorized["status"], "AUTHORIZED_CHANGE_RELATIVE")

    def test_multiple_goals_remain_separate_roots(self):
        def slot(slot_id):
            return goal.GoalSlot(slot_id, "question:" + slot_id, "authority:" + slot_id,
                                 True, False, "INDEPENDENT_SLOT", ("independent governing question",))
        def candidate(cid, target):
            return goal.GoalCandidate(cid, goal.GoalObject("owner", target, "separate scope", "deliverable ready"),
                                      evidence=("source:" + cid,), grounded=True,
                                      authority_typed=True, determinate_enough=True)
        frame = goal.GoalFrame(
            (slot("teaching"), slot("clinical")),
            (goal.GoalFrameCandidate("teaching", candidate("teaching-root", "prepare teaching curriculum")),
             goal.GoalFrameCandidate("clinical", candidate("clinical-root", "prepare clinical workshop"))),
            frame_id="benchmark-multiple-goals", version="1")
        result = goal.recover_goal_frame(frame)
        self.assertEqual(result.goal_recovery_status, "CLOSED_RELATIVE")
        self.assertEqual(len(result.active_goals), 2)
        self.assertIsNone(result.active_goal)

    def test_intermediate_work_does_not_certify_publication(self):
        governing = goal.GoalObject("release owner", "publish verified release", "current release", "publication confirmed")
        result = goal.audit_goal_progress(
            governing=governing, current=governing,
            outcomes=("publication",), constraints=("preserve existing release",),
            intermediates=("source audit", "tests", "packaging"),
            witnessed=("source audit", "tests", "packaging"), claims_complete=True)
        self.assertEqual(result["status"], "PREMATURE_COMPLETION")
        self.assertEqual(result["missing_outcomes"], ("publication",))


if __name__ == "__main__":
    unittest.main()

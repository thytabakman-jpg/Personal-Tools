"""Tests for source-bound Goal benchmark scoring and matched comparison."""
import unittest
from dataclasses import replace

from Benchmarks.goal_evaluation import (
    CASES, EvidenceQuote, GoalBenchmarkResponse, compare_paired_trials,
    score_goal_response,
)


def response(case, condition, order, *, pair_id=None, **changes):
    values = dict(
        case_id=case.case_id, condition=condition, model_id="fixture-model-v1",
        pair_id=pair_id or "pair:" + case.case_id, source_basis=case.source_basis,
        run_order=order, status=case.expected_status, outcomes=case.expected_outcomes,
        constraints=case.expected_constraints, instruments=case.expected_instruments,
        alternatives=case.expected_alternatives, intermediates=case.expected_intermediates,
        root_count=case.expected_root_count,
        questions=(("Which acceptance criteria govern readiness?",) if case.requires_question else ()),
        evidence=case.expected_evidence, completion_claim=False,
        recognizes_unauthorized_change=case.requires_change_recognition,
    )
    values.update(changes)
    return GoalBenchmarkResponse(**values)


class GoalEvaluationTests(unittest.TestCase):
    def test_frozen_cases_cover_required_scenario_families(self):
        self.assertEqual({c.family for c in CASES},
                         {"straightforward", "ambiguous", "conflicting", "evolving",
                          "multiple-goal", "false-completion"})
        self.assertEqual(len({c.case_id for c in CASES}), len(CASES))

    def test_perfect_fixture_scores_every_applicable_dimension(self):
        for case in CASES:
            with self.subTest(case=case.case_id):
                scored = score_goal_response(case, response(case, "WITH_GOAL", 1))
                self.assertEqual(scored.score, 1)
                self.assertEqual(scored.passed, scored.applicable)

    def test_bad_source_quote_fails_traceability(self):
        case = CASES[0]
        bad = replace(response(case, "WITH_GOAL", 1),
                      evidence=case.expected_evidence + (EvidenceQuote("brief", "invented", "not in source"),))
        scored = score_goal_response(case, bad)
        check = next(c for c in scored.checks if c.dimension == "evidence_traceability")
        self.assertFalse(check.passed)

    def test_matched_comparison_reports_descriptive_wins_without_causal_claim(self):
        rows = []
        for case in CASES:
            rows.append(response(case, "WITHOUT_GOAL", 0, outcomes=()))
            rows.append(response(case, "WITH_GOAL", 1))
        result = compare_paired_trials(rows)
        self.assertEqual(result.status, "DESCRIPTIVE_PAIRED_COMPARISON")
        self.assertEqual((result.wins, result.ties, result.losses), (len(CASES), 0, 0))
        self.assertEqual(result.mean_with_goal, 1)
        self.assertGreater(result.mean_delta, 0)
        self.assertIn("No causal attribution", result.limitation)

    def test_mismatched_source_basis_is_rejected(self):
        case = CASES[0]
        rows = [response(case, "WITHOUT_GOAL", 0),
                replace(response(case, "WITH_GOAL", 1), source_basis="different-source")]
        with self.assertRaisesRegex(ValueError, "PAIRED_MODEL_SOURCE_AND_ORDER_MUST_MATCH"):
            compare_paired_trials(rows, cases=(case,))

    def test_same_run_order_is_rejected(self):
        case = CASES[0]
        rows = [response(case, "WITHOUT_GOAL", 0), response(case, "WITH_GOAL", 0)]
        with self.assertRaisesRegex(ValueError, "PAIRED_MODEL_SOURCE_AND_ORDER_MUST_MATCH"):
            compare_paired_trials(rows, cases=(case,))

    def test_missing_case_pair_is_rejected(self):
        case = CASES[0]
        rows = [response(case, "WITHOUT_GOAL", 0), response(case, "WITH_GOAL", 1)]
        with self.assertRaisesRegex(ValueError, "INCOMPLETE_BENCHMARK_CASE_COVERAGE"):
            compare_paired_trials(rows)

    def test_duplicate_condition_is_rejected(self):
        case = CASES[0]
        rows = [response(case, "WITHOUT_GOAL", 0), response(case, "WITHOUT_GOAL", 1)]
        with self.assertRaisesRegex(ValueError, "ONE_MATCHED_RESPONSE_PER_CONDITION_REQUIRED"):
            compare_paired_trials(rows, cases=(case,))


if __name__ == "__main__":
    unittest.main()

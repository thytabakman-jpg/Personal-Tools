"""AI-first Pedagogy: evidence-relative negative controls."""
import unittest
from Tools.pedagogy import review_ai_research

TASKS = {'proof': {'objective': 'Reconstruct guarded proof',
                   'required_evidence': ['proof#claim', 'method#guard']}}


def trial(**changes):
    return dict({'id': 't1', 'task': 'proof', 'basis': 'r1',
                 'system': 'agent-A', 'source': 'fixture',
                 'retrieved_evidence': ['proof#claim', 'method#guard', 'archive'],
                 'relevant_evidence': ['proof#claim', 'method#guard'],
                 'verdicts': dict.fromkeys(('fidelity', 'inference', 'scope',
                                           'uncertainty', 'provenance'), 'met'),
                 'context_tokens': 100, 'token_basis': 'fixture tokenizer'}, **changes)


class AIResearchTests(unittest.TestCase):
    def run_trial(self, **changes):
        return review_ai_research(basis='r1', tasks=TASKS,
                                  trials=[trial(**changes)])['tasks']['proof']['trials'][0]

    def test_no_evidence_is_not_success(self):
        self.assertEqual(review_ai_research(basis='r1', tasks=TASKS)['tasks']['proof']['current_trial_count'], 0)

    def test_complete_but_extra_retrieval(self):
        r = self.run_trial()
        self.assertEqual(r['status'], 'MET_REPORTED')
        self.assertEqual(r['required_recall'], 1)
        self.assertAlmostEqual(r['retrieval_precision'], 2/3)

    def test_missing_guard(self):
        r = self.run_trial(retrieved_evidence=['proof#claim'], relevant_evidence=['proof#claim'])
        self.assertEqual(r['status'], 'NOT_MET_REPORTED')
        self.assertEqual(r['missing_evidence'], ('method#guard',))

    def test_correct_retrieval_does_not_entail_correct_reasoning(self):
        self.assertEqual(self.run_trial(verdicts={'scope': 'not_met'})['status'], 'NOT_MET_REPORTED')
        self.assertEqual(self.run_trial(verdicts={})['status'], 'OPEN')

    def test_stale_trial_not_current(self):
        r = self.run_trial(basis='old', relevant_evidence=['proof#claim'])
        self.assertEqual(r['status'], 'STALE')
        self.assertIsNone(r['required_recall'])
        self.assertIsNone(r['missing_evidence'])

    def test_invalid_evidence_and_token_basis(self):
        for change in ({'relevant_evidence': ['not-retrieved']},
                       {'relevant_evidence': ['proof#claim']},
                       {'retrieved_evidence': ['proof#claim', 'proof#claim']},
                       {'token_basis': None}, {'context_tokens': True}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.run_trial(**change)

    def test_duplicate_trial_ids(self):
        with self.assertRaises(ValueError):
            review_ai_research(basis='r1', tasks=TASKS, trials=[trial(), trial()])

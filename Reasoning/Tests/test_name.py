import unittest
from Tools.name import NameCandidate, select_name


class NameTests(unittest.TestCase):
    def candidate(self, subject='Personal-Tools', qualifier='Architecture', sf=3, qf=2):
        return NameCandidate(subject, qualifier, 'Conversation identifies subject and topic', sf, qf)

    def test_subject_first(self):
        r = select_name([self.candidate(), self.candidate('Architectural Audit', '', 1, 0)])
        self.assertEqual(r['name'], 'Personal-Tools: Architecture')

    def test_distinguishing_qualifier(self):
        r = select_name([self.candidate(qualifier='', qf=0), self.candidate()])
        self.assertEqual(r['name'], 'Personal-Tools: Architecture')

    def test_ambiguous_subject(self):
        r = select_name([self.candidate(), self.candidate('ICC')])
        self.assertEqual(r['reason'], 'AMBIGUOUS_SUBJECT')
        self.assertIsNone(r['name'])

    def test_collision_uses_alternative(self):
        r = select_name([self.candidate(), self.candidate(qualifier='Repository Audit')],
                        occupied=['PERSONAL-TOOLS: ARCHITECTURE'])
        self.assertEqual(r['name'], 'Personal-Tools: Repository Audit')

    def test_no_lower_subject_fallback(self):
        r = select_name([self.candidate(), self.candidate('Audit', '', 1, 0)], max_length=5)
        self.assertEqual(r['status'], 'BLOCKED')

    def test_file_policy(self):
        r = select_name([self.candidate('Clinical Notes', 'v1')], separator=' ',
                        suffix='.md', forbidden=':/\\')
        self.assertEqual(r['name'], 'Clinical Notes v1.md')

    def test_empty_and_invalid(self):
        self.assertEqual(select_name([])['status'], 'OPEN')
        with self.assertRaises(ValueError):
            select_name([NameCandidate('X', '', '', 3, 0)])

    def test_tie_and_conflict(self):
        a, b = self.candidate(qualifier='Plan'), self.candidate(qualifier='Test')
        self.assertEqual(select_name([a, b])['reason'], 'TIED_NAMES')
        self.assertEqual(select_name([a, self.candidate(qualifier='Plan', qf=1)])['status'], 'CONFLICT')

    def test_unicode_collision_and_controls(self):
        self.assertEqual(select_name([self.candidate('Cafe\u0301', '', qf=0)],
                                     occupied=['CAFÉ'])['status'], 'BLOCKED')
        self.assertEqual(select_name([self.candidate('X\nY', '', qf=0)])['status'], 'BLOCKED')

    def test_shortest_on_equal_fit_and_order_invariance(self):
        a, b = self.candidate(qualifier='Architecture'), self.candidate(qualifier='Audit')
        self.assertEqual(select_name([a, b])['name'], select_name([b, a])['name'])
        self.assertEqual(select_name([a, b])['name'], 'Personal-Tools: Audit')

    def test_malformed_candidate_not_hidden_by_conflict(self):
        from itertools import permutations
        a = NameCandidate('A', 'B', 'evidence', 3, 1)
        b = NameCandidate('A: B', '', 'evidence', 3, 0)
        for rows in permutations((a, b, None)):
            with self.assertRaisesRegex(ValueError, 'INVALID_NAME_CANDIDATE'):
                select_name(iter(rows))

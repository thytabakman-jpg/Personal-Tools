import unittest
from Tools.prose import assess
class TestProse(unittest.TestCase):
    def test_open(self): self.assertEqual(assess('A B')['status'],'OPEN')
    def test_forbidden(self): self.assertEqual(assess('A B',forbidden=['b'])['status'],'FAIL')
    def test_order(self): self.assertEqual(assess('B A',ordered=['A','B'])['status'],'FAIL')
    def test_pass(self): self.assertEqual(assess('A B',semantic_evidence=[(x,'PASS','s') for x in ('meaning','claim_strength','no_inflation')])['status'],'PASS_RELATIVE')

    def test_scalar_constraints_and_malformed_evidence_rejected(self):
        for field in ('forbidden','ordered'):
            for value in ('ab',b'ab'):
                with self.subTest(field=field,value=value), self.assertRaises(ValueError):
                    assess('A B',**{field:value})
        for row in (([],'PASS','s'),('meaning',[],'s')):
            with self.assertRaises(ValueError):
                assess('A B',semantic_evidence=[row])
        self.assertEqual(assess('A B',ordered=['A B'])['status'],'OPEN')


from fractions import Fraction
from Tools.prose import coverage, compare, profile_checks


class TestCommunication(unittest.TestCase):
    def test_exact_coverage(self):
        r = coverage([('a', 2, 'CORRECT'), ('b', 1, 'OPEN'), ('c', 1, 'INCORRECT')])
        self.assertEqual(r['coverage'], (Fraction(1, 2), Fraction(3, 4)))
        self.assertEqual(r['loss'], (Fraction(1, 4), Fraction(1, 2)))
        self.assertEqual(r['status'], 'OPEN')
        self.assertEqual(coverage([])['status'], 'OPEN')
        self.assertEqual(coverage([('a', 1, 'OPEN')])['coverage'], (0, 1))
        self.assertEqual(coverage([('a', 1, 'CORRECT')])['status'], 'RESOLVED_RELATIVE')

    def test_invalid_coverage(self):
        for rows in [[('a', 0, 'OPEN')], [('a', True, 'OPEN')], [('a', 0.5, 'OPEN')], [('a', 1, 'BAD')], [('a', 1, 'OPEN'), ('a', 1, 'CORRECT')]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                coverage(rows)

    def test_compare(self):
        def run(a, b, ls='PASS_RELATIVE', rs='PASS_RELATIVE'):
            return compare(dict(zip(('s', 'v'), a)), dict(zip(('s', 'v'), b)), left_status=ls, right_status=rs, criteria=('s', 'v'))['status']
        self.assertEqual(run([(2, 3), (1, 1)], [(0, 1), (1, 1)]), 'DOMINATES')
        self.assertEqual(run([(0, 1), (1, 1)], [(2, 3), (1, 1)]), 'DOMINATED')
        self.assertEqual(run([(2, 2), (0, 0)], [(1, 1), (1, 1)]), 'TRADE_OFF')
        self.assertEqual(run([(1, 1), (1, 1)], [(1, 1), (1, 1)]), 'EQUIVALENT_ON_DECLARED_CRITERIA')
        self.assertEqual(run([(0, 2), (1, 1)], [(1, 3), (1, 1)]), 'OPEN')
        self.assertEqual(run([(2, 3), None], [(0, 1), (1, 1)]), 'OPEN')
        self.assertEqual(run([(2, 3), (1, 1)], [(0, 1), (1, 1)], 'FAIL'), 'INELIGIBLE')
        self.assertEqual(run([(2, 3), (1, 1)], [(0, 1), (1, 1)], 'OPEN'), 'OPEN')

    def test_profile_diagnostics(self):
        rules = ('AFFIRMATIVE_FIRST', 'NUMERIC_YEAR_DATES_ONLY', 'QUESTION_TERMINATES_PARAGRAPH', 'READER_LOAD')
        r = profile_checks('No evidence. What happened? More words in the fifth century.', rules=rules)
        self.assertEqual({x[0] for x in r['findings']}, set(rules[:3]))
        self.assertEqual(profile_checks('No evidence.', rules=rules, allowed_negative_spans=('No evidence',))['findings'], ())
        self.assertEqual(profile_checks('The evidence is clear.', rules=rules)['status'], 'OPEN')

    def test_affirmative_order_and_scoped_exception(self):
        rules = ('AFFIRMATIVE_FIRST',)
        self.assertEqual(profile_checks('We can improve Prose without expanding its scope.', rules=rules)['findings'], ())
        self.assertTrue(profile_checks('It is not necessary to expand Prose.', rules=rules)['findings'])
        self.assertTrue(profile_checks('No evidence supports that claim.', rules=rules, allowed_negative_spans=('that claim',))['findings'])

import unittest
from Tools.repair import run_repair


class RepairTests(unittest.TestCase):
    def test_gain_and_regression(self):
        r = run_repair('bad keep', {'good': 'good keep', 'regression': 'good'},
                       {'correct': lambda s: 'good' in s, 'keep': lambda s: 'keep' in s}, ['keep'])
        self.assertEqual(r['accepted'], ('good',))
        self.assertEqual(r['defects'], ('correct',))
        self.assertEqual(r['assessments']['regression']['status'], 'REJECTED')
        self.assertEqual(r['global_status'], 'OPEN')

    def test_unknown_and_exception(self):
        def fail(s):
            raise RuntimeError('unavailable')
        r = run_repair('bad', {'good': 'good'}, {'correct': lambda s: s == 'good', 'unknown': lambda s: None, 'error': fail})
        self.assertEqual(r['accepted'], ())
        self.assertEqual(r['before']['error'], ('BLOCKED', 'RuntimeError'))
        self.assertEqual(r['assessments']['good']['status'], 'OPEN')

    def test_no_defect_and_invalid_protection(self):
        self.assertEqual(run_repair('a', {}, {'ok': lambda s: True})['status'], 'NO_DEFECT_IN_FRAME')
        with self.assertRaises(ValueError):
            run_repair('a', {}, {'ok': lambda s: True}, ['missing'])

    def test_partial_gain_and_prior_protection_failure(self):
        checks = {'a': lambda s: 'a' in s, 'b': lambda s: 'b' in s}
        r = run_repair('', {'a': 'a'}, checks)
        self.assertEqual(r['accepted'], ('a',))
        self.assertEqual(r['assessments']['a']['checks']['b'][0], 'FAIL')
        self.assertEqual(run_repair('', {'a': 'a'}, checks, ['a'])['accepted'], ())

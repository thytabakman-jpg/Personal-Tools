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

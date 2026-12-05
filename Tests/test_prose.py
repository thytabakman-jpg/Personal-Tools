import unittest
from Tools.prose import assess
class TestProse(unittest.TestCase):
    def test_open(self): self.assertEqual(assess('A B')['status'],'OPEN')
    def test_forbidden(self): self.assertEqual(assess('A B',forbidden=['b'])['status'],'FAIL')
    def test_order(self): self.assertEqual(assess('B A',ordered=['A','B'])['status'],'FAIL')
    def test_pass(self): self.assertEqual(assess('A B',semantic_evidence=[(x,'PASS','s') for x in ('meaning','claim_strength','no_inflation')])['status'],'PASS_RELATIVE')

import unittest
from Tools.solve import Candidate, Receipt, solve
class TestSolve(unittest.TestCase):
    def setUp(self): self.c=Candidate('a',frozenset({'e'}),frozenset({'p'}),1)
    def test_proposal_only(self): self.assertEqual(solve({'e'},{'p'},[self.c])['pending'],('a',))
    def test_verified(self):
        r=Receipt('a','w',frozenset({'e'}),frozenset({'p'}),frozenset(),True); self.assertEqual(solve({'e'},{'p'},[self.c],[r])['selected'],('a',))
    def test_violation(self):
        r=Receipt('a','w',frozenset({'e'}),frozenset({'p'}),frozenset({'v'}),True); self.assertEqual(solve({'e'},{'p'},[self.c],[r])['rejected'],('a',))

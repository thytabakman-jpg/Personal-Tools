import unittest
from Tools.solve import Candidate, Receipt, solve
class TestSolve(unittest.TestCase):
    def setUp(self): self.c=Candidate('a',frozenset({'e'}),frozenset({'p'}),1)
    def test_proposal_only(self): self.assertEqual(solve({'e'},{'p'},[self.c])['pending'],('a',))
    def test_verified(self):
        r=Receipt('a','w',frozenset({'e'}),frozenset({'p'}),frozenset(),True); self.assertEqual(solve({'e'},{'p'},[self.c],[r])['selected'],('a',))
    def test_violation(self):
        r=Receipt('a','w',frozenset({'e'}),frozenset({'p'}),frozenset({'v'}),True); self.assertEqual(solve({'e'},{'p'},[self.c],[r])['rejected'],('a',))
    def test_rejects_scalar_or_invalid_effect_inventory(self):
        for required, protected in [('ab',()), (b'ab',()), (['ab'],'xy'), (['ab'],b'xy'), ([''],()), (['ab'],[1])]:
            with self.subTest(required=required,protected=protected), self.assertRaises(ValueError):
                solve(required,protected,[])
        candidate=Candidate('c',frozenset(['ab']),frozenset(),0)
        receipt=Receipt('c','s',frozenset(['ab']),frozenset(),frozenset(),True)
        self.assertEqual(solve(['ab'],[],[candidate],[receipt])['status'],'VERIFIED_RELATIVE')

    def test_malformed_verified_receipt_cannot_certify(self):
        from dataclasses import replace
        from types import SimpleNamespace
        good=Receipt('a','w',frozenset({'e'}),frozenset({'p'}),frozenset(),True)
        for bad in (SimpleNamespace(**vars(good)),replace(good,source=1),replace(good,verified=1),
                    replace(good,effects=['e']),replace(good,violations=''),replace(good,violations=frozenset({''}))):
            with self.subTest(receipt=bad), self.assertRaisesRegex(ValueError,'invalid receipt'):
                solve({'e'},{'p'},[self.c],[bad])

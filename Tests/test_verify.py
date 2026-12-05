import unittest
from Tools.verify import Witness, verify
class TestVerify(unittest.TestCase):
    def test_stale(self): self.assertEqual(verify('new',['a'],[Witness('a','old','s','PASS')])['status'],'OPEN')
    def test_conflict(self): self.assertEqual(verify('b',['a'],[Witness('a','b','s','PASS'),Witness('a','b','t','FAIL')])['status'],'CONFLICT')
    def test_global(self): self.assertEqual(verify('b',['a','b'],[Witness('a','b','s','PASS')])['status'],'OPEN')
    def test_pass(self): self.assertEqual(verify('b',['a'],[Witness('a','b','s','PASS')])['status'],'PASS_RELATIVE')

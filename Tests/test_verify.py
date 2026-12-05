import unittest
from Tools.verify import Witness, verify
class TestVerify(unittest.TestCase):
    def test_stale(self): self.assertEqual(verify('new',['a'],[Witness('a','old','s','PASS')])['status'],'OPEN')
    def test_conflict(self): self.assertEqual(verify('b',['a'],[Witness('a','b','s','PASS'),Witness('a','b','t','FAIL')])['status'],'CONFLICT')
    def test_global(self): self.assertEqual(verify('b',['a','b'],[Witness('a','b','s','PASS')])['status'],'OPEN')
    def test_pass(self): self.assertEqual(verify('b',['a'],[Witness('a','b','s','PASS')])['status'],'PASS_RELATIVE')

from Tools.verify import verify_hierarchy
class TestHierarchy(unittest.TestCase):
    def check(self,parents=None,witnesses=None,admitted=None,realized=None):
        parents={'r':None,'c':'r'} if parents is None else parents
        gates={n:['g'] for n in parents}
        return verify_hierarchy('b',parents,gates,{},admitted or {},realized or {},witnesses or [])
    def test_global_hierarchy(self):
        required=self.check()['required']; witnesses=[Witness(i,'b','independent fixture','PASS') for i in required]
        self.assertEqual(self.check(witnesses=witnesses)['status'],'GLOBAL_CLOSED_RELATIVE')
        self.assertEqual(self.check(witnesses=witnesses[:-1])['status'],'OPEN')
    def test_cycle_disconnected(self):
        r=self.check({'r':None,'c':'d','d':'c'}); self.assertTrue(any('HIERARCHY_CYCLE' in x for x in r['issues']))
    def test_delta_drift(self): self.assertIn('DELTA_MISSING_OR_DRIFT:d',self.check(admitted={'d':'a'},realized={'d':'b'})['issues'])
    def test_unadmitted_delta(self): self.assertIn('UNADMITTED_DELTA:d',self.check(realized={'d':'b'})['issues'])
    def test_missing_parent(self): self.assertIn('MISSING_PARENT:c',self.check({'r':None,'c':'x'})['issues'])
    def test_stale_witness(self):
        required=self.check()['required']; self.assertEqual(self.check(witnesses=[Witness(i,'old','s','PASS') for i in required])['status'],'OPEN')

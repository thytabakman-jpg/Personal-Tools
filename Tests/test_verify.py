import unittest
from Tools.verify import Witness, verify
class TestVerify(unittest.TestCase):
    def test_stale(self): self.assertEqual(verify('new',['a'],[Witness('a','old','s','PASS')])['status'],'OPEN')
    def test_conflict(self): self.assertEqual(verify('b',['a'],[Witness('a','b','s','PASS'),Witness('a','b','t','FAIL')])['status'],'CONFLICT')
    def test_global(self): self.assertEqual(verify('b',['a','b'],[Witness('a','b','s','PASS')])['status'],'OPEN')
    def test_pass(self): self.assertEqual(verify('b',['a'],[Witness('a','b','s','PASS')])['status'],'PASS_RELATIVE')
    def test_rejects_scalar_or_invalid_obligation_inventory(self):
        for required in ('ab', b'ab', [''], [1]):
            with self.subTest(required=required), self.assertRaises(ValueError):
                verify('b', required, [Witness(x,'b','s','PASS') for x in 'ab'])
        self.assertEqual(verify('b',['ab'],[Witness('ab','b','s','PASS')])['status'],'PASS_RELATIVE')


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


from Tools.verify import Residual, verify_completion
class CompletionVerificationTest(unittest.TestCase):
    def check(self, rows, goal=True, witnesses=None, expected=('r',)):
        if witnesses is None:
            witnesses = [Witness(k,'b','independent review','PASS') for k in ('inventory',)+tuple('residual:'+i for i in expected)]
        return verify_completion('b', expected, rows, witnesses, goal_satisfied=goal)
    def test_success_requires_goal_and_coverage(self):
        r=Residual('r','RESOLVED',('proof',))
        self.assertEqual(self.check([r])['status'],'PASS_RELATIVE')
        self.assertEqual(self.check([r],goal=False)['status'],'OPEN')
        self.assertEqual(self.check([r],witnesses=[])['status'],'OPEN')
    def test_empty_inventory_requires_witness(self):
        self.assertEqual(self.check([],expected=())['status'],'PASS_RELATIVE')
        self.assertEqual(self.check([],expected=(),witnesses=[])['status'],'OPEN')
    def test_boundary_not_success(self):
        r=Residual('r','BLOCKED',('receipt',),(), 'USER_AUTHORITY', ('approval',), ('publish',))
        self.assertEqual(self.check([r])['status'],'BOUNDARY_RELATIVE')
    def test_live_route_invalidates_boundary(self):
        r=Residual('r','BLOCKED',('receipt',),('alternative',), 'USER_AUTHORITY', ('approval',), ('publish',))
        self.assertEqual(self.check([r])['status'],'OPEN')
    def test_uncertified_or_missing(self):
        for rows in ([],[Residual('r','OPEN')],[Residual('r','BLOCKED',('receipt',),(), 'USER_AUTHORITY')], [Residual('r','RESOLVED',('proof',),('pending',))]):
            self.assertEqual(self.check(rows)['status'],'OPEN')
    def test_stale_and_conflicting_witnesses(self):
        r=Residual('r','RESOLVED',('proof',))
        w=[Witness('inventory','b','s','PASS'),Witness('residual:r','old','s','PASS')]
        self.assertEqual(self.check([r],witnesses=w)['status'],'OPEN')
        w += [Witness('residual:r','b','s','PASS'),Witness('residual:r','b','t','FAIL')]
        self.assertEqual(self.check([r],witnesses=w)['status'],'CONFLICT')
    def test_invalid_residual(self):
        for rows in ([Residual('r','typo')],[Residual('x','OPEN')],[Residual('r','OPEN'),Residual('r','OPEN')]):
            with self.assertRaises(ValueError): self.check(rows)

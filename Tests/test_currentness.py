import unittest
from Tools.currentness import Basis, assess
class TestCurrentness(unittest.TestCase):
    def setUp(self): self.a=Basis('id','1','a','receipt'); self.b=Basis('id','2','b','receipt')
    def test_current(self): self.assertEqual(assess(self.a,self.a)['status'],'CURRENT')
    def test_missing_delta(self): self.assertEqual(assess(self.a,self.b)['status'],'OPEN')
    def test_patch(self): self.assertEqual(assess(self.a,self.b,delta=['x'],preserved=True,patchable=True)['status'],'PATCH')
    def test_replace(self): self.assertEqual(assess(self.a,self.b,delta=['x'],preserved=False)['status'],'REPLACE')
    def test_identity(self): self.assertEqual(assess(self.a,Basis('other','1','a','receipt'))['status'],'OPEN')
    def test_rejects_scalar_or_invalid_delta_and_dependents(self):
        for delta, dependents in [('ab',()), (b'ab',()), (['x'],'ab'), (['x'],b'ab'), ([''],()), (['x'],[1])]:
            with self.subTest(delta=delta,dependents=dependents), self.assertRaises(ValueError):
                assess(self.a,self.b,delta=delta,dependents=dependents,preserved=True,patchable=True)
        r=assess(self.a,self.b,delta=['ab'],dependents=['cd'],preserved=True,patchable=True)
        self.assertEqual((r['status'],r['delta'],r['dependents']),('PATCH',('ab',),('cd',)))

    def test_dependency_basis_selectivity(self):
        from Tools.currentness import assess_dependencies
        other=Basis('other','1','x','receipt')
        r=assess_dependencies({'affected':{'id':self.a},'unaffected':{'other':other},
                               'mixed':{'id':self.a,'other':other}}, {'id':self.b,'other':other})
        self.assertEqual([r[k]['status'] for k in ('affected','unaffected','mixed')],
                         ['STALE','CURRENT','STALE'])
        r=assess_dependencies({'unknown':{'other':other},'mixed':{'id':self.a,'other':other}}, {'id':self.b})
        self.assertEqual(r['unknown']['status'],'OPEN')
        self.assertEqual(r['mixed'],{'status':'STALE','stale':('id',),'missing':('other',)})

    def test_dependency_basis_rejects_wrong_identity(self):
        from Tools.currentness import assess_dependencies
        with self.assertRaises(ValueError):
            assess_dependencies({'consumer':{'id':self.a}}, {'wrong':self.b})

    def test_malformed_disposition_flags_fail_open(self):
        for key in ('preserved','patchable','superseded'):
            for value in (0, 1, 'true', [], {}):
                with self.subTest(key=key,value=value):
                    self.assertEqual(assess(self.a,self.a,**{key:value})['status'],'OPEN')
        self.assertEqual(assess(self.a,self.a,superseded=None)['status'],'OPEN')
        self.assertEqual(assess(self.a,self.a,preserved=None,patchable=None)['status'],'CURRENT')
        self.assertEqual(assess(self.a,self.b,superseded=True)['status'],'SUPERSEDED')

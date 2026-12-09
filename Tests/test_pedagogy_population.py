import unittest
from Tools.pedagogy import review_population

D='instructional.fidelity'
E='instructional.transfer'
W={'status':'examined','reason':'review','evidence':'witness','alternative':'retain'}

class PopulationTests(unittest.TestCase):
    def test_current_stale_missing_and_partial(self):
        r=review_population(basis='new',scopes={'a':(D,E),'b':(D,), 'c':(E,)},observations={'a':{'basis':'new','reviews':{D:W}},'b':{'basis':'old','reviews':{D:W}}},groups={'a':'learn','b':'learn','c':'practice'})
        self.assertEqual(r['totals'],{'units':3,'current':1,'covered':1,'pending':3,'stale':1,'missing':1})
        self.assertEqual(r['groups']['learn']['pending'],2)
        self.assertEqual(r['dimensions'][D],{'covered':1,'pending':1})
        self.assertEqual(r['status'],'OPEN')
    def test_current_runtime_observation_not_certification(self):
        r=review_population(basis='new',scopes={'a':(D,)},observations={'a':{'basis':'new','reviews':{}}})
        self.assertEqual(r['status'],'OPEN')
        self.assertEqual(r['totals']['current'],1)
    def test_full_declared_coverage_only(self):
        r=review_population(basis='new',scopes={'a':(D,)},observations={'a':{'basis':'new','reviews':{D:W}}})
        self.assertEqual(r['status'],'COVERED_RELATIVE')
        self.assertIn('semantic',r['limitation'])
    def test_outside_scope_and_duplicate_rejected(self):
        for args in ({'scopes':{'a':(D,D)},'observations':{}},{'scopes':{'a':(D,)},'observations':{'b':{}}}):
            with self.assertRaises(ValueError):review_population(basis='new',**args)
    def test_groups_and_witness_validated(self):
        with self.assertRaises(ValueError):review_population(basis='new',scopes={'a':(D,)},observations={},groups={})
        with self.assertRaises(ValueError):review_population(basis='new',scopes={'a':(D,)},observations={'a':{'basis':'new','reviews':{D:{'status':'examined'}}}})
    def test_custom_dimensions(self):
        r=review_population(basis='new',scopes={'a':('custom.skill',)},observations={},extra_dimensions=('custom.skill',))
        self.assertEqual(r['dimensions']['custom.skill'],{'pending':1})

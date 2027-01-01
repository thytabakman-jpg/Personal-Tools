import unittest
from ICC.icc import run_research_discovery

MODELS={'a':'yes','b':'yes','c':'no'}
PROBES={'x':{'cost':1,'observations':{'a':'yes','b':'no','c':'no'}},
        'y':{'cost':1,'observations':{'a':'yes','b':'yes','c':'no'}},
        'z':{'cost':1,'observations':{'a':'yes','b':'yes','c':'no'}}}
BASIS='synthetic-test-r1'
CLAIMS=[{'obligation':job,'basis':BASIS,'actor':'fixture-owner','role':'OWNER','evidence':'synthetic fixture'}
        for job in ['target']+['model:'+k for k in MODELS]+['probe:'+k for k in PROBES]]

class ResearchDiscoveryTests(unittest.TestCase):
    def run_case(self,**kw):
        args=dict(basis=BASIS,models=MODELS,probes=PROBES,observations={'y':'yes'},owner_claims=CLAIMS)
        args.update(kw)
        return run_research_discovery(**args)
    def test_native_composition(self):
        r=self.run_case()
        self.assertEqual(r['controller'].status,'COMPLETE_RELATIVE')
        self.assertEqual(len(r['controller'].successful_tools),5)
        self.assertEqual(r['reports']['exact_inference']['remaining_ids'],('a','b'))
        self.assertEqual(r['reports']['exact_inference']['target_labels'],('yes',))
        self.assertEqual(r['reports']['candidate_gain']['status'],'GAIN')
        self.assertEqual(r['scientific_validity'],'OPEN')
        self.assertEqual(r['publication_authority'],'NOT_GRANTED')
    def test_baseline_distance_at_threshold_and_below(self):
        exact = self.run_case(baseline_probes=('y',))
        below = self.run_case(baseline_probes=())
        self.assertEqual(exact['reports']['candidate_gain']['baseline_vector'], (1, -1, -1))
        self.assertEqual(below['reports']['candidate_gain']['baseline_vector'], (0, 0, 0))
    def test_missing_owners_remain_open(self):
        r=self.run_case(owner_claims=[])
        self.assertEqual(r['controller'].status,'OPEN')
        self.assertIn('source_ownership',r['controller'].state.remaining)
    def test_budget(self):
        self.assertEqual(self.run_case(max_calls=1)['controller'].status,'BUDGET')
    def test_impossibility_retained(self):
        r=self.run_case(errors=1)
        self.assertEqual(r['reports']['probe_design']['status'],'IMPOSSIBLE_IN_MODEL')
        self.assertEqual(r['reports']['candidate_gain']['status'],'NO_GAIN_IN_SUPPLIED_SET')
    def test_relation_budget(self):
        r=self.run_case(max_universe=0)
        self.assertEqual(r['reports']['joint_relation']['status'],'OPEN')
        self.assertNotEqual(r['controller'].status,'COMPLETE_RELATIVE')
    def test_invalid_observation(self):
        with self.assertRaises(ValueError): self.run_case(observations={'outside':'yes'})
    def test_conflicting_owners(self):
        other=dict(CLAIMS[0],actor='another')
        r=self.run_case(owner_claims=CLAIMS+[other])
        self.assertEqual(r['reports']['source_ownership']['status'],'CONFLICT')
        self.assertNotEqual(r['controller'].status,'COMPLETE_RELATIVE')

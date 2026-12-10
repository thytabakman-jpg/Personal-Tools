import unittest
from Tools.pedagogy import review_discriminating_probes as review

class ProbeTests(unittest.TestCase):
    def setUp(self):
        self.models={'3':'invalid','12':'invalid','36':'valid'}
        self.probes={'p6':{'cost':1,'observations':{'3':'invalid','12':'valid','36':'valid'}},
                     'p12':{'cost':1,'observations':{'3':'invalid','12':'invalid','36':'valid'}},
                     'p24':{'cost':1,'observations':{'3':'invalid','12':'invalid','36':'valid'}}}
    def test_binary_target(self):
        r=review(models=self.models,probes=self.probes)
        self.assertEqual(r['optimal_probe_sets'],(('p12',),('p24',)))
    def test_identify_model(self):
        r=review(models={k:k for k in self.models},probes=self.probes)
        self.assertEqual(r['optimal_probe_sets'],(('p12','p6'),('p24','p6')))
    def test_erasure(self):
        r=review(models=self.models,probes=self.probes,erasures=1)
        self.assertEqual(r['optimal_probe_sets'],(('p12','p24'),))
    def test_error(self):
        r=review(models=self.models,probes=self.probes,errors=1)
        self.assertEqual(r['status'],'IMPOSSIBLE_IN_MODEL')
        self.assertIn(('12','36'),r['blocked_pairs'])
    def test_incomplete(self):
        with self.assertRaises(ValueError): review(models=self.models,probes={'x':{'cost':0,'observations':{'3':'x'}}})
    def test_cost(self):
        self.probes['p12']['cost']=8
        self.assertEqual(review(models=self.models,probes=self.probes)['optimal_probe_sets'],(('p24',),))
    def test_no_target(self):
        with self.assertRaises(ValueError): review(models={'a':'x','b':'x'},probes={})
    def test_empty(self):
        self.assertEqual(review(models=self.models,probes={})['status'],'IMPOSSIBLE_IN_MODEL')
    def test_fault_validation(self):
        with self.assertRaises(ValueError): review(models=self.models,probes=self.probes,erasures=True)
if __name__=='__main__': unittest.main()

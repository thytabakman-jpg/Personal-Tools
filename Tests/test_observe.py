import unittest
from Tools.observe import observe
class TestObserve(unittest.TestCase):
    def test_isolation(self):
        target=[1]; r=observe(target,[('a',lambda x:x.append(2) or x),('b',lambda x:x)])
        self.assertEqual(r['observations'],{'a':[1,2],'b':[1]}); self.assertEqual(target,[1])
    def test_failure(self):
        r=observe(1,[('a',lambda x:1/0),('b',lambda x:x)])
        self.assertEqual(r['status'],'OPEN'); self.assertEqual(r['observations'],{'b':1})
    def test_reconcile(self):
        r=observe(2,[('a',lambda x:x),('b',lambda x:x*2)],lambda d:sum(d.values()))
        self.assertEqual(r['reconciled'],6)
    def test_empty(self): self.assertEqual(observe(1,[])['status'],'OPEN')


# Exact shared fixture also exercised by Local-File-Renamer internal/semantic/sampling_test.go.
COVERAGE_VECTORS = r'''[{"id":"diversity","candidates":{"a":["one"],"b":["one"],"c":["two","three"]},"limit":2,"expected":["a","c"]},{"id":"baseline_tie","candidates":{"a":["one"],"b":["one","two"],"c":["two"]},"limit":2,"expected":["a","b"]},{"id":"duplicates","candidates":{"a":["x","x"],"b":["x"],"c":["y"]},"limit":2,"expected":["a","c"]},{"id":"empty_features","candidates":{"b":[],"a":[]},"limit":1,"expected":["a"]},{"id":"zero","candidates":{"a":["x"]},"limit":0,"expected":[]},{"id":"large_limit","candidates":{"b":["x"],"a":["y"]},"limit":4,"expected":["a","b"]},{"id":"empty","candidates":{},"limit":2,"expected":[]},{"id":"unicode","candidates":{"z":["same"],"é":["same"],"α":["extra"]},"limit":2,"expected":["z","α"]}]'''

class TestCoverageSample(unittest.TestCase):
    def test_shared_vectors(self):
        import json
        from Tools.observe import select_coverage_sample
        for row in json.loads(COVERAGE_VECTORS):
            with self.subTest(row=row['id']):
                self.assertEqual(select_coverage_sample(row['candidates'],row['limit']),row['expected'])
    def test_exhaustive_baseline_preservation(self):
        from Tools.observe import select_coverage_sample
        ids='abcd'
        for mask in range(4096):
            c={i:[x for j,x in enumerate('xyz') if mask & (1<<(a*3+j))] for a,i in enumerate(ids)}
            for k in range(5):
                got=select_coverage_sample(c,k)
                def coverage(selected): return len({x for i in selected for x in c[i]})
                self.assertEqual(len(set(got)),k)
                self.assertGreaterEqual(coverage(got),coverage(ids[:k]))
                self.assertEqual(got,select_coverage_sample(dict(reversed(list(c.items()))),k))
    def test_invalid(self):
        from Tools.observe import select_coverage_sample
        for c,k in [({'':[]},1),({'a':['']},1),({'a':'abc'},1),({},-1),({},True)]:
            with self.assertRaises(ValueError): select_coverage_sample(c,k)

    def test_exact_budget_recovers_missed_coverage_without_default_drift(self):
        from Tools.observe import select_coverage_sample
        c={'a':['w','y'],'b':['y','z'],'c':['w','x'],'d':[]}
        self.assertEqual(select_coverage_sample(c,2),['a','b'])
        self.assertEqual(select_coverage_sample(c,2,exact_budget=5),['a','b'])
        self.assertEqual(select_coverage_sample(c,2,exact_budget=6),['b','c'])
        with self.assertRaises(ValueError): select_coverage_sample(c,2,exact_budget=True)
    def test_exact_mode_matches_independent_small_optimum(self):
        from itertools import combinations
        from Tools.observe import select_coverage_sample
        ids='abcd'
        for mask in range(4096):
            c={i:[x for j,x in enumerate('xyz') if mask & (1<<(a*3+j))] for a,i in enumerate(ids)}
            for k in (1,2,3):
                def coverage(s): return len({x for i in s for x in c[i]})
                got=select_coverage_sample(c,k,exact_budget=6)
                self.assertEqual(coverage(got),max(coverage(s) for s in combinations(ids,k)))
                if coverage(got)==coverage(select_coverage_sample(c,k)):
                    self.assertEqual(got,select_coverage_sample(c,k))

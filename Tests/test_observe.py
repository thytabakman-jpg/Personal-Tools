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

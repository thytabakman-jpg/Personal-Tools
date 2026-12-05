import unittest
from Tools.reconcile import Assertion, reconcile
class TestReconcile(unittest.TestCase):
    def test_conflict(self): self.assertEqual(reconcile(['a'],[Assertion('a','x','s')],[Assertion('a','y','t')])['status'],'CONFLICT')
    def test_agree(self): self.assertEqual(reconcile(['a'],[Assertion('a','x','s')],[Assertion('a','x','t')])['state'],{'a':'x'})
    def test_missing(self): self.assertEqual(reconcile(['a'],[],[])['status'],'OPEN')

import unittest
from Tools.reconcile import Assertion, reconcile
class TestReconcile(unittest.TestCase):
    def test_conflict(self): self.assertEqual(reconcile(['a'],[Assertion('a','x','s')],[Assertion('a','y','t')])['status'],'CONFLICT')
    def test_agree(self): self.assertEqual(reconcile(['a'],[Assertion('a','x','s')],[Assertion('a','x','t')])['state'],{'a':'x'})
    def test_missing(self): self.assertEqual(reconcile(['a'],[],[])['status'],'OPEN')
    def test_rejects_scalar_or_invalid_coordinate_inventory(self):
        for expected in ('ab', b'ab', [''], [1]):
            with self.subTest(expected=expected), self.assertRaises(ValueError):
                reconcile(expected, [], [])
        self.assertEqual(reconcile(['ab'], [Assertion('ab','x','s')], [])['state'],{'ab':'x'})

    def test_unhashable_assertion_coordinate_rejected(self):
        with self.assertRaisesRegex(ValueError,'invalid assertion'):
            reconcile(['a'],[Assertion([],'x','s')],[])

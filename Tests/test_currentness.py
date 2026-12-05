import unittest
from Tools.currentness import Basis, assess
class TestCurrentness(unittest.TestCase):
    def setUp(self): self.a=Basis('id','1','a','receipt'); self.b=Basis('id','2','b','receipt')
    def test_current(self): self.assertEqual(assess(self.a,self.a)['status'],'CURRENT')
    def test_missing_delta(self): self.assertEqual(assess(self.a,self.b)['status'],'OPEN')
    def test_patch(self): self.assertEqual(assess(self.a,self.b,delta=['x'],preserved=True,patchable=True)['status'],'PATCH')
    def test_replace(self): self.assertEqual(assess(self.a,self.b,delta=['x'],preserved=False)['status'],'REPLACE')
    def test_identity(self): self.assertEqual(assess(self.a,Basis('other','1','a','receipt'))['status'],'OPEN')

import unittest
from Tools.requirements import Evidence, recover
class TestRequirements(unittest.TestCase):
    def test_conflict(self):
        r=recover(['a'],[Evidence('a','REQUIRE','s','yes'),Evidence('a','PROHIBIT','t','no')])
        self.assertEqual(r['status'],'CONFLICT')
    def test_missing(self): self.assertEqual(recover(['a'],[])['status'],'OPEN')
    def test_preference(self):
        r=recover(['a'],[Evidence('a','PREFER','s','like')]); self.assertEqual(r['coordinates']['a']['polarities'],('PREFER',))
    def test_tension(self):
        r=recover(['a'],[Evidence('a','REQUIRE','s','yes'),Evidence('a','AVOID','t','no')]); self.assertEqual(r['coordinates']['a']['status'],'TENSION')

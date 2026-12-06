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
    def test_rejects_scalar_coordinate_inventory(self):
        for expected in ('ab', b'ab'):
            with self.subTest(expected=expected), self.assertRaises(ValueError):
                recover(expected, [Evidence(x,'REQUIRE','s','yes') for x in 'ab'])
        self.assertEqual(recover(['ab'], [Evidence('ab','REQUIRE','s','yes')])['status'],'RECOVERED_RELATIVE')

    def test_invalid_unhashable_fields_rejected(self):
        for keys, evidence in (([[]],[]),(['a'],[Evidence([],'REQUIRE','s','yes')]),(['a'],[Evidence('a',[],'s','yes')])):
            with self.subTest(keys=keys,evidence=evidence), self.assertRaises(ValueError):
                recover(keys,evidence)

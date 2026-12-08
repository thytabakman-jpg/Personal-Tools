import unittest
from Tools.pedagogy import DIMENSIONS, GATES, review_dimensions, regular_hues, offset_hues, contrast_ratio, compare_design


class PedagogyTests(unittest.TestCase):
    def gates(self):
        return {name: {'status': 'pass', 'evidence': 'fixture'} for name in GATES}

    def obs(self, a, b):
        return {'baseline': a, 'candidate': b, 'direction': 'higher', 'basis': 'fixture'}

    def test_geometry(self):
        for count in range(2, 7):
            self.assertEqual(regular_hues(count), tuple(i * 360 / count for i in range(count)))
        self.assertEqual(offset_hues((0, 150, 210), 270), (270, 60, 120))
        with self.assertRaises(ValueError):
            regular_hues(0)

    def test_contrast(self):
        self.assertAlmostEqual(contrast_ratio((0, 0, 0), (1, 1, 1)), 21)
        self.assertEqual(contrast_ratio((.4, .4, .4), (.4, .4, .4)), 1)
        with self.assertRaises(ValueError):
            contrast_ratio((1, 0, 2), (0, 0, 0))

    def test_coverage(self):
        self.assertIn('optical.glow', review_dimensions({})['pending'])
        reviewed = {key: {'status': 'examined', 'reason': 'fixture', 'evidence': 'fixture', 'alternative': 'retain'} for key in DIMENSIONS}
        self.assertEqual(review_dimensions(reviewed)['status'], 'COVERED_RELATIVE')
        del reviewed['chromatic.saturation']
        self.assertEqual(review_dimensions(reviewed)['pending'], ('chromatic.saturation',))
        with self.assertRaises(ValueError):
            review_dimensions({'optical.glow': {'status': 'examined'}})

    def test_protection(self):
        gates = self.gates()
        gates['theme'] = {'status': 'fail', 'evidence': 'fixture'}
        self.assertEqual(compare_design(gates, [self.obs(1, 10)])['status'], 'REJECTED')
        self.assertEqual(compare_design({}, [self.obs(1, 10)])['status'], 'OPEN')

    def test_tradeoff(self):
        self.assertEqual(compare_design(self.gates(), [self.obs(1, 2), self.obs(2, 1)])['status'], 'INCOMPARABLE')
        self.assertEqual(compare_design(self.gates(), [self.obs(1, 2), self.obs(2, 2)])['status'], 'IMPROVED_RELATIVE')
        self.assertEqual(compare_design(self.gates(), [self.obs(1, None)])['status'], 'OPEN')
        self.assertEqual(compare_design(self.gates(), [])['status'], 'OPEN')


if __name__ == '__main__':
    unittest.main()

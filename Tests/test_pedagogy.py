import unittest
from Tools.pedagogy import (ATLAS, DIMENSIONS, GATES, review_dimensions, regular_hues, offset_hues,
                            contrast_ratio, contrast_assessment, compare_design, recommend_design, palette_report,
                            srgb_to_oklab, srgb_to_oklch, perceptual_distance)

class PedagogyTests(unittest.TestCase):
    def gates(self):
        return {name: {'status': 'pass', 'evidence': 'fixture'} for name in GATES}
    def obs(self, a, b):
        return {'baseline': a, 'candidate': b, 'direction': 'higher', 'basis': 'fixture'}
    def test_atlas_inventory_contract(self):
        expected = {'chromatic','photometric','geometric','optical','material','spatial','typographic','temporal','compositional','semantic','interaction','instructional','aesthetic'}
        self.assertEqual(set(ATLAS), expected)
        self.assertEqual(len(ATLAS), 13)
        self.assertEqual(len(DIMENSIONS), 106)
        self.assertEqual(len(DIMENSIONS), sum(len(names.split()) for names in ATLAS.values()))

    def test_geometry(self):
        for count in range(2, 7):
            self.assertEqual(regular_hues(count), tuple(i * 360 / count for i in range(count)))
        self.assertEqual(offset_hues((0,150,210),270),(270,60,120))
        with self.assertRaises(ValueError): regular_hues(0)
    def test_contrast(self):
        self.assertAlmostEqual(contrast_ratio((0,0,0),(1,1,1)),21)
        self.assertEqual(contrast_ratio((.4,.4,.4),(.4,.4,.4)),1)
        with self.assertRaises(ValueError): contrast_ratio((1,0,2),(0,0,0))
    def test_coverage(self):
        self.assertIn('optical.glow',review_dimensions({})['pending'])
        reviews={key:{'status':'examined','reason':'fixture','evidence':'fixture','alternative':'retain'} for key in DIMENSIONS}
        self.assertEqual(review_dimensions(reviews)['status'],'COVERED_RELATIVE')
        del reviews['chromatic.saturation']
        self.assertEqual(review_dimensions(reviews)['pending'],('chromatic.saturation',))
        with self.assertRaises(ValueError): review_dimensions({'optical.glow':{'status':'examined'}})
    def test_protection(self):
        gates=self.gates();gates['theme']={'status':'fail','evidence':'fixture'}
        self.assertEqual(compare_design(gates,[self.obs(1,10)])['status'],'REJECTED')
        self.assertEqual(compare_design({},[self.obs(1,10)])['status'],'OPEN')
    def test_tradeoff(self):
        self.assertEqual(compare_design(self.gates(),[self.obs(1,2),self.obs(2,1)])['status'],'INCOMPARABLE')
        self.assertEqual(compare_design(self.gates(),[self.obs(1,2),self.obs(2,2)])['status'],'IMPROVED_RELATIVE')
        self.assertEqual(compare_design(self.gates(),[self.obs(1,None)])['status'],'OPEN')
        self.assertEqual(compare_design(self.gates(),[])['status'],'OPEN')
    def test_advisory(self):
        gates={'theme':{'status':'fail','evidence':'fixture'}}
        result=recommend_design(gates,[self.obs(1,2)])
        self.assertEqual(result['status'],'IMPROVED_RELATIVE')
        self.assertEqual(result['advisory_failed'],('theme',))
        self.assertEqual(recommend_design(gates,[self.obs(1,2)],protections=('theme',))['status'],'REJECTED')
    def test_scope_extension(self):
        record={'status':'examined','reason':'fixture','evidence':'fixture','alternative':'retain'}
        r=review_dimensions({'custom.signalling':record},extra_dimensions=('custom.signalling',),scope=('custom.signalling',))
        self.assertEqual(r['covered'],('custom.signalling',));self.assertEqual(len(r['outside_scope']),len(DIMENSIONS))
    def test_contrast_assessment(self):
        self.assertTrue(contrast_assessment((118/255,118/255,118/255),(1,1,1))['passes'])
        self.assertFalse(contrast_assessment((119/255,119/255,119/255),(1,1,1))['passes'])
        self.assertTrue(contrast_assessment((119/255,119/255,119/255),(1,1,1),large_text=True)['passes'])
        self.assertTrue(contrast_assessment((119/255,119/255,119/255),(1,1,1),non_text=True)['passes'])
        with self.assertRaises(ValueError): contrast_assessment((0,0,0),(1,1,1),large_text=1)

    def test_palette(self):
        self.assertAlmostEqual(srgb_to_oklab((1,0,0))[0],.62795536,places=7)
        red = srgb_to_oklch((1,0,0))
        self.assertAlmostEqual(red[1],.2576833,places=6)
        self.assertAlmostEqual(red[2],29.2339,places=3)
        self.assertIsNone(srgb_to_oklch((1,1,1))[2])
        self.assertIsNone(srgb_to_oklch((.5,.5,.5))[2])
        self.assertEqual(perceptual_distance((.2,.3,.4),(.2,.3,.4)),0)
        r=palette_report([(1,0,0),(0,1,0),(0,0,1)],(1,1,1))
        self.assertEqual(len(r['pairwise_distances']),3)
        self.assertGreater(r['minimum_distance'],0)
        self.assertLess(r['background_contrast'][1],3)
        self.assertIsNone(palette_report([(0,0,0)])['minimum_distance'])
    def test_large_rotation(self):
        for rot in (2**54,10**400,1e308,-1e308):
            self.assertEqual(regular_hues(4,rot),regular_hues(4,rot%360))
            self.assertEqual(offset_hues((0,1,2,3),rot),offset_hues((0,1,2,3),rot%360))
    def test_exact_changes(self):
        r=recommend_design({},[self.obs(-1e308,1e308)])
        self.assertEqual(r['status'],'IMPROVED_RELATIVE');self.assertIsInstance(r['changes'][0],int)
        self.assertEqual(recommend_design({},[self.obs(10**400,10**400+1)])['changes'],(1,))
        with self.assertRaises(ValueError): recommend_design({},[self.obs(True,2)])
    def test_iterator(self):
        self.assertEqual(recommend_design({},iter(()))['status'],'OPEN')
    def test_bad_input(self):
        with self.assertRaises(ValueError): regular_hues(2,float('nan'))
        with self.assertRaises(ValueError): contrast_ratio((True,0,0),(0,0,0))
        with self.assertRaises(ValueError): recommend_design({},[self.obs(1,float('inf'))])

if __name__=='__main__': unittest.main()

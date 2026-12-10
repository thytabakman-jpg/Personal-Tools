import unittest
from Tools import pedagogy as p


class PedagogyExtensionTests(unittest.TestCase):
    def test_advisory_visible_when_protection_open(self):
        r = p.recommend_design({'theme': {'status':'fail','evidence':'witness'}}, [], protections=('fidelity',))
        self.assertEqual(r['status'], 'OPEN')
        self.assertEqual(r['advisory_failed'], ('theme',))

    def test_missing_outcome_cannot_mask_invalid_observation(self):
        missing = {'basis':'same','baseline':1,'candidate':None,'direction':'higher'}
        bad = {'basis':'same','baseline':1,'candidate':True,'direction':'higher'}
        for pair in ((missing,bad),(bad,missing)):
            with self.assertRaises(ValueError):
                p.recommend_design({}, pair)

    def test_examined_and_nonapplicable_distinct(self):
        r = p.review_dimensions({'optical.glow':{'status':'not_applicable','reason':'text','evidence':'source'}},
                                scope=('optical.glow','optical.halo'))
        self.assertEqual(r['not_applicable'], ('optical.glow',))
        self.assertEqual(r['examined'], ())
        self.assertEqual(r['pending'], ('optical.halo',))

    def test_selective_revision(self):
        d = 'instructional.fidelity'
        w = {'status':'examined','reason':'fixture','evidence':'fixture','alternative':'retain'}
        obs = {k:{'basis':'v1','reviews':{d:w}} for k in ('a','b')}
        r = p.review_population(basis='collection-v2', scopes={'a':(d,), 'b':(d,)}, observations=obs,
                                unit_bases={'a':'v1','b':'v2'})
        self.assertEqual(r['units']['a']['freshness'], 'current')
        self.assertEqual(r['units']['b']['freshness'], 'stale')

    def test_learning_object_claims_not_certification(self):
        r = p.review_learning_object(object_id='valence', basis='v2', concepts=('valence','arousal'),
            relations=(('valence','contrasts','arousal'),), structures=('continuous',),
            objective='distinguish dimensions', learner='novice',
            evidence=({'kind':'prediction','source':'a','basis':'v1','claim':'useful'},
                      {'kind':'learner_outcome','source':'b','basis':'v2','claim':'reported'}))
        self.assertIn('axis',r['representation_candidates']['continuous'])
        self.assertEqual(r['learner_validation'],'HOST_REVIEW_REQUIRED')
        self.assertEqual(len(r['stale_evidence']),1)

    def test_learning_relation_rejects_unknown_node(self):
        with self.assertRaises(ValueError):
            p.review_learning_object(object_id='a',basis='v',concepts=('x',),relations=(('x','causes','y'),))

    def test_oklch_roundtrip(self):
        for rgb in ((1,0,0),(.2,.3,.4),(.5,.5,.5),(0,0,0),(1,1,1)):
            l,c,h = p.srgb_to_oklch(rgb)
            result = p.oklch_candidate(min(l,1), c, h or 0, fit=True)
            for actual, expected in zip(result['srgb'],rgb):
                self.assertAlmostEqual(actual, expected, places=5)

    def test_out_of_gamut_is_explicit(self):
        r=p.oklch_candidate(.6,.8,120)
        self.assertEqual(r['status'],'OUT_OF_GAMUT')
        self.assertIsNone(r['srgb'])
        r=p.oklch_candidate(.6,.8,120,fit=True)
        self.assertEqual(r['status'],'CHROMA_REDUCED')
        self.assertLess(r['used'][1],.8)
        self.assertTrue(all(0<=v<=1 for v in r['srgb']))

    def test_alpha_composition(self):
        self.assertEqual(p.composite_srgb((1,0,0),(0,0,1),.5),(.5,0,.5))
        with self.assertRaises(ValueError):
            p.composite_srgb((1,0,0),(0,0,1),True)

    def test_palette_roles_across_modes(self):
        r=p.review_palette_roles(modes={'light':{'text':(0,0,0),'bg':(1,1,1)},
                        'dark':{'bg':(0,0,0)}},
                        comparisons=(('text','bg','normal_text'),),role_links=(('text','bg'),))
        self.assertTrue(r['modes']['light']['contrast'][0]['assessment']['passes'])
        self.assertIsNone(r['modes']['dark']['contrast'][0]['assessment'])
        self.assertEqual(r['missing_mode_roles']['dark'],('text',))

    def test_svg_structure_and_mappings(self):
        r=p.inspect_svg('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title>Test</title><desc>Axis</desc><g id="axis"/><use href="#missing"/><g id="axis"/></svg>',concept_elements={'x':'axis','y':'other'})
        self.assertTrue(r['viewbox_valid'])
        self.assertTrue(r['title_present'])
        self.assertEqual(r['duplicate_ids'],('axis',))
        self.assertEqual(r['unresolved_references'],('missing',))
        self.assertEqual(r['missing_concept_elements'],('y',))

    def test_svg_unsafe_and_invalid_inputs(self):
        for source in ('<!DOCTYPE svg><svg/>','<svg>','<html/>'):
            with self.assertRaises(ValueError):
                p.inspect_svg(source)
        r=p.inspect_svg('<svg viewBox="0 0 -1 1"><script/><image href="https://example.org/a"/><g aria-labelledby="missing"/></svg>')
        self.assertFalse(r['viewbox_valid'])
        self.assertIn('script',r['active_or_style_features'])
        self.assertEqual(r['unresolved_references'],('missing',))
        self.assertEqual(r['external_references'],('https://example.org/a',))


if __name__ == '__main__':
    unittest.main()

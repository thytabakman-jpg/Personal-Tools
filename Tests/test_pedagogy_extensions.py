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


    def test_neutral_candidate_undefined_hue(self):
        l,c,h=p.srgb_to_oklch((.5,.5,.5))
        self.assertIsNone(h)
        self.assertIsNotNone(p.oklch_candidate(l,c,h)['srgb'])
        with self.assertRaises(ValueError):
            p.oklch_candidate(.5,.2,None)

    def test_collection_roles(self):
        r=p.review_palette_collection(reference_roles={'concept':(1,0,0),'text':(0,0,0)},
                       objects={'a':{'concept':(1,0,0)},'b':{'concept':(0,1,0),'extra':(0,0,1)}})
        self.assertEqual(r['objects']['a']['role_distance']['concept'],0)
        self.assertGreater(r['objects']['b']['role_distance']['concept'],0)
        self.assertEqual(r['objects']['a']['missing_reference_roles'],('text',))

    def test_gradient_samples_intermediate_stops(self):
        r=p.sample_gradient_contrast(((0,(1,1,1),1),(.37,(0,0,0),1),(1,(1,1,1),1)),
                                     (0,0,0),(1,1,1),samples=3)
        self.assertFalse(r['all_samples_pass'])
        self.assertEqual(r['minimum_sample']['position'],.37)
        self.assertEqual(r['minimum_sample']['ratio'],1)

    def test_gradient_alpha_and_reject_unordered(self):
        r=p.sample_gradient_contrast(((0,(0,0,0),0),(1,(0,0,0),0)),
                                     (0,0,0),(1,1,1),samples=2)
        self.assertAlmostEqual(r['minimum_sample']['ratio'],21)
        with self.assertRaises(ValueError):
            p.sample_gradient_contrast(((0,(0,0,0),1),(0,(1,1,1),1),(1,(0,0,0),1)),(0,0,0),(1,1,1))

    def test_svg_layout_selected_pairs(self):
        r=p.review_svg_layout(basis='mobile-render',viewport=(0,0,100,100),
                              boxes={'a':(0,0,20,20),'b':(10,10,20,20),'c':(90,95,20,20)},
                              check_pairs=(('a','b'),('a','missing'),('a','c')))
        self.assertEqual(r['outside_viewport']['c'],(0,0,10,15))
        self.assertEqual(tuple(x['intersection_area'] for x in r['pair_intersections']),(100,None,0))


    def test_native_collaboration_on_current_package(self):
        """Exercise actual native tools on the declared package, not empirical learning."""
        from pathlib import Path
        from Tools.architect import static_source_relationships
        from Tools.raise_the_ceiling import ComparisonBasis, run_raise_the_ceiling
        from ICC.icc import Capability, Action, Delta, run

        root = Path(__file__).resolve().parents[1]
        spec = 'Documentation/Tool Specifications/Pedagogy Specification.md'
        linked = ('Tools/pedagogy.py', 'Tests/test_pedagogy.py',
                  'Tests/test_pedagogy_package.py', 'Tests/test_pedagogy_extensions.py',
                  'Documentation/Visual Output Specification v1.0.md')
        sources = {name:(root/name).read_text(encoding='utf-8') for name in (spec,*linked)}

        def architecture():
            report = static_source_relationships(sources)
            targets = {r['target'] for r in report['references'] if r['source'] == spec}
            return {'resolved':tuple(sorted(targets)), 'ok':set(linked) <= targets}

        def pedagogy():
            gradient = p.sample_gradient_contrast(((0,(1,1,1),1),(.4,(0,0,0),1),(1,(1,1,1),1)),
                                                   (0,0,0),(1,1,1),samples=3)
            layout = p.review_svg_layout(basis='fixture',viewport=(0,0,100,100),
                                         boxes={'label':(90,0,20,10)})
            return {'gradient_minimum':gradient['minimum_sample'],
                    'overflow':layout['outside_viewport'],
                    'ok':not gradient['all_samples_pass'] and layout['outside_viewport']['label'][2]==10}

        def ceiling():
            groups = (('review_learning_object','representation_candidates'),
                      ('oklch_candidate','composite_srgb','review_palette_roles',
                       'review_palette_collection','sample_gradient_contrast'),
                      ('inspect_svg','review_svg_layout'))
            old = ('review_dimensions','regular_hues','offset_hues','contrast_ratio',
                   'compare_design','recommend_design','srgb_to_oklab','srgb_to_oklch',
                   'perceptual_distance','contrast_assessment','palette_report','review_population')
            frame = ComparisonBasis('optional capability surfaces','actual callable inventory',
                                    'learning colour SVG','Pedagogy package','v1.5 extensions',
                                    'existing API and atlas')
            result = run_raise_the_ceiling(frame=frame,baseline=(2,3,1),
                protections=('atlas','old_api'),continuation_admission={'current':True},
                candidates=({'id':'current','frame':frame,
                             'objectives':tuple(sum(callable(getattr(p,n,None)) for n in names) for names in groups),
                             'protection':{'atlas':len(p.DIMENSIONS)==106,
                                           'old_api':all(callable(getattr(p,n,None)) for n in old)}},))
            return {'ok':result['status']=='GAIN' and result['frontier']==('current',),
                    'comparison':result}

        registry = (Capability('Architect','native','package links',architecture),
                    Capability('Pedagogy','native','numerical fixture',pedagogy),
                    Capability('Raise the Ceiling','native','capability comparison',ceiling))
        def consume(state, receipt):
            return Delta(proved=((receipt.name,'checked native output'),)) if receipt.outcome['ok'] else Delta()
        result = run('Pedagogy v1.5 declared package collaboration',
                     tuple(c.name for c in registry),
                     discover=lambda state:registry,
                     propose=lambda state,caps,receipts:tuple(Action(n,{}) for n in state.remaining),
                     consume=consume,verify=lambda state,receipts:len(receipts)==3 and all(r.outcome['ok'] for r in receipts),
                     min_distinct_tools=3,max_calls=3,scope_reason='three-tool targeted package regression')
        self.assertEqual(result.status,'COMPLETE_RELATIVE')
        self.assertEqual(len(result.successful_tools),3)


if __name__ == '__main__':
    unittest.main()

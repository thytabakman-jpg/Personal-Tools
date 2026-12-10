import unittest
from fractions import Fraction
from Tools import pedagogy as p


class PedagogyMathTests(unittest.TestCase):
    def test_gradient_constant_and_alpha(self):
        r=p.bound_gradient_contrast(((0,(0,0,0),0),(1,(0,0,0),0)),(0,0,0),(1,1,1))
        self.assertEqual(r['status'],'NUMERIC_BOUND_PASS')
        self.assertAlmostEqual(r['upper_witness'],21)
        self.assertLess(r['gap'],.01)
        r=p.bound_gradient_contrast(((0,(0,0,0),0),(1,(0,0,0),0)),(0,0,0),(1,1,1),foreground_alpha=0)
        self.assertEqual(r['status'],'SAMPLE_FAIL')

    def test_bound_brackets_dense_samples(self):
        from random import Random
        rng=Random(9)
        for _ in range(20):
            rgb=lambda:tuple(rng.random() for _ in range(3))
            stops=((0,rgb(),rng.random()),(.37,rgb(),rng.random()),(1,rgb(),rng.random()))
            fg,bg=rgb(),rgb()
            alpha=rng.random()
            r=p.bound_gradient_contrast(stops,fg,bg,foreground_alpha=alpha,max_splits=128)
            dense=p.sample_gradient_contrast(stops,fg,bg,foreground_alpha=alpha,samples=1001)
            self.assertLessEqual(r['lower_estimate'],dense['minimum_sample']['ratio']+1e-9)
            self.assertLessEqual(r['lower_estimate'],r['upper_witness'])
            self.assertGreaterEqual(r['upper_witness'],1)
            # The adaptive witness may be lower than the independent grid.
            witness=p.sample_gradient_contrast(stops,fg,bg,foreground_alpha=alpha,samples=2)
            self.assertLessEqual(r['upper_witness'],witness['minimum_sample']['ratio']+1e-9)

    def test_gradient_refinement_gap_not_increased(self):
        stops=((0,(1,0,0),1),(1,(0,1,0),1))
        a=p.bound_gradient_contrast(stops,(0,0,0),(1,1,1),max_splits=0)
        b=p.bound_gradient_contrast(stops,(0,0,0),(1,1,1),max_splits=200,tolerance=.001)
        self.assertLessEqual(b['gap'],a['gap']+1e-9)
        self.assertGreaterEqual(b['lower_estimate'],a['lower_estimate']-1e-9)

    def test_robust_gain_and_uncertainty(self):
        def obs(a,b,d='higher',k='x'):
            return {'objective':k,'basis':'same','baseline':a,'candidate':b,'direction':d}
        self.assertEqual(p.compare_outcome_intervals([obs((1,2),(3,4))])['status'],'ROBUST_GAIN_RELATIVE')
        self.assertEqual(p.compare_outcome_intervals([obs((1,3),(2,4))])['status'],'OPEN')
        self.assertEqual(p.compare_outcome_intervals([obs((3,4),(1,2),'lower')])['status'],'ROBUST_GAIN_RELATIVE')
        self.assertEqual(p.compare_outcome_intervals([obs((1,2),(3,4)),obs((3,4),(1,2),k='y')])['status'],'ROBUST_TRADEOFF')
        self.assertEqual(p.compare_outcome_intervals([obs((Fraction(1,3),)*2,(Fraction(2,3),)*2)])['objectives']['x']['delta_interval'],('1/3','1/3'))
        with self.assertRaises(ValueError):
            p.compare_outcome_intervals([obs(None,(1,2)),obs((2,1),(1,2),k='y')])

    def test_cross_svg_bridges_and_sequence(self):
        r=p.review_learning_collection(objects={'a':('base',),'b':('advanced',),'c':('base','example')},
            concept_relations=(('base','prerequisite','advanced'),('advanced','applies_to','missing')),
            sequence=('b','a','c'),targets=('extra',))
        self.assertEqual(r['missing_concepts'],('extra','missing'))
        row=next(x for x in r['relations'] if x['relation'][1]=='prerequisite')
        self.assertEqual(row['sequence'],'LATER')
        self.assertEqual(row['shared_objects'],())
        self.assertEqual(r['concept_objects']['base'],('a','c'))

    def test_graph_cycles_and_dependency_closure(self):
        r=p.review_learning_collection(objects={'a':('a','b','c')},concept_relations=(
            ('a','prerequisite','b'),('b','prerequisite','a'),('b','prerequisite','c')))
        self.assertEqual(r['cyclic_prerequisites'],('a','b'))
        d={'palette':(), 'svg1':('palette','svg2'), 'svg2':('svg1',), 'lesson':('svg2',), 'other':()}
        self.assertEqual(p.affected_learning_objects(dependencies=d,changed=('palette',))['affected'],('lesson','palette','svg1','svg2'))
        self.assertEqual(p.affected_learning_objects(dependencies=d,changed=('palette',))['unchanged_in_graph'],('other',))
        with self.assertRaises(ValueError):
            p.affected_learning_objects(dependencies={'a':('unknown',)},changed=('a',))

    def test_native_math_and_ceiling(self):
        from Tools import show_me_the_math as sm
        from Tools.raise_the_ceiling import ComparisonBasis,run_raise_the_ceiling
        names=('bound_gradient_contrast','compare_outcome_intervals','review_learning_collection','affected_learning_objects','review_representation_bridges')
        package={'object_id':'Pedagogy-v1.6-math','kind':sm.TOOL,
            'signature':'declared evidence -> bounded mathematical reports',
            'definitions':{
                'bound_gradient_contrast':{'dependencies':['sample_gradient_contrast','contrast_ratio']},
                'sample_gradient_contrast':{'dependencies':['composite_srgb','contrast_ratio']},
                'contrast_ratio':{'dependencies':['linearization']},
                'linearization':{'dependencies':[]}, 'composite_srgb':{'dependencies':[]},
                'compare_outcome_intervals':{'dependencies':['rational_arithmetic']},
                'rational_arithmetic':{'dependencies':[]},
                'review_learning_collection':{'dependencies':['typed_concept_graph']},
                'affected_learning_objects':{'dependencies':['reverse_reachability']},
                'review_representation_bridges':{'dependencies':['typed_concept_graph','revision_identity']},
                'typed_concept_graph':{'dependencies':[]},'reverse_reachability':{'dependencies':[]},
                'revision_identity':{'dependencies':[]}},
            'load_bearing_symbols':list(names),'runtime_primitives':{},
            'obligations':{k:{'status':sm.SATISFIED} for k in sm.KIND_REQUIREMENTS[sm.TOOL]},
            'protected_behavior':['106 dimensions','existing callable interfaces'],
            'equivalence_tests':['native regression and numerical fixture tests'],
            'realizer':{'kind':'PYTHON_STDLIB_MODULE','min_python':(3,10),'embedded':True},
            'environment_contract':'stdlib module'}
        result=sm.show_me_the_math(package,{'providers':{},'self_file_present':True})
        self.assertEqual(result['status'],'STRUCTURAL_PASS')
        self.assertFalse(result['complete'])
        frame=ComparisonBasis('optional native surfaces','current module callable inventory',
                              'gradient uncertainty collection revision','Pedagogy package','v1.6','atlas')
        actual=tuple(int(callable(getattr(p,name,None))) for name in names)
        result=run_raise_the_ceiling(frame=frame,baseline=(0,0,0,0,0),protections=('atlas',),
            continuation_admission={'v1.6':True},candidates=({'id':'v1.6','frame':frame,
            'objectives':actual,'protection':{'atlas':len(p.DIMENSIONS)==106}},))
        self.assertEqual(result['status'],'GAIN')
        self.assertEqual(result['global_maximality'],'OPEN')


    def test_endpoints_pass_but_interior_fails(self):
        stops=((0,(1,0,0),1),(1,(0,.6,0),1))
        sampled=p.sample_gradient_contrast(stops,(0,0,0),(1,1,1),samples=2)
        self.assertTrue(sampled['all_samples_pass'])
        bounded=p.bound_gradient_contrast(stops,(0,0,0),(1,1,1))
        self.assertEqual(bounded['status'],'SAMPLE_FAIL')
        self.assertLess(bounded['upper_witness'],4.5)

    def test_bridge_cooccurrence_is_not_evidence(self):
        edge=('a','contrasts','b')
        coll=p.review_learning_collection(objects={'s1':('a','b'),'s2':('b',)},concept_relations=(edge,))
        w={'relation':edge,'source_object':'s1','target_object':'s2',
           'mechanism':'explicit comparison panel','evidence':'fixture','basis':'v1'}
        r=p.review_representation_bridges(basis='v2',collection=coll,witnesses=(w,))
        self.assertTrue(r['relations'][0]['cooccurs'])
        self.assertEqual(r['open_relations'],(edge,))
        self.assertEqual(len(r['relations'][0]['stale']),1)
        w['basis']='v2'
        self.assertEqual(p.review_representation_bridges(basis='v2',collection=coll,witnesses=(w,))['open_relations'],())
        w['source_object']='s2'
        with self.assertRaises(ValueError):
            p.review_representation_bridges(basis='v2',collection=coll,witnesses=(w,))


if __name__ == '__main__':
    unittest.main()

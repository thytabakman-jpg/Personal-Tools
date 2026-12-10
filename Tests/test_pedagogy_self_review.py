"""Pedagogy's own package as an instructional object; source-relative review."""
import inspect
import unittest
from pathlib import Path
from Tools import pedagogy as p

ROOT=Path(__file__).resolve().parents[1]
SPEC=ROOT/'Documentation'/'Tool Specifications'/'Pedagogy Specification.md'
BASIS='v1.7-self-review'


class SelfReviewTests(unittest.TestCase):
    def test_capability_guide_covers_native_public_api(self):
        public={k for k,v in vars(p).items() if inspect.isfunction(v)
                and v.__module__==p.__name__ and not k.startswith('_')}
        guide=p.capability_guide()
        names=[n for row in guide.values() for n in row['functions']]
        self.assertEqual(len(names),len(set(names)))
        self.assertEqual(set(names)|{'capability_guide'},public)
        self.assertIn('review_learning_object',p.capability_guide('orient')['functions'])
        with self.assertRaises(ValueError): p.capability_guide('unknown')

    def test_alignment_roles_and_no_evidence(self):
        r=p.review_instructional_alignment(basis=BASIS,objectives={'distinguish':'explain axes'},
            activities={'plot':{'role':'explanation','objectives':['distinguish']},
                        'transfer':{'role':'assessment','objectives':['distinguish']}})
        row=r['objectives']['distinguish']
        self.assertEqual(row['unrepresented_roles'],('practice',))
        self.assertEqual(row['reported_result'],'OPEN')

    def test_alignment_current_stale_and_mixed(self):
        act={'t':{'role':'assessment','objectives':['x']}}
        def witness(basis,result):
            return {'objective':'x','activity':'t','basis':basis,'source':'fixture','claim':'reported','result':result}
        args={'basis':'now','objectives':{'x':'classify a new example'},'activities':act}
        r=p.review_instructional_alignment(**args,evidence=[witness('old','met'),witness('now','not_met')])
        self.assertEqual(r['objectives']['x']['reported_result'],'NOT_MET_REPORTED')
        self.assertEqual(len(r['objectives']['x']['stale_evidence']),1)
        r=p.review_instructional_alignment(**args,evidence=[witness('now','met'),witness('now','not_met')])
        self.assertEqual(r['objectives']['x']['reported_result'],'MIXED')
        r=p.review_instructional_alignment(**args,evidence=[witness('now','met'),witness('now','open')])
        self.assertEqual(r['objectives']['x']['reported_result'],'OPEN')
        with self.assertRaises(ValueError):
            p.review_instructional_alignment(**{**args,'activities':{'t':{'role':'practice','objectives':['x']}}},
                                              evidence=[witness('now','met')])

    def test_source_relative_whole_tool_review(self):
        # Host-supplied source observations. No learner or rendering claims.
        md=SPEC.read_text(encoding='utf-8')
        source=Path(p.__file__).read_text(encoding='utf-8')
        rows={
            'orientation':('instructional.objective','## Start here',md,'task-oriented introduction','retain'),
            'navigation':('interaction.discoverability','def capability_guide(',source,'discoverable groups','retain'),
            'worked_example':('instructional.examples','Worked example',md,'one coherent concrete example','add further cases later'),
            'retrieval':('instructional.retrieval','Practice prompt:',md,'retrieval question','retain'),
            'alignment':('instructional.transfer','def review_instructional_alignment(',source,'objective/evidence linkage','retain'),
            'fidelity':('instructional.fidelity','Semantic judgments remain host-supplied',source,'host distinction','retain'),
            'colour':('semantic.identity','def review_palette_collection(',source,'cross-object roles','retain'),
            'svg':('instructional.representation','def inspect_svg(',source,'structural checks','retain'),
            'collection':('instructional.sequencing','def review_learning_collection(',source,'declared sequence','retain'),
            'uncertainty':('instructional.fidelity','def compare_outcome_intervals(',source,'bounded comparison','retain'),
            'accessibility':('instructional.accessibility','def contrast_assessment(',source,'bounded contrast','retain'),
            'revision':('interaction.error_recovery','def affected_learning_objects(',source,'change localization','retain'),
        }
        # The source uses a lowercase semantic phrase; normalize only the comparison.
        scopes={k:(v[0],) for k,v in rows.items()}
        obs={}
        for unit,(dim,anchor,body,reason,alternative) in rows.items():
            self.assertIn(anchor.casefold(),body.casefold())
            obs[unit]={'basis':BASIS,'reviews':{dim:{'status':'examined','reason':reason,
                'evidence':anchor,'alternative':alternative}}}
        scopes.update({'actual_learning':('instructional.retention','instructional.transfer'),
                       'actual_rendering':('spatial.overlap','photometric.contrast')})
        r=p.review_population(basis=BASIS,scopes=scopes,observations=obs)
        self.assertEqual(r['status'],'OPEN')
        self.assertEqual(r['totals']['covered'],12)
        self.assertEqual(r['totals']['pending'],4)
        self.assertEqual(r['totals']['missing'],2)
        self.assertIn('instructional.transfer',r['units']['actual_learning']['pending'])

    def test_documented_worked_example(self):
        self.assertEqual(p.representation_candidates(['multi_axis'])['multi_axis'][0],'coordinate_plot')
        r=p.review_instructional_alignment(basis='valence-lesson-v1',
            objectives={'distinguish':'Explain valence and arousal independently'},
            activities={k:{'role':role,'objectives':['distinguish']} for k,role in
                        (('plot','explanation'),('new-example','practice'),('transfer','assessment'))})
        self.assertEqual(r['objectives']['distinguish']['reported_result'],'OPEN')
        self.assertEqual(r['objectives']['distinguish']['unrepresented_roles'],())


if __name__=='__main__':
    unittest.main()

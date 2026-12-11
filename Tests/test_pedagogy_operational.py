"""Operational regression fixtures; synthetic measurements, not learner evidence."""
import hashlib
import unittest
from Tools import pedagogy as p
from Core.strategies import STRATEGIES

BASE = '<svg viewBox="0 0 100 100"><rect id="bg" fill="white" width="100" height="100"/><rect id="outline" fill="none" stroke="red"/><rect id="label" fill="#fff"/><text id="word">Actuality</text></svg>'
FIX = BASE.replace('id="bg" fill="white"', 'id="bg" fill="none"')
ROLES = {'bg':'transparent_background','label':'white_content'}

def frame(source, *, y=25, basis='now', paint='none'):
    return {'basis':basis,'source_sha256':hashlib.sha256(source.encode()).hexdigest(),
            'viewport':(0,0,100,100),'boxes':{'left':(5,25,20,20),'right':(50,y,20,20)},
            'paints':{'bg':paint,'label':'rgb(255, 255, 255)'}}

def review(source, **overrides):
    args=dict(source=source,basis='now',baseline=BASE,protected=('outline','label','word'),
              roles=ROLES,expected_frames=('dark','print'),alignments=(('top',('left','right')),))
    args.update(overrides)
    return p.review_svg_revision(**args)

class OperationalPedagogyTests(unittest.TestCase):
    def test_background_only_white_and_protected_content(self):
        r=review(BASE)
        self.assertEqual(r['status'],'FAIL')
        self.assertEqual({x['element']:x['disposition'] for x in r['white_fill_review']},
                         {'bg':'REPLACE_FILL_ONLY','label':'PRESERVE_WHITE'})
        self.assertEqual(r['preservation']['outline'],'PASS_RELATIVE')
        r=review(FIX,frames={k:frame(FIX) for k in ('dark','print')})
        self.assertEqual(r['status'],'PASS_RELATIVE')
        self.assertEqual(r['mathematics']['status'],'PASS_RELATIVE')

    def test_removing_outline_is_not_an_authorized_background_fix(self):
        broken=FIX.replace('<rect id="outline" fill="none" stroke="red"/>','')
        r=review(broken,frames={k:frame(broken) for k in ('dark','print')})
        self.assertEqual(r['status'],'FAIL')
        self.assertEqual(r['preservation']['outline'],'FAIL')

    def test_alignment_and_stale_frame(self):
        r=review(FIX,frames={'dark':frame(FIX,y=28),'print':frame(FIX,basis='old')})
        self.assertEqual(r['status'],'FAIL')
        self.assertEqual(r['mathematics']['frames']['dark']['alignment'],'FAIL')
        self.assertEqual(r['mathematics']['frames']['print']['alignment'],'OPEN')
        r=review(FIX,frames={'dark':frame(BASE),'print':frame(FIX)})
        self.assertEqual(r['status'],'OPEN')

    def test_css_computed_fill_can_contradict_source(self):
        r=review(FIX,frames={'dark':frame(FIX,paint='rgb(255, 255, 255)'),'print':frame(FIX)})
        self.assertEqual(r['status'],'FAIL')
        self.assertEqual(r['frames']['dark']['paint_roles']['bg'],'FAIL')

    def test_unknown_white_is_review_not_blind_removal(self):
        r=review(FIX,roles={'bg':'transparent_background'},
                 frames={k:frame(FIX) for k in ('dark','print')})
        self.assertEqual(r['status'],'OPEN')
        self.assertIn('unclassified_white_fill',r['open_items'])

    def test_default_task_dispatch_and_full_coverage(self):
        requested=[]
        def provider(needs,basis):
            requested.extend(needs)
            return {'basis':basis,'svg':{'source':FIX,'baseline':BASE,'protected':('outline',),
                'roles':ROLES,'expected_frames':('dark',),'frames':{'dark':frame(FIX)}},
                'names':[{'subject':'Actuality','qualifier':'','evidence':'fixture concept',
                           'subject_fit':3,'qualifier_fit':0}]}
        r=p.review_task(basis='now',kind='svg',evidence_provider=provider)
        self.assertEqual(len(r['coverage']['pending']),106)
        self.assertIn('render_frames',requested)
        self.assertEqual(r['results']['name']['status'],'SELECTED')
        self.assertIn('prose',r['results'])
        self.assertIn('mathematics',r['results']['svg'])
        self.assertIn('palette_roles',r['missing_evidence'])
        self.assertEqual(r['status'],'OPEN')

    def test_missing_inputs_and_scope(self):
        r=p.review_task(basis='now',kind='svg')
        self.assertIn('svg_source',r['missing_evidence'])
        self.assertEqual(r['status'],'OPEN')
        r=p.review_task(basis='now',kind='prose',full=False,text='Example')
        self.assertEqual(len(r['coverage']['pending']),1)
        with self.assertRaises(ValueError):
            p.review_task(basis='now',kind='svg',evidence_provider=lambda n,b:{'basis':'old'})

    def test_registered_collaboration_opportunities(self):
        hints={(h.family,h.operation) for h in STRATEGIES['Pedagogy']}
        self.assertTrue({('Name','select_name'),('Prose','assess_voice'),
                         ('Show Me the Math','assess_render_trace'),('Repair','run_repair')} <= hints)

if __name__=='__main__':
    unittest.main()

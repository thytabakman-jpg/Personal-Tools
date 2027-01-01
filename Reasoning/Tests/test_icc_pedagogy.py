"""Source-relative pedagogical qualification of ICC orientation and reporting."""
import unittest
from pathlib import Path
from ICC.icc import Capability, Action, Delta, run, explain_result
from Tools import pedagogy


class ICCPedagogyTests(unittest.TestCase):
    def test_three_independent_axes(self):
        r=run('two claims',('source','integration'),
              discover=lambda s:(Capability('source','1','inspect',lambda:'source evidence'),),
              propose=lambda s,c,rs:(Action('source',{}),) if not rs else (),
              consume=lambda s,rc:Delta(proved=(('source',rc.outcome),)),
              verify=lambda s,rs:True,min_distinct_tools=1,max_calls=20)
        report=explain_result(r)
        self.assertEqual(report['status'],'OPEN')
        self.assertEqual(report['obligations']['remaining_ids'],('integration',))
        self.assertEqual(report['participation']['shortfall'],0)
        self.assertEqual(report['call_budget']['unused_slots'],19)
        self.assertEqual(report['evidence_history'][0]['proved'],('source',))
        self.assertEqual(r.state.remaining,('integration',))

    def test_introduction_and_reopening_visible(self):
        caps=tuple(Capability(n,'1',n,lambda:'evidence') for n in ('first','second'))
        r=run('claim',('a',),discover=lambda s:caps,
              propose=lambda s,c,rs:(Action(('first','second')[len(rs)],{}),) if len(rs)<2 else (),
              consume=lambda s,rc:Delta(proved=(('a','evidence'),),introduced=(('b','dependency'),))
                   if rc.name=='first' else Delta(reopened=(('a','conflict'),)),
              verify=lambda s,rs:True,admit_obligation=lambda *args:True,min_distinct_tools=1)
        report=explain_result(r)
        self.assertEqual(report['obligations']['declared'],2)
        self.assertEqual(report['obligations']['discharged'],0)
        self.assertEqual(report['evidence_history'][0]['introduced'],('b',))
        self.assertEqual(report['evidence_history'][1]['reopened'],('a',))

    def test_failed_invocation_and_budget_are_not_progress(self):
        def fail(): raise RuntimeError('fixture')
        r=run('claim',('a',),discover=lambda s:(Capability('fail','1','fail',fail),),
              propose=lambda s,c,rs:(Action('fail',{}),),
              consume=lambda s,rc:Delta(),verify=lambda s,rs:True,max_calls=1,min_distinct_tools=1)
        report=explain_result(r)
        self.assertEqual(report['status'],'BUDGET')
        self.assertEqual(report['call_budget']['executed_with_error'],1)
        self.assertEqual(report['participation']['distinct_count'],0)
        self.assertEqual(report['obligations']['remaining'],1)
        with self.assertRaises(ValueError): explain_result({})

    def test_native_pedagogy_self_review(self):
        root=Path(__file__).resolve().parents[1]
        spec=(root/'ICC'/'ICC Specification.md').read_text(encoding='utf-8')
        evidence={'interaction.discoverability':('## Start here','route orientation'),
                  'instructional.examples':('### Worked example','worked residual example'),
                  'instructional.fidelity':('Current default m=10','aligned default'),
                  'semantic.state_encoding':('three dimensions','distinct axes')}
        reviews={}
        for dim,(anchor,reason) in evidence.items():
            self.assertIn(anchor,spec)
            reviews[dim]={'status':'examined','reason':reason,'evidence':anchor,
                          'alternative':'retain; compare actual comprehension later'}
        result=pedagogy.review_dimensions(reviews,scope=tuple(evidence)+('instructional.transfer',))
        self.assertEqual(len(result['examined']),4)
        self.assertEqual(result['pending'],('instructional.transfer',))
        self.assertEqual(result['status'],'OPEN')


if __name__=='__main__':
    unittest.main()

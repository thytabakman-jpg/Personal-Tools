import unittest
from pathlib import Path
from Tools import plan, pedagogy


class PlanPedagogyTests(unittest.TestCase):
    def setUp(self):
        self.packages=(plan.WorkPackage('review'),plan.WorkPackage('repair',('review',)),
                       plan.WorkPackage('publish',('repair',)),plan.WorkPackage('docs'))

    def evidence(self, *names, basis='r1'):
        return {k:{'basis':basis,'evidence':'fixture:'+k} for k in names}

    def test_ready_is_not_completion(self):
        r=plan.review_work_readiness(self.packages,basis='r1')
        self.assertEqual(r['graph_status'],'VALID_RELATIVE')
        self.assertEqual(r['ready'],('review','docs'))
        self.assertEqual(r['completed_reported'],())
        r=plan.review_work_readiness(self.packages,basis='r1',completion_evidence=self.evidence('review'))
        self.assertEqual(r['ready'],('repair','docs'))
        self.assertEqual(r['packages']['publish']['pending_predecessors'],('repair',))

    def test_stale_and_inconsistent_reported_evidence(self):
        r=plan.review_work_readiness(self.packages,basis='r2',completion_evidence=self.evidence('review'))
        self.assertEqual(r['packages']['review']['evidence_state'],'STALE')
        r=plan.review_work_readiness(self.packages,basis='r1',completion_evidence=self.evidence('repair','publish'))
        self.assertEqual(r['completed_reported'],())
        self.assertEqual(r['reconcile'],('repair','publish'))
        with self.assertRaises(ValueError):
            plan.review_work_readiness(self.packages,basis='r1',completion_evidence=self.evidence('unknown'))

    def test_missing_and_cycles_are_not_actionability(self):
        rows=(plan.WorkPackage('a',('b',)),plan.WorkPackage('b',('a',)),
              plan.WorkPackage('c',('external',)),plan.WorkPackage('d'))
        r=plan.review_work_readiness(rows,basis='r1',completion_evidence=self.evidence('a','b','c'))
        self.assertEqual(r['graph_status'],'OPEN')
        self.assertEqual(r['ready'],('d',))
        self.assertEqual(r['reconcile'],('a','b','c'))
        self.assertEqual(r['packages']['c']['missing_predecessors'],('external',))
        self.assertTrue(r['cycles'])

    def test_native_pedagogy_review(self):
        root=Path(__file__).resolve().parents[1]
        spec=(root/'Documentation'/'Tool Specifications'/'Plan Specification.md').read_text(encoding='utf-8')
        anchors={'interaction.discoverability':'## Start here','instructional.examples':'### Worked example',
                 'semantic.state_encoding':'Stale evidence','instructional.fidelity':'not automatically resource-ready'}
        reviews={}
        for dimension,anchor in anchors.items():
            self.assertIn(anchor,spec)
            reviews[dimension]={'status':'examined','reason':'source-level distinction',
                'evidence':anchor,'alternative':'retain and test transfer later'}
        result=pedagogy.review_dimensions(reviews,scope=tuple(anchors)+('instructional.transfer',))
        self.assertEqual(len(result['examined']),4)
        self.assertEqual(result['pending'],('instructional.transfer',))


if __name__=='__main__':
    unittest.main()

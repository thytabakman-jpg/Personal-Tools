import unittest
from fractions import Fraction
from itertools import product
from Tools.question import decision_footprint, DECISION_COORDINATES
from Tools.verify import review_selection_trial


class DecisionFootprintTests(unittest.TestCase):
    def test_exhaustive_finite_coordinate_comparison(self):
        for a,b,c in product((None,'x','y'),repeat=3):
            for complete in (False,True):
                rows={str(i):{k:(v,'prediction') for k in DECISION_COORDINATES if v is not None} for i,v in enumerate((a,b,c))}
                r=decision_footprint(basis='b',alternatives=rows,complete=complete)
                known={v for v in (a,b,c) if v is not None}
                expected='MATERIAL_IN_MODEL' if len(known)>1 else 'INVARIANT_IN_MODEL' if complete and None not in (a,b,c) else 'OPEN'
                self.assertEqual(r['status'],expected)
                self.assertEqual(bool(r['footprint']),len(known)>1)
                if len(known)>1:
                    p,q=r['coordinates']['policy']['witness_pair']
                    self.assertNotEqual(rows[p]['policy'][0],rows[q]['policy'][0])

    def test_partial_materiality_does_not_close_other_coordinates(self):
        r=decision_footprint(basis='b',alternatives={'a':{'policy':('go','s')},'b':{'policy':('hold','t')}},complete=True)
        self.assertEqual(r['footprint'],('policy',))
        self.assertEqual(len(r['unresolved']),5)

    def test_no_evidence_rejected(self):
        with self.assertRaises(ValueError):
            decision_footprint(basis='b',alternatives={'a':{'policy':('go','')}})


class SelectionTrialTests(unittest.TestCase):
    def row(self,s,chosen,receipt,rel,gain):
        return dict(surfaced=s,selected=chosen,receipt=receipt,relevant=rel,contribution=gain,review='fixture review')

    def test_known_miss_and_execution_precision(self):
        rows={'a':self.row(True,True,'a1',True,True),'b':self.row(False,False,None,True,None),'c':self.row(True,True,'c1',False,False)}
        r=review_selection_trial(basis='b',candidates=rows,reference_complete=True)
        self.assertEqual((r['opportunity_recall'],r['execution_precision']),(Fraction(1,2),Fraction(1,2)))
        self.assertEqual(r['missed_known_relevant'],('b',))

    def test_unknown_and_zero_denominator_not_zero_scores(self):
        r=review_selection_trial(basis='b',candidates={'a':self.row(False,False,None,None,None)},reference_complete=True)
        self.assertIsNone(r['opportunity_recall']); self.assertIsNone(r['execution_precision'])
        self.assertEqual(r['unknown_relevance'],('a',))
        r=review_selection_trial(basis='b',candidates={'a':self.row(True,True,'a1',True,None)},reference_complete=False)
        self.assertIsNone(r['opportunity_recall']); self.assertIsNone(r['execution_precision'])

    def test_claimed_execution_and_contribution_require_receipt(self):
        for row in (self.row(True,False,'a1',True,None),self.row(True,True,None,True,True),self.row(False,True,None,True,None)):
            with self.assertRaises(ValueError): review_selection_trial(basis='b',candidates={'a':row})

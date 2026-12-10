"""Bounded selection mechanism regressions, not semantic qualification."""
import unittest
from ICC.icc import Action, Capability, Delta, SelectionChoice, ActionReview, run, selection_profile


class SelectionReviewTests(unittest.TestCase):
    def execute(self, *, proposals=None, **options):
        caps = (Capability('first','1','fixture',lambda:'a',tool_id='A'),
                Capability('second','1','fixture',lambda:'b',tool_id='B'),
                Capability('omitted','1','fixture',lambda:'c',tool_id='C'))
        return run('select a candidate', ('x',), discover=lambda s:caps,
                   propose=lambda *a:iter((Action('first',{}),Action('second',{})) if proposals is None else proposals),
                   consume=lambda s,r:Delta(proved=(('x','fixture'),)),
                   verify=lambda s,r:True, min_distinct_tools=1, **options)

    def test_legacy_lazy_selection_census(self):
        r=self.execute()
        self.assertEqual(r.receipts[0].name,'first')
        q=r.selection_rounds[0]
        self.assertFalse(q.exhaustive)
        self.assertEqual(q.examined,(('first','ADMITTED'),))
        self.assertEqual(len(q.registered),3)
        counts=selection_profile(r)['families']
        self.assertEqual(counts['c']['not_examined_in_lazy_stream'],1)
        self.assertEqual(counts['c']['omitted_from_exhausted_stream'],0)

    def test_comparative_route_can_select_later_candidate(self):
        def compare(state,actions,caps,receipts):
            self.assertEqual(tuple(a.name for a in actions),('first','second'))
            self.assertEqual(len(caps),3)
            return SelectionChoice(1,'fixture comparison')
        r=self.execute(compare_actions=compare)
        self.assertEqual(r.status,'COMPLETE_RELATIVE')
        self.assertEqual(r.receipts[0].name,'second')
        self.assertTrue(r.selection_rounds[0].exhaustive)
        self.assertEqual(r.selection_rounds[0].comparison_evidence,'fixture comparison')
        self.assertEqual(r.selection_rounds[0].selected_index,1)
        self.assertEqual(len(r.receipts),1)
        counts=selection_profile(r)['families']
        self.assertEqual(counts['c']['omitted_from_exhausted_stream'],1)
        self.assertEqual(counts['b']['selected'],1)

    def test_unresolved_comparison_remains_open(self):
        r=self.execute(compare_actions=lambda *a:None)
        self.assertEqual(r.status,'OPEN')
        self.assertEqual(r.receipts,())
        self.assertIsNone(r.selection_rounds[0].selected)
        self.assertIn('comparative choice unresolved',r.reason)

    def test_invalid_comparison_cannot_dispatch(self):
        r=self.execute(compare_actions=lambda *a:SelectionChoice(9,'invalid'))
        self.assertEqual(r.status,'BLOCKED')
        self.assertEqual(r.receipts,())

    def test_comparison_cannot_bypass_review_or_count_duplicate_actions(self):
        def compare(state,actions,caps,receipts):
            self.assertEqual(tuple(a.name for a in actions),('second',))
            return SelectionChoice(0,'first rejected; duplicate excluded')
        r=self.execute(proposals=(Action('first',{}),Action('second',{}),Action('second',{})),
                       compare_actions=compare,
                       review_action=lambda s,c,a,r:ActionReview('REJECT' if c.name=='first' else 'ADMIT','fixture'))
        self.assertEqual(r.status,'COMPLETE_RELATIVE')
        self.assertEqual(r.selection_rounds[0].examined,(('first','REJECT'),('second','ADMITTED'),('second','DUPLICATE_PROPOSAL')))
        self.assertEqual(r.receipts[0].name,'second')
        self.assertEqual(selection_profile(r)['families']['b']['admitted'],1)

if __name__=='__main__':
    unittest.main()

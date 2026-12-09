"""Bounded goal-audit fixtures and finite independent membership oracles."""
import unittest
from itertools import product
from Tools import goal as g

class GoalApplicationTests(unittest.TestCase):
    def test_change_all_coordinate_subsets(self):
        a=g.GoalObject('x','t','i','s'); keys=('X','T','I','Sigma')
        for flags in product((False,True),repeat=4):
            changed={k for k,f in zip(keys,flags) if f}
            b=g.GoalObject(*(getattr(a,k)+'!' if k in changed else getattr(a,k) for k in keys))
            for auth in product((False,True),repeat=4):
                allowed={k:'authority' for k,f in zip(keys,auth) if f}
                result=g.audit_goal_change(before=a,after=b,authorized_changes=allowed)
                self.assertEqual(set(result['unapproved']),changed-set(allowed))
                self.assertEqual(result['status'],'DRIFT' if changed-set(allowed) else 'AUTHORIZED_CHANGE_RELATIVE' if changed else 'UNCHANGED')

    def test_trace_all_small_relations(self):
        for flags in product((False,True),repeat=4):
            links=tuple((w,o,'e') for (w,o),f in zip(product(('a','b'),('x','y')),flags) if f)
            r=g.audit_goal_trace(outcomes=('x','y'),work=('a','b'),links=links)
            self.assertEqual(r['missing_outcomes'],tuple(o for o in ('x','y') if not any(t[1]==o for t in links)))
            self.assertEqual(r['unlinked_work'],tuple(w for w in ('a','b') if not any(t[0]==w for t in links)))
            self.assertEqual(r['sufficiency'],'OPEN')

    def test_evidence_conflicts_and_staleness(self):
        for p,f,stale in product((False,True),repeat=3):
            rows=tuple(row for row,yes in zip((('p','x','now','PASS','e'),('f','x','now','FAIL','e'),('s','x','old','PASS','e')),(p,f,stale)) if yes)
            r=g.audit_goal_evidence(basis='now',outcomes=('x',),witnesses=rows)
            self.assertEqual(r['status'],'CONFLICT' if p and f else 'FAIL' if f else 'PASS_RELATIVE' if p else 'OPEN')
            self.assertEqual(len(r['evidence']['x']['stale']),int(stale))

    def test_portfolio_pairwise_not_joint(self):
        pairs=(('a','b'),('a','c'),('b','c'))
        for statuses in product((None,'OPEN','CONFLICT','COMPATIBLE'),repeat=3):
            rows=tuple((b,a,s,'e') for (a,b),s in zip(pairs,statuses) if s is not None)
            r=g.audit_goal_portfolio(goal_ids=('a','b','c'),relations=rows)
            self.assertEqual(r['status'],'CONFLICT' if 'CONFLICT' in statuses else 'OPEN' if None in statuses or 'OPEN' in statuses else 'PAIRWISE_REVIEWED_RELATIVE')
            self.assertEqual(r['joint_sufficiency'],'OPEN')

    def test_invalid_declarations(self):
        a=g.GoalObject('x','t','i','s')
        with self.assertRaises(ValueError):g.audit_goal_change(before=a,after=a,authorized_changes={'Z':'e'})
        with self.assertRaises(ValueError):g.audit_goal_trace(outcomes=('x',),work=('a',),links=(('a','z','e'),))
        with self.assertRaises(ValueError):g.audit_goal_evidence(basis='b',outcomes=('x',),witnesses=(('w','x','b','PASS','e'),('w','x','b','FAIL','e')))
        with self.assertRaises(ValueError):g.audit_goal_portfolio(goal_ids=('x','y'),relations=(('x','y','OPEN','e'),('y','x','CONFLICT','e')))

    def test_new_operations_discoverable_by_collaborators(self):
        from Core.strategies import opportunities
        cases=(('Plan','portfolio','audit_goal_portfolio'),('Verify','goal_evidence','audit_goal_evidence'),('Project Manager','work_relevance','audit_goal_trace'),('Reconcile','goal_drift','audit_goal_change'))
        for owner,need,op in cases:
            available=(('goal','Goal','1','available'),)
            hints=opportunities(owner,(need,),available)
            self.assertEqual(tuple(h.operation for h in hints),(op,))
            self.assertFalse(opportunities(owner,(need,),()))

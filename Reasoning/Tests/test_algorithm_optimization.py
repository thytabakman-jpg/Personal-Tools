"""Regression witnesses for shared SCC and indexed distinctness."""
import itertools
import unittest
from Core.core import cyclic_components
from Tools import architect, goal, plan

class AlgorithmOptimizationTests(unittest.TestCase):
    def test_exhaustive_three_node_graphs(self):
        nodes = ('a', 'b', 'c')
        edges = tuple(itertools.product(nodes, repeat=2))
        for mask in range(512):
            graph = {x: tuple(y for i, (z, y) in enumerate(edges) if z == x and mask & (1 << i)) for x in nodes}
            # Independent transitive-closure oracle, retaining reflexive paths
            # only when an actual self-loop or nonempty return path exists.
            reachable = {x: set(graph[x]) for x in nodes}
            for k in nodes:
                for x in nodes:
                    if k in reachable[x]:
                        reachable[x].update(reachable[k])
            expected = tuple(sorted({tuple(y for y in nodes if y in reachable[x] and x in reachable[y]) for x in nodes if x in reachable[x]}))
            self.assertEqual(cyclic_components(graph), expected)
            self.assertEqual(goal._dependency_cycles(graph), expected)
            self.assertEqual(plan._cyclic_components(graph), expected)
            self.assertEqual(architect.cyclic_components(graph), [list(c) for c in expected])

    def test_large_graph(self):
        graph = {str(i): (str(i+1),) if i < 2499 else () for i in range(2500)}
        self.assertEqual(plan._cyclic_components(graph), ())
        graph['2499'] = ('0',)
        self.assertEqual(plan._cyclic_components(graph), (tuple(sorted(graph)),))

    def test_pair_orientation_and_conflict_order(self):
        ids = ('z', 'a', 'm', 'b')
        rows = tuple(plan.DistinctnessJudgment(x,y,s) for x,y,s in [('a','z','SAME'),('m','a','SAME'),('b','m','SAME'),('b','z','DISTINCT'),('m','z','DISTINCT')])
        result = plan.audit_distinctness(ids, rows)
        self.assertEqual(result.status, 'CONFLICT')
        self.assertEqual(result.conflicts, (('z','b'),('z','m')))
        self.assertEqual(result.missing_pairs, (('a','b'),))

    def test_frontier_index_oracle(self):
        vals=(('PASS',0),('PASS',1),('OPEN',None))
        criteria=(plan.Criterion('x','MAX'),plan.Criterion('y','MIN'))
        for vectors in itertools.product(itertools.product(vals,repeat=2),repeat=3):
            rows=tuple(plan.PlanCandidate(str(i),'f',(plan.Gate('g','PASS',('e',)),),tuple(plan.CriterionValue(k,status,value,('e',) if status=='PASS' else ()) for k,(status,value) in zip(('x','y'),vec))) for i,vec in enumerate(vectors))
            result=plan.evaluate_frontier(rows,criteria)
            eligible=[x.candidate_id for x in result.assessments if x.status=='ADMISSIBLE']
            expected=[]
            for cid in eligible:
                related=[r for r in result.comparisons if cid in (r.left_id,r.right_id)]
                dominated=any((r.status=='DOMINATES' and r.right_id==cid) or (r.status=='DOMINATED_BY' and r.left_id==cid) for r in related)
                if not dominated and all(r.status not in ('OPEN','CONFLICT','STALE') for r in related) and (related or all(v.status=='PASS' for v in rows[int(cid)].criteria)):
                    expected.append(cid)
            self.assertEqual(result.certified_frontier,tuple(expected))

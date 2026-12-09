"""Independent witnesses for the bounded mathematical optimization campaign."""
import unittest
from itertools import product
from types import SimpleNamespace
from Tools import plan, multiobject, show_me_the_math as math, reconcile, pedagogy

class MathCampaignTests(unittest.TestCase):
    def test_phase_equivalence_all_four_node_directed_graphs(self):
        ids = ('d','b','a','c')
        edges = [(a,b) for a in ids for b in ids if a != b]
        for flags in product((False, True), repeat=len(edges)):
            graph = {a: set() for a in ids}
            for (a,b), flag in zip(edges,flags):
                if flag: graph[a].add(b)
            p = SimpleNamespace(work_packages=tuple(plan.WorkPackage(a, tuple(b)) for a,b in graph.items()))
            phases=[]
            while graph:
                ready=tuple(sorted(a for a,b in graph.items() if not b))
                if not ready: break
                phases.append(ready)
                graph={a:b-set(ready) for a,b in graph.items() if a not in ready}
            if graph:
                with self.assertRaisesRegex(ValueError,'PHASE_GRAPH_NOT_ACTIONABLE'):
                    plan.dependency_phases(p)
            else: self.assertEqual(plan.dependency_phases(p),tuple(phases))

    def test_plan_one_shot_criteria_and_admitted_pairs(self):
        def candidate(id, status, value):
            return plan.PlanCandidate(id,'f',(plan.Gate('g',status,('e',)),),(plan.CriterionValue('v','PASS',value,('e',)),))
        rows=(candidate('a','PASS',1),candidate('b','FAIL',100),candidate('c','PASS',2))
        criteria=(plan.Criterion('v','MAX'),)
        expected=plan.evaluate_frontier(rows,criteria)
        self.assertEqual(plan.evaluate_frontier(rows,iter(criteria)),expected)
        self.assertEqual(tuple((p.left_id,p.right_id) for p in expected.comparisons),(('a','c'),))
        self.assertEqual(expected.certified_frontier,('c',))

    def test_math_large_domain_and_invalid_membership(self):
        domain=tuple(range(2048))
        expected={x:2*x+1 for x in domain}
        result=math.discover_finite(((1,2),(0,1)),domain,expected,math.evaluate_polynomial)
        self.assertEqual((result.status,result.candidate),('VERIFIED',(1,2)))
        with self.assertRaises(ValueError):
            math.discover_finite(((1,2),),domain,{2048:1},math.evaluate_polynomial)

    def test_reference_postings_against_scan(self):
        ids=('z','a','m'); targets=ids+('external',)
        for flags in product((False,True),repeat=12):
            graph={a:tuple(b for j,b in enumerate(targets) if flags[i*4+j]) for i,a in enumerate(ids)}
            objects=tuple(multiobject.FrozenObject(a, "unit", "scope", "target", dependencies=graph[a]) for a in ids)
            provider=multiobject.DeclaredReferenceProvider(objects,{a:'e' for a in ids})
            result=provider.joint(objects,route_id='test')
            actual=[(f.support,f.relation_type,f.grounds) for f in result.findings if f.relation_type!='DECLARED_REFERENCE_CYCLE']
            expected=[]
            for source in ids:
                for target in sorted(set(graph[source]) & set(ids)):
                    expected.append((tuple(a for a in ids if a in (source,target)),'DECLARED_REFERENCE',(source,target)))
            for target in sorted({t for values in graph.values() for t in values}):
                support=tuple(a for a in ids if target in graph[a])
                if len(support)>1: expected.append((support,'COMMON_REFERENCE_TARGET',(target,)))
            self.assertEqual(actual,expected)

    def test_revision_coordinate_validation(self):
        keys=('a','b'); base={a:reconcile.Assertion(a,'v','base') for a in keys}
        revisions={str(i):{a:reconcile.Assertion(a,'v',str(i)) for a in keys} for i in range(20)}
        result=reconcile.reconcile_revisions(keys,base,revisions)
        self.assertEqual(result['state'],{'a':'v','b':'v'})
        revisions['bad']={'c':reconcile.Assertion('c','v','bad')}
        with self.assertRaises(ValueError): reconcile.reconcile_revisions(keys,base,revisions)

    def test_population_index_preserves_order_and_counts(self):
        dims=tuple(sorted(pedagogy.DIMENSIONS)); seen=dims[::2]
        reviews={d:{'status':'examined','reason':'r','evidence':'e','alternative':'retain'} for d in seen}
        result=pedagogy.review_population(basis='b',scopes={'a':dims},observations={'a':{'basis':'b','reviews':reviews}})
        self.assertEqual(result['totals']['covered'],len(seen))
        self.assertEqual(result['totals']['pending'],len(dims)-len(seen))
        self.assertEqual(result['units']['a']['covered'],seen)

import unittest
from Tools.multiobject import run_multiobject

class MultiObjectTests(unittest.TestCase):
    def test_entrypoint_imports(self):
        self.assertTrue(callable(run_multiobject))


class MultiObjectContractTests(unittest.TestCase):
    def test_all_three_node_reference_graphs(self):
        from itertools import product
        from Tools.multiobject import FrozenObject, DeclaredReferenceProvider
        ids = ("a", "b", "c")
        for edges in product((False, True), repeat=9):
            objects = tuple(FrozenObject(n, "node", "graph", "declared edges",
                dependencies=tuple(m for j,m in enumerate(ids) if edges[3*i+j]))
                for i,n in enumerate(ids))
            provider = DeclaredReferenceProvider(objects, {n:"fixture" for n in ids})
            r = run_multiobject(objects, provider)
            self.assertEqual(r.status, "CLOSED_RELATIVE", (edges, r.blocker))
            expected = {(n,m) for i,n in enumerate(ids) for j,m in enumerate(ids) if edges[3*i+j]}
            self.assertEqual({f.grounds for f in r.state.joint_route.findings
                              if f.relation_type == "DECLARED_REFERENCE"}, expected)
            self.assertEqual(len(r.state.pair_routes), 3)
            self.assertTrue(all(x.status == "PAIRWISE_RECOVERABLE" for x in r.state.residuals))

    def test_same_id_different_claim_and_low_arity_residual_are_open(self):
        from Tools.multiobject import (FrozenObject, DeclaredReferenceProvider, RouteResult,
            RelationFinding, ResidualJudgment, ReconciledFinding)
        objects = tuple(FrozenObject(n, "node", "graph", "relations") for n in ("a", "b", "c"))
        class Provider(DeclaredReferenceProvider):
            higher = False
            def joint(self, objects, *, route_id):
                return RouteResult(route_id, "FULL_JOINT", ("a", "b", "c"),
                    (RelationFinding("same", ("a", "b"), "R", ("first",)),), isolation_receipt="fixture")
            def pair(self, left, right, *, route_id):
                support = (left.object_id, right.object_id)
                findings = (RelationFinding("same", support, "R", ("second",)),) if support == ("a", "b") else ()
                return RouteResult(route_id, "PAIR", support, findings, isolation_receipt="fixture")
            def challenge_reducibility(self, *args):
                return (ResidualJudgment("same", "HIGHER_ORDER_RESIDUAL" if self.higher else "PAIRWISE_RECOVERABLE"),)
            def reconcile(self, *args):
                return (ReconciledFinding("same", "CONVERGENT"),)
        p = Provider(objects, {n.object_id:"fixture" for n in objects})
        r = run_multiobject(objects, p)
        self.assertEqual((r.status, r.blocker), ("OPEN", "MULTIOBJECT_FINDING_ID_CONFLICT:same"))
        p.higher = True
        r = run_multiobject(objects, p)
        self.assertEqual((r.status, r.blocker), ("OPEN", "MULTIOBJECT_HIGHER_ORDER_SUPPORT_INSUFFICIENT"))


class ProjectionHierarchyTests(unittest.TestCase):
    def test_all_256_binary_ternary_relations_against_independent_oracle(self):
        from itertools import product, combinations
        from Tools.multiobject import analyze_projection_hierarchy
        universe = tuple(product('01', repeat=3))
        domains = [('0', '1')]*3
        for flags in product((False, True), repeat=8):
            allowed = {r for r, keep in zip(universe, flags) if keep}
            expected = []
            for k in range(1, 4):
                residual = {r for r in universe if r not in allowed and all(
                    any(all(a[i] == r[i] for i in s) for a in allowed)
                    for s in combinations(range(3), k))}
                expected.append(residual)
                if not residual:
                    break
            actual = analyze_projection_hierarchy(domains, allowed)
            self.assertEqual(actual.status, 'CLOSED_RELATIVE')
            self.assertEqual(actual.minimum_order, len(expected))
            self.assertEqual([l.residual_count for l in actual.levels], list(map(len, expected)))
            for level, residual in zip(actual.levels, expected):
                self.assertEqual(level.witness, min(residual) if residual else None)

    def test_parity_and_reducible_control_through_six_coordinates(self):
        from itertools import product
        from Tools.multiobject import analyze_projection_hierarchy
        for n in range(3, 7):
            universe = tuple(product('01', repeat=n))
            parity = [r for r in universe if sum(map(int, r)) % 2 == 0]
            control = [r for r in universe if r[0] == r[1]]
            a = analyze_projection_hierarchy([('0', '1')]*n, parity)
            b = analyze_projection_hierarchy([('0', '1')]*n, control)
            self.assertEqual(a.minimum_order, n)
            self.assertEqual(b.minimum_order, 2)
            self.assertEqual(a.levels[-2].residual_count, 2**(n-1))
            self.assertEqual(b.levels[-1].residual_count, 0)

    def test_nonbinary_mixed_domain_and_permutation(self):
        from itertools import product
        from Tools.multiobject import analyze_projection_hierarchy
        domains = [('a', 'b', 'c'), ('0', '1'), ('x', 'y')]
        rows = [r for r in product(*domains) if r != ('a', '0', 'x')]
        a = analyze_projection_hierarchy(domains, rows)
        b = analyze_projection_hierarchy(domains[::-1], [r[::-1] for r in rows])
        self.assertEqual(a.minimum_order, 3)
        self.assertEqual(b.minimum_order, 3)
        self.assertEqual([l.residual_count for l in a.levels], [1,1,0])

    def test_budget_preserves_lower_bound_without_claiming_closure(self):
        from itertools import product
        from Tools.multiobject import analyze_projection_hierarchy
        domains = [('0', '1')]*3
        allowed = [r for r in product(*domains) if sum(map(int, r)) % 2 == 0]
        a = analyze_projection_hierarchy(domains, allowed, max_universe=7)
        b = analyze_projection_hierarchy(domains, allowed, max_work=24)
        self.assertEqual((a.status, a.minimum_order, a.blocker), ('OPEN', None, 'UNIVERSE_BUDGET'))
        self.assertEqual((b.status, b.minimum_order, b.lower_bound, b.work), ('OPEN', None, 2, 24))
        self.assertEqual(b.levels[0].residual_count, 4)

    def test_validation(self):
        from Tools.multiobject import analyze_projection_hierarchy
        for domains, rows in [([('0',)]*2, []), ([('0','0')]*3, []),
                              ([('0',)]*3, [('0','0','1')]), ([('0',)]*3, '000')]:
            with self.assertRaises(ValueError):
                analyze_projection_hierarchy(domains, rows)
        with self.assertRaises(ValueError):
            analyze_projection_hierarchy([('0',)]*3, [], max_work=True)


class AdaptiveProjectionTests(unittest.TestCase):
    def test_exhaustive_ternary_equivalence(self):
        from itertools import product
        from Tools.multiobject import analyze_projection_hierarchy, analyze_adaptive_projection_rank
        universe = tuple(product('01', repeat=3))
        for flags in product((False, True), repeat=8):
            rows = [r for r, keep in zip(universe, flags) if keep]
            a = analyze_adaptive_projection_rank([('0','1')]*3, rows)
            b = analyze_projection_hierarchy([('0','1')]*3, rows)
            self.assertEqual(a.status, 'CLOSED_RELATIVE')
            self.assertEqual((a.minimum_order, a.lower_bound, a.upper_bound), (b.minimum_order,)*3)
            if a.witness:
                from itertools import combinations
                self.assertNotIn(a.witness, rows)
                self.assertTrue(all(any(all(a.witness[i] == r[i] for i in s) for r in rows)
                                    for s in combinations(range(3), a.minimum_order-1)))

    def test_seeded_mixed_and_binary_relations(self):
        from itertools import product
        import random
        from Tools.multiobject import analyze_projection_hierarchy, analyze_adaptive_projection_rank
        rng = random.Random(542)
        for domains in [[('0','1')]*n for n in range(4,7)] + [[('a','b','c'),('0','1'),('x','y'),('1',)]]:
            universe = tuple(product(*domains))
            for p in (.1,.3,.5,.9):
                for _ in range(10):
                    rows = [r for r in universe if rng.random() < p]
                    a = analyze_adaptive_projection_rank(domains, rows)
                    b = analyze_projection_hierarchy(domains, rows)
                    self.assertEqual((a.status, a.minimum_order), ('CLOSED_RELATIVE', b.minimum_order))

    def test_bounded_search_never_overstates(self):
        from itertools import product
        from Tools.multiobject import analyze_adaptive_projection_rank
        domains = [('0','1')]*4
        rows = [r for r in product(*domains) if sum(map(int,r))%2==0]
        for budget in (0,1,10,40,100,500,1000,10000):
            a = analyze_adaptive_projection_rank(domains, rows, max_work=budget)
            self.assertLessEqual(a.work,budget)
            self.assertLessEqual(a.lower_bound,4)
            self.assertGreaterEqual(a.upper_bound,4)
            self.assertLessEqual(a.forbidden_checked,a.forbidden_total)
            if a.status == 'OPEN':
                self.assertIsNone(a.minimum_order)
            else:
                self.assertEqual(a.minimum_order,4)
        a = analyze_adaptive_projection_rank(domains,rows,max_universe=1)
        self.assertEqual((a.status,a.blocker),('OPEN','UNIVERSE_BUDGET'))
        self.assertEqual(analyze_adaptive_projection_rank(domains,[],max_universe=0,max_work=0).minimum_order,1)

    def test_early_exact_certificate(self):
        from itertools import product
        from Tools.multiobject import analyze_adaptive_projection_rank
        for n in range(3,8):
            domains = [('0','1')]*n
            rows = [r for r in product(*domains) if sum(map(int,r))%2==0]
            a = analyze_adaptive_projection_rank(domains,rows)
            self.assertEqual((a.minimum_order,a.forbidden_checked),(n,1))
            self.assertEqual(a.witness, ('0',)*(n-1)+('1',))

    def test_provider_integration_and_open(self):
        from itertools import product
        import json
        from Tools.multiobject import FrozenObject, FiniteRelationProvider, run_multiobject
        objects = tuple(FrozenObject(x,'variable','finite domain','constraint') for x in 'abcd')
        domains = [('0','1')]*4
        universe = list(product(*domains))
        for rows, expected, residual in [
            ([r for r in universe if sum(map(int,r))%2==0],4,'HIGHER_ORDER_RESIDUAL'),
            ([r for r in universe if r[0]==r[1]],2,'PAIRWISE_RECOVERABLE'),
            ([r for r in universe if r[0]=='0'],1,'PAIRWISE_RECOVERABLE'),
            ([],1,'PAIRWISE_RECOVERABLE'),(universe,1,'PAIRWISE_RECOVERABLE')]:
            provider = FiniteRelationProvider(objects,domains,rows,complete=True,source_evidence='fixture')
            r = run_multiobject(objects,provider)
            self.assertEqual(r.status,'CLOSED_RELATIVE',r.blocker)
            self.assertEqual(len(r.state.pair_routes),6)
            self.assertEqual(r.state.residuals[0].status,residual)
            self.assertEqual(json.loads(r.state.view_results[0].findings[0].grounds[0])['minimum_order'],expected)
            rerun = run_multiobject(objects,provider,previous_signature=r.recurrence_signature)
            self.assertFalse(rerun.material_delta)
        rows = [r for r in universe if sum(map(int,r))%2==0]
        for kw in ({'max_work':0},{'max_universe':1},{'max_work':95}):
            p=FiniteRelationProvider(objects,domains,rows,complete=True,source_evidence='fixture',**kw)
            r=run_multiobject(objects,p)
            self.assertEqual(r.status,'OPEN')
        p = FiniteRelationProvider(objects,domains,[r for r in universe if r[0]=='0'],complete=True,source_evidence='fixture',max_work=96)
        bounded = run_multiobject(objects,p)
        self.assertEqual(bounded.status,'OPEN')
        self.assertEqual(bounded.state.residuals[0].status,'PAIRWISE_RECOVERABLE')
        self.assertEqual(bounded.state.view_results[0].status,'OPEN')
        with self.assertRaises(ValueError):
            FiniteRelationProvider(objects,domains,rows,complete=False,source_evidence='sample')
        with self.assertRaises(ValueError):
            FiniteRelationProvider(objects,domains,rows,complete=True,source_evidence='')
        self.assertEqual(run_multiobject(objects[::-1],provider).status,'OPEN')

    def test_every_fixed_pair_can_be_essential_for_binary_join(self):
        from itertools import combinations, product
        for n in range(3,7):
            u = tuple(product('01', repeat=n))
            pairs = tuple(combinations(range(n),2))
            for missing in pairs:
                rows = {r for r in u if r[missing[0]] == r[missing[1]]}
                scopes = [s for s in pairs if s != missing]
                projections = [(i,j,{(r[i],r[j]) for r in rows}) for i,j in scopes]
                self.assertEqual({r for r in u if all((r[i],r[j]) in p for i,j,p in projections)},set(u))
                self.assertNotEqual(rows,set(u))


class EvidenceRuleProviderTests(unittest.TestCase):
    @staticmethod
    def fixture(ids='abcd', *, complete=True, max_work=200_000, facts=(), rules=()):
        from Tools.multiobject import (FrozenObject, SemanticSource, SemanticSpan, SemanticLiteral,
                                       SemanticFact, SemanticRule, EvidenceRuleProvider)
        objects=tuple(FrozenObject(x,'document','declared ledger','signed implications') for x in ids)
        sources=tuple(SemanticSource(x,'evidence for '+x) for x in ids)
        def spans(support):
            return tuple(SemanticSpan(x,0,len('evidence for '+x),'evidence for '+x) for x in support)
        def literal(x):
            return SemanticLiteral(x.lstrip('!'),not x.startswith('!'))
        fs=tuple(SemanticFact('F'+str(i),literal(a),spans(s)) for i,(a,s) in enumerate(facts))
        rs=tuple(SemanticRule('R'+str(i),tuple(map(literal,p)),literal(c),spans(s)) for i,(p,c,s) in enumerate(rules))
        return objects, EvidenceRuleProvider(objects,sources,fs,rs,complete=complete,max_work=max_work)

    def test_pair_composition_vs_joint_rule_and_minimal_support(self):
        objects,p=self.fixture(facts=(('A','a'),('B','b'),('C','c'),('C','d')),
            rules=((('A','B'),'AB','ab'),(('AB','C'),'ABC','c'),(('A','B','C'),'joint','abc')))
        out=run_multiobject(objects,p)
        self.assertEqual(out.status,'CLOSED_RELATIVE',out.blocker)
        self.assertEqual(len(out.state.pair_routes),6)
        rows={(f.grounds[0],''.join(f.support)):r.status for f,r in zip(out.state.joint_route.findings,out.state.residuals)}
        self.assertEqual(rows['ABC','abc'],'PAIRWISE_RECOVERABLE')
        self.assertEqual(rows['joint','abc'],'HIGHER_ORDER_RESIDUAL')
        # The 'ABC' rule itself is supported by c; alternative C from d cannot
        # remove c from its proof, hence abcd is dominated by abc.
        self.assertNotIn(('ABC','abcd'),rows)
        self.assertIn(('C','d'),rows)
        self.assertTrue(all(f.evidence for f in out.state.joint_route.findings))

    def test_conflict_no_explosion_no_negation_as_failure(self):
        objects,p=self.fixture(facts=(('X','a'),('!X','b'),('Y','c')),
            rules=((('!Y',),'Z','d'),(('Y',),'W','d')))
        out=run_multiobject(objects,p)
        self.assertEqual(out.status,'CONFLICT')
        claims={f.grounds for f in out.state.joint_route.findings}
        self.assertIn(('X','POSITIVE'),claims); self.assertIn(('X','NEGATIVE'),claims)
        self.assertIn(('W','POSITIVE'),claims); self.assertNotIn(('Z','POSITIVE'),claims)
        self.assertNotIn(('Y','NEGATIVE'),claims)
        self.assertEqual(sum(r.status=='CONFLICT' for r in out.state.residuals),2)

    def test_open_ledger_and_budget_do_not_prove_irreducibility(self):
        for opts in ({'complete':False},{'max_work':1}):
            objects,p=self.fixture(facts=(('J','abc'),('A','a')),**opts)
            out=run_multiobject(objects,p)
            self.assertEqual(out.status,'OPEN')
            self.assertNotIn('HIGHER_ORDER_RESIDUAL',[r.status for r in out.state.residuals])
        objects,p=self.fixture(facts=(('J','abc'),),max_work=1)
        out=run_multiobject(objects,p)
        self.assertEqual(out.status,'CLOSED_RELATIVE') # one seed, no rule work

    def test_exact_source_spans_and_input_validation(self):
        from Tools.multiobject import SemanticFact, SemanticSpan, SemanticLiteral, SemanticSource, EvidenceRuleProvider
        objects,p=self.fixture()
        sources=tuple(SemanticSource(x,'evidence for '+x) for x in 'abcd')
        with self.assertRaisesRegex(ValueError,'INVALID_SOURCE_SPAN'):
            EvidenceRuleProvider(objects,sources,[SemanticFact('F',SemanticLiteral('X'),(SemanticSpan('a',0,8,'fake'),))],[],complete=True)
        with self.assertRaisesRegex(ValueError,'ONE_SOURCE'):
            EvidenceRuleProvider(objects,sources[:-1],[],[],complete=True)
        with self.assertRaisesRegex(ValueError,'EXPLICIT_COMPLETENESS'):
            EvidenceRuleProvider(objects,sources,[],[],complete=None)

    def test_support_antichains_against_independent_subset_oracle(self):
        from itertools import combinations
        import random
        rng=random.Random(413)
        ids='abcd'; atoms=('A','B','C','D','!A','!B')
        scopes=[''.join(s) for k in range(1,5) for s in combinations(ids,k)]
        for _ in range(100):
            facts=tuple((rng.choice(atoms),rng.choice(scopes)) for i in range(5))
            rules=tuple((tuple(rng.sample(atoms,rng.randint(1,3))),rng.choice(atoms),rng.choice(scopes)) for i in range(8))
            objects,p=self.fixture(facts=facts,rules=rules)
            def oracle(pair_only):
                recovered={}
                for scope in map(frozenset,scopes):
                    known={a for a,s in facts if set(s)<=scope and (not pair_only or len(s)<=2)}
                    eligible=[(prem,c) for prem,c,s in rules if set(s)<=scope and (not pair_only or len(s)<=2)]
                    while True:
                        more={c for prem,c in eligible if set(prem)<=known}
                        if more<=known: break
                        known|=more
                    for a in known: recovered.setdefault(a,set()).add(scope)
                return {(a,s) for a,ss in recovered.items() for s in ss if not any(t<s for t in ss)}
            out=run_multiobject(objects,p)
            self.assertIn(out.status,('CLOSED_RELATIVE','CONFLICT'),out.blocker)
            def observed(route):
                return {((('!' if f.grounds[1]=='NEGATIVE' else '')+f.grounds[0]),frozenset(f.support)) for f in route.findings}
            self.assertEqual(observed(out.state.joint_route),oracle(False))
            self.assertEqual(observed(out.state.pair_synthesis),oracle(True))

    def test_reentry_source_change_and_incomparable_supports(self):
        objects,p=self.fixture(facts=(('X','ab'),('X','cd')))
        out=run_multiobject(objects,p)
        self.assertEqual(out.status,'CLOSED_RELATIVE')
        self.assertEqual({f.support for f in out.state.joint_route.findings},{('a','b'),('c','d')})
        self.assertFalse(run_multiobject(objects,p,previous_signature=out.recurrence_signature).material_delta)
        from Tools.multiobject import SemanticSource, EvidenceRuleProvider
        sources=[SemanticSource(x,'evidence for '+x+(' new' if x=='a' else '')) for x in 'abcd']
        p2=EvidenceRuleProvider(objects,sources,p.facts,p.rules,complete=True)
        self.assertTrue(run_multiobject(objects,p2,previous_signature=out.recurrence_signature).material_delta)

    def test_proof_replay_rejects_forged_claim_and_provenance(self):
        from dataclasses import replace
        objects,p=self.fixture(facts=(('A','a'),('B','b'),('C','c')),
            rules=((('A','B'),'AB','ab'),(('AB','C'),'ABC','c'),(('A','B','C'),'J','abc')))
        out=run_multiobject(objects,p)
        for route in (out.state.joint_route,*out.state.pair_routes,out.state.pair_synthesis):
            for f in route.findings:
                self.assertTrue(p.verify_finding(f))
        f=next(f for f in out.state.joint_route.findings if f.grounds[0]=='ABC')
        self.assertFalse(p.verify_finding(replace(f,grounds=('unsupported','POSITIVE'))))
        self.assertFalse(p.verify_finding(replace(f,evidence=f.evidence[:-1])))
        self.assertFalse(p.verify_finding(replace(f,support=('a','b'))))


class MalformedRouteAdmissionTests(unittest.TestCase):
    def test_invalid_provider_route_returns_typed_open(self):
        from dataclasses import replace
        from Tools.multiobject import FrozenObject, DeclaredReferenceProvider, RelationFinding
        objects=tuple(FrozenObject(n,"node","graph","relations") for n in "abc")
        class Provider(DeclaredReferenceProvider):
            changes={}
            def joint(self, objects, *, route_id):
                return replace(super().joint(objects,route_id=route_id),**self.changes)
        p=Provider(objects,{n.object_id:"fixture" for n in objects})
        cases=[
            ({"support":None},"ROUTE_SUPPORT_MISMATCH"),
            ({"support":"abc"},"ROUTE_SUPPORT_MISMATCH"),
            ({"status":[]},"ROUTE_STATUS_INVALID"),
            ({"isolation_receipt":"  "},"ISOLATION_RECEIPT_REQUIRED"),
            ({"isolation_receipt":1},"ISOLATION_RECEIPT_REQUIRED"),
            ({"findings":None},"FINDINGS_INVALID"),
            ({"findings":(RelationFinding("f",(["a"],),"R"),)},"FINDING_SUPPORT_INVALID"),
            ({"findings":(RelationFinding("f","ab","R"),)},"FINDING_SUPPORT_INVALID"),
            ({"findings":(RelationFinding("f",("a",),"  "),)},"RELATION_TYPE_REQUIRED"),
        ]
        for changes,reason in cases:
            with self.subTest(changes=changes):
                p.changes=changes
                result=run_multiobject(objects,p)
                self.assertEqual(result.status,"OPEN")
                self.assertIn(reason,result.blocker)
        p.changes={}
        self.assertEqual(run_multiobject(objects,p).status,"CLOSED_RELATIVE")

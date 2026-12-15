import unittest
from Tools.knowledge_web_explorer import audit, closure, propose_repairs

class TestKnowledgeWebExplorer(unittest.TestCase):
    def setUp(self):
        self.src={'README.md':'# Home\n[child](sub/a.md)', 'sub/README.md':'[home](../README.md)', 'sub/a.md':'[home](../README.md#home)'}
    def scan(self, src=None, complete=True):
        return audit('frozen',self.src,self.src if src is None else src,['README.md'],complete=complete)
    def test_all_entries(self):
        r=self.scan(); self.assertEqual(r['status'],'PASS_RELATIVE'); self.assertEqual(set(r['entries']),set(self.src)|{'.','sub'}); self.assertEqual(r['unreachable'],{})
    def test_reverse_is_not_forward(self):
        src=dict(self.src); src['sub/a.md']='nothing'; r=self.scan(src)
        self.assertIn('sub/a.md',r['unreachable']); self.assertIn('README.md',closure(r,['sub/a.md'])['distances']); self.assertNotIn('README.md',closure(r,['sub/a.md'],direction='forward')['distances'])
    def test_missing_body_and_incomplete(self):
        self.assertEqual(self.scan(complete=False)['status'],'OPEN'); self.assertEqual(self.scan({'README.md':'# Home'})['missing_bodies'],['sub/README.md','sub/a.md'])
    def test_broken_and_anchor(self):
        src=dict(self.src); src['sub/a.md']='[bad](../lost.md) [anchor](../README.md#gone)'; r=self.scan(src); self.assertEqual({x['reason'] for x in r['defects']},{'MISSING_TARGET','MISSING_OR_UNSUPPORTED_ANCHOR'})
    def test_folder_not_dependency(self):
        r=self.scan(); self.assertEqual(closure(r,['sub'])['distances'],{'sub':0})
    def test_repair(self):
        src=dict(self.src); src['sub/a.md']='[home](../old.md#old)'; r=propose_repairs('b',src,src,['README.md'],{'old.md#old':'README.md#home'},complete=True); self.assertEqual(r['status'],'CANDIDATE_PASS_RELATIVE'); self.assertEqual(r['edits']['sub/a.md'],'[home](../README.md#home)'); self.assertEqual(src['sub/a.md'],'[home](../old.md#old)')
    def test_no_guess(self):
        src=dict(self.src); src['sub/a.md']='[home](../old.md#old)'; self.assertEqual(propose_repairs('b',src,src,['README.md'],{},complete=True)['edits'],{}); self.assertRaises(ValueError,propose_repairs,'b',src,src,['README.md'],{'old.md#old':'README.md'},complete=True)
    def test_code_not_links(self):
        src=dict(self.src); src['sub/a.md']+='\n```md\n[x](bad)\n```\n`[x](bad)`\n<!-- [x](bad) -->'; self.assertEqual(self.scan(src)['defects'],[])
    def test_unsupported_open(self):
        src=dict(self.src); src['sub/a.md']+='\n[x](a(b).md)'; self.assertEqual(self.scan(src)['status'],'OPEN')
    def test_external_explicit(self):
        src=dict(self.src); src['sub/a.md']+='\n[web](https://example.org)'; self.assertEqual(self.scan(src)['unchecked'][0]['reason'],'EXTERNAL_NOT_CHECKED')
    def test_invalid_entry(self):
        self.assertRaises(ValueError,audit,'b',self.src,self.src,['README.md'],folder_entries={'sub':'README.md'})
    def test_image_not_clickable_route(self):
        src=dict(self.src); src['sub/a.md']='![home](../README.md)'; r=self.scan(src); self.assertIn('sub/a.md',r['unreachable']); self.assertIn('README.md',closure(r,['sub/a.md'])['distances'])
    def test_partial_inventory_no_rewrite(self):
        src=dict(self.src); src['sub/a.md']='[home](../old.md)'; r=propose_repairs('b',src,src,['README.md'],{'old.md':'README.md'},complete=False); self.assertFalse(r['edits'])

    def test_authority_columns_match_directed_shortest_path_oracle(self):
        from itertools import product
        ids=('a.md','b.md','c.md')
        for bits in product((False,True),repeat=9):
            src={a:'\n'.join('[link]('+b+')' for j,b in enumerate(ids)
                            if bits[3*i+j]) for i,a in enumerate(ids)}
            for targets in (('a.md',),('c.md','a.md'),ids):
                r=audit('frozen',ids,src,targets,complete=True)
                # Independent Floyd-Warshall oracle; no reverse traversal.
                d={(a,b):0 if a==b else 1 if bits[3*i+j] else 99
                   for i,a in enumerate(ids) for j,b in enumerate(ids)}
                for k in ids:
                    for a in ids:
                        for b in ids:
                            d[a,b]=min(d[a,b],d[a,k]+d[k,b])
                expected={a:{b:d[a,b] for b in targets if d[a,b]<99} for a in ids}
                expected['.']={}
                self.assertEqual(r['distances'],expected)
                self.assertEqual(r['unreachable'],{a:sorted(set(targets)-ds.keys())
                    for a,ds in expected.items() if set(targets)-ds.keys()})
    def test_only_one_traversal_per_declared_authority(self):
        from unittest.mock import patch
        from Tools import knowledge_web_explorer as kwe
        with patch.object(kwe,'_reachable',wraps=kwe._reachable) as traverse:
            self.scan()
            self.assertEqual(traverse.call_count,1)


class TestDiscovery(unittest.TestCase):
    def fixture(self, clear=False):
        return {'README.md': '[archive](old.md) [journal articles](paper.md)' if clear else
                '[journal articles](old.md) [miscellaneous](paper.md)',
                'old.md': '[home](README.md)', 'paper.md': '[home](README.md)'}

    def trial(self, src, **kwargs):
        from Tools.knowledge_web_explorer import audit_discovery
        return audit_discovery('fixture', src, src, {'journal articles': ['paper.md']},
                               complete=True, entries=['README.md'], **kwargs)

    def test_reachability_is_not_discoverability(self):
        before, after = (self.trial(self.fixture(clear))['trials'][0] for clear in (False, True))
        self.assertEqual(before['shortest_hops'], after['shortest_hops'])
        self.assertEqual(before['visits'], ['README.md', 'old.md', 'paper.md'])
        self.assertEqual(after['visits'], ['README.md', 'paper.md'])
        self.assertEqual((before['extra_file_reads'], after['extra_file_reads']), (1, 0))

    def test_budget_and_no_hidden_target_hint(self):
        before = self.trial(self.fixture(), max_visits=2)
        after = self.trial(self.fixture(True), max_visits=2)
        self.assertEqual((before['found'], after['found']), (0, 1))
        self.assertEqual(before['trials'][0]['outcome'], 'BUDGET')
        self.assertEqual(before['status'], 'OPEN')

    def test_alternative_targets_and_default_all_entries(self):
        from Tools.knowledge_web_explorer import audit_discovery
        src = self.fixture()
        result = audit_discovery('b', src, src, {'journal': ['old.md','paper.md']}, complete=True)
        self.assertEqual(result['total'], 4)
        self.assertEqual(result['found'], 4)
        self.assertEqual(result['status'], 'PASS_RELATIVE')
        self.assertEqual(next(r for r in result['trials'] if r['entry']=='.')['file_reads'], 2)

    def test_partial_and_non_navigation(self):
        from Tools.knowledge_web_explorer import audit_discovery
        src = {'README.md': '![journal](paper.md)', 'paper.md': ''}
        r = audit_discovery('b', src, src, {'journal':['paper.md']}, entries=['README.md'])
        self.assertTrue(r['scope_open'])
        self.assertEqual(r['trials'][0]['outcome'], 'EXHAUSTED_RELATIVE')
        self.assertEqual(r['found'], 0)

    def test_cycles_and_duplicate_frontier_do_not_consume_visits(self):
        src = {'README.md': '[journal](old.md) [journal](old.md) [other](paper.md)',
               'old.md': '[journal](README.md)', 'paper.md': ''}
        result = self.trial(src, max_visits=3)
        self.assertEqual(result['found'], 1)
        self.assertEqual(result['trials'][0]['file_reads'], 3)

    def test_invalid_inputs(self):
        from Tools.knowledge_web_explorer import audit_discovery
        src = self.fixture()
        for tasks in ({}, {'':['paper.md']}, {'journal':'paper.md'}, {'journal':['unknown.md']}):
            with self.assertRaises(ValueError):
                audit_discovery('b', src, src, tasks)
        with self.assertRaises(ValueError):
            self.trial(src, max_visits=0)

    def test_experiment_identity_includes_query_budget_and_entry(self):
        from Tools.knowledge_web_explorer import audit_discovery
        src = self.fixture()
        a = self.trial(src)
        b = self.trial(src, max_visits=2)
        c = audit_discovery('fixture', src, src, {'different query':['paper.md']},
                            complete=True, entries=['README.md'])
        self.assertEqual(a['snapshot_sha256'], b['snapshot_sha256'])
        self.assertEqual(a['snapshot_sha256'], c['snapshot_sha256'])
        self.assertEqual(len({r['experiment_sha256'] for r in (a,b,c)}), 3)

    def test_scoped_icc_discoverability_comparison(self):
        from ICC.icc import Action, Capability, Delta, run
        from Tools.knowledge_web_explorer import audit_discovery
        from Tools.architect import audit_route_complexity, RouteReview
        from Tools.raise_the_ceiling import strict_dominates
        from Tools.verify import verify, Witness
        basis = 'discovery-comparison-fixture'
        required = ['before', 'after', 'economy', 'gain', 'closure']
        caps = (Capability('discovery','1','visible-cue trials',audit_discovery,tool_id='Knowledge Web Explorer'),
                Capability('architecture','1','route economy',lambda basis,required,chosen,routes:
                    audit_route_complexity(basis=basis,required=tuple(required),chosen=chosen,
                        routes=tuple(RouteReview(r['id'],basis,tuple(required),True,True,tuple(r['costs']),r['evidence']) for r in routes)),tool_id='Architect'),
                Capability('gain','1','strict Pareto gain',strict_dominates,tool_id='Raise the Ceiling'),
                Capability('verify','1','witness closure',lambda basis,required,witnesses:
                    verify(basis,required,[Witness(**w) for w in witnesses]),tool_id='Verify'))
        def propose(state, caps, receipts):
            job = state.remaining[0]
            if job in ('before','after'):
                src = self.fixture(job=='after')
                return [Action('discovery',dict(basis=basis+':'+job, files=list(src), sources=src,
                    tasks={'journal articles':['paper.md']},complete=True,entries=['README.md']))]
            a,b = (r.outcome['trials'][0] for r in receipts[:2])
            if job=='economy':
                routes = [dict(id=key,costs=[0,row['file_reads'],0],evidence=key+' observed simulation file reads')
                          for key,row in [('before',a),('after',b)]]
                return [Action('architecture',dict(basis=basis,required=['find paper'],chosen='before',routes=routes))]
            if job=='gain':
                return [Action('gain',dict(left=[-b['file_reads'],-b['shortest_hops']],
                                           right=[-a['file_reads'],-a['shortest_hops']]))]
            return [Action('verify',dict(basis=basis,required=required[:-1],witnesses=[
                dict(obligation=k,basis=basis,source=v,status='PASS') for k,v in state.discharged]))]
        def consume(state, receipt):
            job=state.remaining[0]; result=receipt.outcome
            if job in ('before','after'):
                ok=result['found']==1 and result['trials'][0]['file_reads']==(3 if job=='before' else 2)
            elif job=='economy': ok=result['status']=='DOMINATED' and 'after' in result['simpler_routes']
            elif job=='gain': ok=result is True
            else: ok=result['status']=='PASS_RELATIVE'
            return Delta(proved=((job, 'native '+receipt.name+' returned expected evidence'),)) if ok else Delta()
        result=run('test meaningful discovery improvement',required,discover=lambda _:caps,
                   propose=propose,consume=consume,min_distinct_tools=4,max_calls=5,
                   scope_reason='Bounded discovery comparison with four relevant families',
                   verify=lambda s,r:len(r)==5 and r[0].outcome['trials'][0]['shortest_hops']==r[1].outcome['trials'][0]['shortest_hops']==1)
        self.assertEqual(result.status,'COMPLETE_RELATIVE')
        self.assertEqual([r.tool_id for r in result.receipts],['Knowledge Web Explorer','Knowledge Web Explorer','Architect','Raise the Ceiling','Verify'])

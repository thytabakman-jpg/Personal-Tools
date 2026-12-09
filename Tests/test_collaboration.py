import unittest
from Core.collaboration import Application, CollaborationSession, PROFILES
from Tools import architect, show_me_the_math as math, plan

class CollaborationTests(unittest.TestCase):
    def test_nested_native_tools_and_budget(self):
        def architecture(session):
            receipt = session.invoke('math.polynomial', basis='source', purpose='evaluate candidate cost', arguments={'x': 3})
            return {'cost': receipt.result, 'cycles': architect.cyclic_components({'a':['a']})}
        apps = (Application('architecture.cycles','Architect','1','cycle review',architecture),
                Application('math.polynomial','Show Me the Math','1','exact cost',lambda s,x:math.evaluate_polynomial((1,2),x)))
        s=CollaborationSession(apps,max_calls=2)
        r=s.invoke('architecture.cycles',basis='source',purpose='architecture cost')
        self.assertEqual(r.result,{'cost':7,'cycles':[['a']]})
        self.assertEqual([(x.call_id,x.parent_id) for x in s.receipts()],[(1,None),(2,1)])
        self.assertEqual(s.remaining,0)
        self.assertEqual(s.coverage(1)['shortfall'],3)
        with self.assertRaisesRegex(RuntimeError,'BUDGET'):
            s.invoke('math.polynomial',basis='source',purpose='other',arguments={'x':4})

    def test_recursion_and_readonly(self):
        def recurse(s):
            return s.invoke('a',basis='b',purpose='changed phrasing')
        s=CollaborationSession((Application('a','A','1','recurse',recurse),Application('write','B','1','write',lambda s:None,False)))
        r=s.invoke('a',basis='b',purpose='first')
        self.assertEqual(r.status,'ERROR');self.assertIn('ACTIVE_RECURSION',r.error)
        self.assertEqual(len(s.receipts()),1)
        with self.assertRaisesRegex(ValueError,'NOT_ADMITTED'):
            s.invoke('write',basis='b',purpose='write')

    def test_distinct_applications_and_result_isolation(self):
        shared=[]
        s=CollaborationSession((Application('a','A','1','first',lambda s:shared),Application('b','A','1','second',lambda s:shared)))
        for name in ('a','b','a'):
            r=s.invoke(name,basis='b',purpose=name);r.result.append('mutated')
        self.assertTrue(all(r.result==[] for r in s.receipts()))
        self.assertEqual(s.coverage(None)['returned_families'],('a',))
        self.assertEqual(PROFILES['ICC'],(4,10))

    def test_predecessor_equivalence(self):
        from itertools import product
        nodes=('a','b','c')
        for bits in product((False,True),repeat=9):
            graph={n:tuple(m for j,m in enumerate(nodes) if bits[3*i+j]) for i,n in enumerate(nodes)}
            full=architect.declared_dependency_paths(graph)
            pred=architect.declared_dependency_predecessors(graph)
            self.assertEqual(full,{root:{t:architect.dependency_path(pred,root,t) for t in targets} for root,targets in pred.items()})

    def test_predecessor_large_chain_and_single_use_edges(self):
        graph={str(i):(str(i+1),) if i<2499 else () for i in range(2500)}
        pred=architect.declared_dependency_predecessors(graph,roots=['0'])
        self.assertEqual(len(pred['0']),2499)
        self.assertEqual(len(architect.dependency_path(pred,'0','2499')),2500)
        one={'a':iter(('b','c')),'b':iter(('c',)),'c':iter(())}
        self.assertEqual(architect.declared_dependency_predecessors(one),{'a':{'b':'a','c':'a'},'b':{'c':'b'},'c':{}})

    def test_full_profiles_and_icc_session_binding(self):
        from ICC.icc import session_capabilities, run, Action, Delta
        def owner(session):
            for i in range(4):
                session.invoke('helper',basis='b',purpose='check',arguments={'i':i})
            with self.assertRaisesRegex(RuntimeError,'DIRECT_COLLABORATION_BUDGET'):
                session.invoke('helper',basis='b',purpose='extra',arguments={'i':4})
            return 'verified by caller'
        s=CollaborationSession((Application('owner','Architect','1','full',owner,profile='Architect'),Application('helper','Math','1','math',lambda s,i:i)),max_calls=100)
        capabilities=session_capabilities(s,basis='b')
        r=run('owner analysis',('check',),discover=lambda st:capabilities,propose=lambda st,c,rr:[Action('owner',{})],consume=lambda st,receipt:Delta(proved=(('check','test witness'),)),verify=lambda st,rr:True,min_distinct_tools=1,max_calls=2)
        self.assertEqual(r.status,'COMPLETE_RELATIVE')
        self.assertEqual(s.remaining,95)
        self.assertEqual(s.coverage(1)['shortfall'],3)
        self.assertEqual(len(s.receipts()),5)

    def test_evidence_index_exact_round_trip(self):
        from Core.evidence import EvidenceStore
        import json
        store=EvidenceStore(); payload={'status':'OPEN','full':[{'evidence':str(i)} for i in range(1000)]}
        idx=store.put(payload)
        self.assertEqual(store.get(idx['sha256']),payload)
        self.assertEqual(store.get(idx['sha256'],key='status'),'OPEN')
        self.assertLess(len(json.dumps(idx)),idx['bytes'])
        with self.assertRaises(ValueError): store.put({'x':(1,2)})

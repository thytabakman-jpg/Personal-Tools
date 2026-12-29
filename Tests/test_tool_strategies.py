"""Finite strategy coverage and native composition, not semantic certification."""
import unittest
from importlib import import_module
from pathlib import Path
from unittest.mock import patch
from Core.collaboration import Application, CollaborationSession, SupportRequest
from Core.strategies import STRATEGIES, Opportunity, opportunities, strategy_application, opportunity_census, SupportChoice
from ICC.icc import run_full, Action, Delta
from Tests.test_full_collaboration import native_operations, BASIS
from Tools import (consolidate, integrity, knowledge_web_explorer as web, local_ai,
                   name, pedagogy, project_manager, prose, question, reconcile,
                   repair, root_cause, search, solve, transfer)


def operations():
    ops=native_operations()
    ops.update({
        'Consolidate':lambda:consolidate.run_consolidate([consolidate.Unit('a','x','scope',('s',))]),
        'Integrity':lambda:integrity.run_integrity(object_id='a',direction=integrity.FORWARD_REALIZATION,job='j',basis=BASIS,obligations=['a'],routes=[{'id':'r','covers':['a'],'terminal_valid':True}],completeness=True),
        'Knowledge Web Explorer':lambda:web.audit(BASIS,['README.md'],{'README.md':'# Home'},['README.md'],complete=True),
        # Explicit transport-failure fixture: native consult runs, no model inference.
        'Local AI':lambda:local_ai.consult(local_ai.LocalModel(1,'fixture'),'check',{'a':'e'},['MATCH'],timeout=1),
        'Name':lambda:name.select_name([name.NameCandidate('Tool','v1','fixture',3,2)]),
        'Pedagogy':lambda:pedagogy.review_dimensions({}),
        'Project Manager':lambda:project_manager.frontier([project_manager.Work('a')]),
        'Prose':lambda:prose.assess('A clear statement.'),
        'Question':lambda:question.select([question.Candidate('a','A?',(1,1,1,1),(0,0),('e',))]),
        'Reconcile':lambda:reconcile.reconcile(['a'],[reconcile.Assertion('a','v','s')],[reconcile.Assertion('a','v','t')]),
        'Repair':lambda:repair.run_repair('bad',{'good':'good'},{'correct':lambda x:x=='good'}),
        'Root Cause':lambda:root_cause.run_root_cause(failure='fault',contrast='normal',recurrence='fixture',root_criterion='intervention',observations={'a':1},hypotheses=[{'id':'h','predictions':{'a':1},'causal':True,'root':True}],coverage=True),
        'Search':lambda:search.search('evidence',['a'],[search.Document('a','evidence','fixture')]),
        'Solve':lambda:solve.solve({'a'},set(),[solve.Candidate('x',frozenset({'a'}),frozenset(),1)]),
        'Transfer':lambda:transfer.assess(transfer.Proposal('a','b','x','job','fixture')),
    })
    return ops


def apps():
    ops=operations(); rows=[]
    for family,op in ops.items():
        rows.append(Application('scoped:'+family,family,'1','Native family fixture',lambda s,op=op:op()))
        primary=Application('full:'+family,family,'1','Full family strategy fixture',lambda s,op=op:op())
        def identify(result,receipts,family=family):
            # Test an admitted finite need inventory; no claim of semantic inference.
            if len(receipts)>=4: return ()
            return tuple(h.need for h in STRATEGIES[family])
        def bind(hint,result,receipts,available):
            return SupportRequest('scoped:'+hint.family,BASIS,hint.contribution,{})
        rows.append(strategy_application(primary,identify_needs=identify,bind=bind,
            integrate=lambda result,rs:{'primary':result,'assistance':tuple(r.result for r in rs)},
            review_support=review))
    return rows


def review(owner,receipt):
    # Fixture admission establishes returned transport only, not task relevance.
    return receipt.status=='RETURNED' and receipt.result is not None and any(h.family==receipt.tool_id for h in STRATEGIES[owner])


class StrategyTests(unittest.TestCase):
    def test_catalogue_matches_portable_families_and_actual_operations(self):
        modules={p.stem for p in Path('Tools').glob('*.py') if p.stem != 'pd' and p.stem.isidentifier()}
        names=lambda f:f.lower().replace(' ','_').replace('-','')
        self.assertEqual(modules,{names(f) for f in STRATEGIES})
        self.assertEqual(set(STRATEGIES),set(operations()))
        for owner,hints in STRATEGIES.items():
            self.assertGreaterEqual(len({h.family for h in hints}),4)
            self.assertEqual(len(hints),len(set(hints)))
            for h in hints:
                self.assertNotEqual(h.family,owner)
                self.assertIn(h.family,STRATEGIES)
                self.assertTrue(callable(getattr(import_module('Tools.'+names(h.family)),h.operation)))

    def test_every_family_native_full_transport_in_two_bounded_sessions(self):
        # 25 full primary fixtures * 5 calls = 125; split 15/10 so each <=100.
        names=tuple(STRATEGIES)
        for group in (names[:15],names[15:]):
            session=CollaborationSession(apps())
            with patch('Tools.local_ai.HTTPConnection') as connection:
                connection.return_value.request.side_effect=OSError('fixture unavailable')
                for family in group:
                    r=session.invoke_full('full:'+family,basis=BASIS,purpose='finite strategy test',review_support=review)
                    self.assertEqual(r.status,'RETURNED',(family,r.error))
                    self.assertEqual(len(r.support_families),4)
                    self.assertEqual(len(r.result['assistance']),4)
            self.assertEqual(len(session.receipts()),len(group)*5)
            self.assertGreaterEqual(session.remaining,0)

    def test_full_icc_with_strategy_adapter(self):
        session=CollaborationSession(apps()); ids=tuple('full:'+f for f in tuple(STRATEGIES)[:10])
        r=run_full('finite strategy transport',ids,session=session,basis=BASIS,review_support=review,
            propose=lambda s,c,r:[Action(n,{}) for n in s.remaining],
            consume=lambda s,r:Delta(proved=((r.name,'fixture returned'),)),
            verify=lambda s,r:all(len(x.outcome['assistance'])==4 for x in r if not x.error))
        self.assertEqual(r.status,'COMPLETE_RELATIVE',r.reason)
        self.assertEqual(len(session.receipts()),50)

    def test_needs_and_availability_filter_and_novel_hint(self):
        a=(('g','Goal','1','g'),('m','Show Me the Math','1','m'))
        self.assertEqual([h.family for h in opportunities('Architect',['complexity','purpose'],a)],['Show Me the Math','Goal'])
        self.assertEqual([h.family for h in opportunities('Architect',['complexity','purpose'],a,used_families=('Show Me the Math',))],['Show Me the Math','Goal'])
        self.assertEqual(opportunities('Architect',['failure'],a),())
        h=Opportunity('novel','Goal','recover_goal_frame','new use')
        self.assertEqual(opportunities('Architect',['novel'],a,additional=(h,)),(h,))

    def test_result_sensitive_and_no_forced_helpers(self):
        p=Application('p','Architect','1','p',lambda s:2)
        def identify(result,rs):
            if not rs:return ('complexity',) if result==2 else ()
            if len(rs)==1 and rs[0].result==3:return ('purpose',)
            return ()
        def bind(h,result,rs,available):
            return SupportRequest('m' if h.family=='Show Me the Math' else 'g',BASIS,h.contribution,{'n':result if not rs else rs[-1].result})
        p=strategy_application(p,identify_needs=identify,bind=bind,integrate=lambda x,rs:(x,tuple(r.result for r in rs)),review_support=lambda o,r:True)
        s=CollaborationSession((p,Application('m','Show Me the Math','1','m',lambda s,n:n+1),Application('g','Goal','1','g',lambda s,n:n*2)))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.result,r.support_families),('OPEN',(2,(3,6)),('goal','show me the math')))
        self.assertEqual(len(s.receipts()),3)

    def test_binding_cannot_substitute_wrong_family(self):
        p=Application('p','Architect','1','p',lambda s:1)
        p=strategy_application(p,identify_needs=lambda x,rs:('purpose',),bind=lambda *a:SupportRequest('m',BASIS,'wrong',{}),integrate=lambda x,rs:x,review_support=lambda o,r:True)
        s=CollaborationSession((p,Application('g','Goal','1','g',lambda s:1),Application('m','Show Me the Math','1','m',lambda s:1)))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual(r.status,'ERROR');self.assertIn('UNADMITTED_STRATEGY_BINDING',r.error)

    def test_catalogue_census_and_need_priority(self):
        a=(('g','Goal','1','g'),('m','Show Me the Math','1','m'),('pd','PD','1','pd'),('pda','pd','1','alias'))
        r=opportunity_census('Architect',['complexity','purpose','new'],a,used_families=('Show Me the Math',))
        self.assertEqual(r['families']['pd']['status'],'OPEN_NO_MATCHING_HINT')
        self.assertEqual(r['families']['pd']['applications'],['pd','pda'])
        self.assertEqual(r['unmatched_needs'],('new',))
        self.assertEqual(opportunities('Architect',['complexity','purpose'],a,used_families=('Show Me the Math',))[0].family,'Show Me the Math')

    def test_dynamic_catalogue_review_can_discover_unlisted_family(self):
        p=Application('p','Architect','1','p',lambda s:1)
        def review_catalogue(census,result,receipts):
            self.assertEqual(census['families']['pd']['status'],'OPEN_NO_MATCHING_HINT')
            return (Opportunity('distinction','PD','run_pd','compare cases'),)
        p=strategy_application(p,identify_needs=lambda x,rs:('distinction',) if not rs else (),
            bind=lambda h,*a:SupportRequest('pd',BASIS,h.contribution,{}),integrate=lambda x,rs:tuple(r.result for r in rs),
            review_support=lambda o,r:True,review_catalogue=review_catalogue)
        s=CollaborationSession((p,Application('pd','PD','1','pd',lambda s:'witness')))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.result),('OPEN',('witness',)))
        self.assertEqual(len(s.receipts()),2)

    def test_comparative_support_reselects_and_does_not_consume_omitted_route(self):
        p=Application('p','Architect','1','p',lambda s:1)
        def compare(primary, receipts, candidates):
            ids=[req.application_id for _,req in candidates]
            if not receipts:
                self.assertEqual(ids,['m','g'])
                return SupportChoice(1,'Goal evidence is missing')
            self.assertEqual(ids,['m'])
            return SupportChoice(0,'Goal result exposes mathematical job')
        p=strategy_application(p,identify_needs=lambda x,rs:('complexity','purpose') if len(rs)<2 else (),
            bind=lambda h,*a:SupportRequest('m' if h.family=='Show Me the Math' else 'g',BASIS,h.contribution,{}),
            integrate=lambda x,rs:tuple(r.tool_id for r in rs),review_support=lambda o,r:True,compare_support=compare)
        s=CollaborationSession((p,Application('g','Goal','1','g',lambda s:1),Application('m','Show Me the Math','1','m',lambda s:1)))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.result),('OPEN',('Goal','Show Me the Math')))
        self.assertEqual(len(s.receipts()),3)
        self.assertIn('Selection: Goal evidence is missing',s.receipt(2).purpose)

    def test_comparative_support_can_defer_without_dispatch(self):
        p=Application('p','Architect','1','p',lambda s:1)
        p=strategy_application(p,identify_needs=lambda x,rs:('purpose',),
            bind=lambda h,*a:SupportRequest('g',BASIS,h.contribution,{}),
            integrate=lambda x,rs:len(rs),review_support=lambda o,r:True,compare_support=lambda *a:None)
        s=CollaborationSession((p,Application('g','Goal','1','g',lambda s:1)))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.result,len(s.receipts())),('OPEN',0,1))

    def test_comparative_support_rejects_invalid_selection(self):
        p=Application('p','Architect','1','p',lambda s:1)
        p=strategy_application(p,identify_needs=lambda x,rs:('purpose',),
            bind=lambda h,*a:SupportRequest('g',BASIS,h.contribution,{}),
            integrate=lambda x,rs:x,review_support=lambda o,r:True,compare_support=lambda *a:SupportChoice(4,'bad index'))
        s=CollaborationSession((p,Application('g','Goal','1','g',lambda s:1)))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,len(s.receipts())),('ERROR',1))
        self.assertIn('INVALID_SUPPORT_COMPARISON_CHOICE',r.error)

    def test_scoped_and_full_support_are_distinct_routes(self):
        p=Application('p','Architect','1','p',lambda s:1)
        extra=Opportunity('purpose','Goal','recover_goal_frame','Full route')
        def compare(primary, receipts, candidates):
            modes=[req.full for _,req in candidates]
            self.assertEqual(modes,[False,True] if not receipts else [True])
            return SupportChoice(0,'Current route review')
        p=strategy_application(p,identify_needs=lambda x,rs:('purpose',),
            bind=lambda h,*a:SupportRequest('g',BASIS,h.contribution,{},h==extra),
            integrate=lambda x,rs:len(rs),review_support=lambda o,r:True,
            additional=(extra,),compare_support=compare)
        s=CollaborationSession((p,Application('g','Goal','1','g',lambda s:1,full_analysis=True)))
        r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.result,len(s.receipts())),('OPEN',2,3))

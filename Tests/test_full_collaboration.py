"""Full-analysis coverage tests and actual specialist-composition fixture."""
import unittest
from Core.collaboration import Application, CollaborationSession, SupportRequest, collaborative_application
from ICC.icc import run, run_full, Action, Delta, Capability
from Tools import architect, goal, plan, show_me_the_math as math, multiobject, verify, raise_the_ceiling as ceiling, currentness, requirements, observe

BASIS='collaboration-policy-fixture'

# Ten actual native, task-relative operations. Each assesses a different property
# of the same declared collaboration model. Semantic bindings are explicit.
def native_operations():
    g=goal.GoalObject('ICC','coverage','declared scope','ten with four')
    graph={'ICC':('A','B'),'A':('C',),'B':('C',),'C':()}
    basis=currentness.Basis('policy','v2','source','fixture')
    return {
        'Architect':lambda:architect.cyclic_components(graph),
        'Goal':lambda:goal.audit_goal_progress(governing=g,current=g,outcomes=('coverage',),constraints=('finite',),intermediates=(),witnessed=('coverage','finite')),
        'Plan':lambda:plan.assess_candidate(plan.PlanCandidate('bounded',BASIS,(plan.Gate('finite','PASS',('finite witness',)),),(),('candidate',))),
        'Show Me the Math':lambda:math.evaluate_polynomial((0,5),10),
        'Multi-Object':lambda:multiobject.analyze_projection_hierarchy((('a','b'),('c','d'),('e','f')),(('a','c','e'),('b','d','f'))),
        'Verify':lambda:verify.verify(BASIS,('finite',),(verify.Witness('finite',BASIS,'50-call count','PASS'),)),
        'Raise the Ceiling':lambda:ceiling.run_raise_the_ceiling(frame=BASIS,baseline=(4,),protections=('finite',),candidates=({'id':'ten','frame':BASIS,'objectives':(10,), 'protection':{'finite':True}},)),
        'Currentness':lambda:currentness.assess(basis,basis),
        'Requirements':lambda:requirements.recover(('coverage',),(requirements.Evidence('coverage','REQUIRE','user','ten primary, four assistance'),)),
        'Observe':lambda:observe.observe(graph,(('node count',lambda g:len(g)),('edge count',lambda g:sum(map(len,g.values()))))),
    }

# Use genuinely different native checks across all ten primary families. Each
# primary is wrapped by the generic result-aware adapter, not a fake callback.
def fixture_apps():
    ops=native_operations(); families=tuple(ops)
    supports={
        'Architect':('Goal','Requirements','Show Me the Math','Verify'),
        'Goal':('Requirements','Architect','Observe','Verify'),
        'Plan':('Goal','Architect','Show Me the Math','Requirements'),
        'Show Me the Math':('Architect','Observe','Plan','Verify'),
        'Multi-Object':('Architect','Goal','Show Me the Math','Observe'),
        'Verify':('Goal','Requirements','Currentness','Observe'),
        'Raise the Ceiling':('Goal','Plan','Show Me the Math','Verify'),
        'Currentness':('Observe','Architect','Verify','Requirements'),
        'Requirements':('Goal','Plan','Observe','Verify'),
        'Observe':('Architect','Multi-Object','Currentness','Verify'),
    }
    apps=[]
    for family,op in ops.items():
        apps.append(Application('support:'+family,family,'1','Scoped '+family,lambda session,op=op:op()))
        primary=Application('full:'+family,family,'1','Full '+family,lambda session,op=op:op())
        def choose(result, receipts, family=family):
            i=len(receipts)
            return SupportRequest('support:'+supports[family][i],BASIS,'Check '+family+' coverage model',{}) if i<4 else None
        def integrate(primary, receipts):
            return {'primary':primary,'assistance':tuple((r.tool_id,r.status,r.result) for r in receipts)}
        apps.append(collaborative_application(primary,choose_support=choose,integrate=integrate))
    return tuple(apps), supports


def fixture_finding_inventory(packet, artifact_basis):
    from Core.finding_review import FindingInventory, diagnostic_paths
    return tuple(FindingInventory(packet['session_id'], r.call_id, r.basis, artifact_basis,
        'inventory-reviewer', 'Independent fixture inventory',
        tuple(dict.fromkeys((('result',),) + diagnostic_paths(r)))) for r in packet['receipts'])


def fixture_finding_review(packet, artifact_basis):
    """Synthetic test-only dispositions for the bounded native fixture."""
    from Core.finding_review import ReceiptReview, Finding, diagnostic_paths
    from Core.semantic import Span
    text = 'Observed productive conversation on one page'
    span = Span('artifact', 0, len(text), text)
    return tuple(ReceiptReview(packet['session_id'], r.call_id, r.basis, artifact_basis,
        'challenger', 'Synthetic fixture review of returned native result',
        tuple(Finding(str(i), path, 'Native fixture result', 'APPLIED',
                 'Fixture result used in declared coverage check', 'fixture artifact witness', (span,))
              for i, path in enumerate(dict.fromkeys((('result',),) + diagnostic_paths(r)))))
        for r in packet['receipts'])


def execute_fixture(max_calls=100, reject=None):
    apps,supports=fixture_apps()
    session=CollaborationSession(apps,max_calls=max_calls)
    ids=tuple(a.application_id for a in apps if a.application_id.startswith('full:'))
    def review(owner,receipt):
        return receipt.tool_id in supports[owner] and receipt.status=='RETURNED' and receipt.result is not None and (owner,receipt.tool_id)!=reject
    def consume(s,r):
        return Delta(proved=((r.name,'actual native composition receipt'),))
    result=run_full('Check finite collaboration model',ids,session=session,basis=BASIS,review_support=review,
                    propose=lambda s,c,r:[Action(n,{}) for n in s.remaining],consume=consume,
                    verify=lambda s,r:all(len(x.outcome['assistance'])==4 for x in r if not x.error))
    return session,result

class FullCollaborationTests(unittest.TestCase):
    def test_ten_primary_four_each_actual_native_calls(self):
        session,result=execute_fixture()
        self.assertEqual(result.status,'COMPLETE_RELATIVE',result.reason)
        self.assertEqual(len(result.successful_tools),10)
        receipts=session.receipts(); roots=[r for r in receipts if r.parent_id is None]
        self.assertEqual((len(receipts),len(roots),session.remaining),(50,10,50))
        self.assertTrue(all(r.required_support==4 and len(r.support_families)==4 and len(r.admitted_support_ids)==4 for r in roots))
        self.assertTrue(all(len([c for c in receipts if c.parent_id==r.call_id])==4 for r in roots))

    def test_review_rejected_support_prevents_full_closure(self):
        session,result=execute_fixture(reject=('Architect','Verify'))
        self.assertNotEqual(result.status,'COMPLETE_RELATIVE')
        r=session.receipts()[0]
        self.assertEqual((r.status,len(r.support_families)),('OPEN',3))
        self.assertIsNotNone(r.result)

    def test_budget_exhaustion_never_fakes_coverage(self):
        session,result=execute_fixture(max_calls=49)
        self.assertNotEqual(result.status,'COMPLETE_RELATIVE')
        self.assertEqual(len(session.receipts()),49)
        self.assertEqual(session.remaining,0)

    def test_scoped_and_full_are_different_for_any_family(self):
        app=Application('a','Novel tool','1','test',lambda s:42)
        s=CollaborationSession((app,))
        self.assertEqual(s.invoke('a',basis=BASIS,purpose='calculation').status,'RETURNED')
        r=s.invoke_full('a',basis=BASIS,purpose='full analysis',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.result,r.required_support),('OPEN',42,4))

    def test_same_family_aliases_and_errors_do_not_count(self):
        def fail(s): raise RuntimeError('failure')
        def primary(s):
            for name in ('alias','x','xx','y','bad','z'):
                s.invoke(name,basis=BASIS,purpose=name)
            return 7
        apps=(Application('p','Owner','1','p',primary),Application('alias',' owner ','1','alias',lambda s:1),Application('x','X','1','x',lambda s:1),Application('xx',' x ','1','xx',lambda s:2),Application('y','Y','1','y',lambda s:3),Application('bad','Bad','1','bad',fail),Application('z','Z','1','z',lambda s:4))
        s=CollaborationSession(apps);r=s.invoke_full('p',basis=BASIS,purpose='analysis',review_support=lambda o,r:True)
        self.assertEqual((r.status,r.support_families),('OPEN',('x','y','z')))
        by_id = {receipt.call_id: receipt for receipt in s.receipts()}
        admitted_families = {by_id[i].tool_id.strip().casefold() for i in r.admitted_support_ids}
        self.assertEqual(admitted_families, set(r.support_families))

    def test_four_is_not_a_ceiling(self):
        def primary(s):
            return [s.invoke(str(i),basis=BASIS,purpose='check').result for i in range(5)]
        apps=[Application('p','Architect','1','p',primary,profile='Architect')]+[Application(str(i),str(i),'1','helper',lambda s,i=i:i) for i in range(5)]
        s=CollaborationSession(apps);r=s.invoke_full('p',basis=BASIS,purpose='full',review_support=lambda o,r:True)
        self.assertEqual((r.status,len(r.support_families)),('RETURNED',5))

    def test_default_raw_icc_ten_floor_needs_no_scope_reason(self):
        names=tuple(str(i) for i in range(11)); caps=tuple(Capability(n,'1','fixture',lambda n=n:n) for n in names)
        opts=dict(discover=lambda s:caps,propose=lambda s,c,r:[Action(n,{}) for n in names[len(r):]],consume=lambda s,r:Delta(proved=(('goal','witness'),)) if s.remaining else Delta(),verify=lambda s,r:True)
        r=run('g',('goal',),**opts)
        self.assertEqual(r.scope_reason,'')
        self.assertEqual((r.status,r.min_distinct_tools,len(r.receipts),r.max_calls),('COMPLETE_RELATIVE',10,10,20))

    def test_full_review_is_required(self):
        s=CollaborationSession((Application('a','A','1','a',lambda s:1),))
        with self.assertRaisesRegex(ValueError,'SUPPORT_REVIEW_REQUIRED'):
            s.invoke_full('a',basis=BASIS,purpose='full',review_support=None)

    def test_result_sensitive_selection_and_duplicate_stop(self):
        primary=Application('p','P','1','p',lambda s:2)
        def choose(result,receipts):
            # Second selection is driven by the actual preceding result.
            if not receipts: return SupportRequest('a',BASIS,'math',{'n':result})
            return SupportRequest('b',BASIS,'followup',{'n':receipts[0].result})
        p=collaborative_application(primary,choose_support=choose,integrate=lambda x,rs:(x,tuple(r.result for r in rs)))
        s=CollaborationSession((p,Application('a','A','1','a',lambda s,n:n+1),Application('b','B','1','b',lambda s,n:n*2)))
        r=s.invoke('p',basis=BASIS,purpose='bounded')
        self.assertEqual(r.result,(2,(3,6)));self.assertEqual(len(s.receipts()),3)

    def test_full_child_can_invoke_another_full_child(self):
        def inner(s):
            return tuple(s.invoke(str(i),basis=BASIS,purpose='inner check').result for i in range(4))
        def outer(s):
            child=s.invoke_full('inner',basis=BASIS,purpose='inner analysis',review_support=lambda o,r:True)
            for i in range(4,7):s.invoke(str(i),basis=BASIS,purpose='outer check')
            return child.result
        apps=[Application('outer','Outer','1','outer',outer),Application('inner','Inner','1','inner',inner)]+[Application(str(i),str(i),'1','helper',lambda s,i=i:i) for i in range(7)]
        s=CollaborationSession(apps);r=s.invoke_full('outer',basis=BASIS,purpose='outer analysis',review_support=lambda o,r:True)
        self.assertEqual((r.status,len(s.receipts()),len(r.support_families)),('RETURNED',9,4))

if __name__=='__main__': unittest.main()

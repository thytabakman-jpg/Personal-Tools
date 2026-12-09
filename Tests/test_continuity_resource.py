import unittest
from itertools import product
from Tools.reconcile import Assertion, reconcile_revisions
from Tools.currentness import Basis, assess_manifest
from Tools.observe import observe_execution
from Tools.architect import OwnershipClaim, audit_handoffs
from Tools.plan import audit_route_assignments
import test_plan

class ContinuityTests(unittest.TestCase):
    def test_reconcile_oracle(self):
        a=lambda v,s: Assertion('x',v,s)
        for x,y in product('abc', repeat=2):
            r=reconcile_revisions(['x'],{'x':a('a','base')},{'left':{'x':a(x,'L')},'right':{'x':a(y,'R')}})
            changed=set((x,y))-{'a'}
            self.assertEqual(r['status'],'CONFLICT' if len(changed)>1 else 'RECONCILED_RELATIVE')
            if len(changed)<2:self.assertEqual(r['state']['x'],next(iter(changed),'a'))
    def test_missing_is_not_deletion(self):
        r=reconcile_revisions(['x'],{'x':Assertion('x','a','base')},{'left':{}})
        self.assertEqual((r['status'],r['state']),('OPEN',{}))
    def test_manifest_oracle(self):
        a=Basis('x','1','a','receipt'); b=Basis('x','2','a','receipt'); c=Basis('x','2','b','receipt')
        for complete in (False,True):
            self.assertEqual(assess_manifest({'x':a},{},latest_complete=complete)['paths']['x'],'REMOVED' if complete else 'OPEN')
        self.assertEqual(assess_manifest({'x':a},{'x':b})['paths']['x'],'GENERATION_ONLY')
        self.assertEqual(assess_manifest({'x':a},{'x':c})['paths']['x'],'CHANGED')
        self.assertEqual(assess_manifest({'x':a},{'x':a},built_complete=True,latest_complete=True)['status'],'CURRENT')
    def test_observe_receipt_dedup(self):
        f=lambda x:{'receipt_id':'r','outcome':'PASS'}
        r=observe_execution(1,[('a',f),('b',f)],basis='b',workload='w',environment='e')
        self.assertEqual((r['status'],r['unique_receipt_count'],r['duplicate_receipts']),('OPEN',1,('b',)))
    def test_observe_invalid(self):
        r=observe_execution(1,[('a',lambda x:{'receipt_id':'r','outcome':'invented'})],basis='b',workload='w',environment='e')
        self.assertEqual(r['invalid'],('a',))
    def test_architect_handoffs(self):
        rows=[OwnershipClaim('job','b','owner','OWNER','r1'),OwnershipClaim('job','b','producer','PROVIDER','r2')]
        for receiver in ('wrong','owner'):
            r=audit_handoffs(basis='b',obligations=['job'],claims=rows,handoffs={'job':[('producer',receiver,'r3')]})
            self.assertEqual(r['status'],'OPEN' if receiver=='wrong' else 'RESOLVED_IN_DECLARATIONS')
            self.assertEqual(r['execution_status'],'OPEN')
    def test_plan_stale_and_current(self):
        fixture=test_plan.CapabilityFitTests();fixture.setUp()
        args=(fixture.work,['desktop-python','other'],fixture.knowledge,fixture.availability)
        self.assertEqual(audit_route_assignments(*args,expected_commit='other')['status'],'STALE')
        r=audit_route_assignments(*args,expected_commit=fixture.knowledge.commit)
        self.assertEqual((r['status'],r['eligible'],r['unresolved']),('OPEN',('desktop-python',),('other',)))

    def test_reconcile_invalid_unhashable_key(self):
        with self.assertRaises(ValueError): reconcile_revisions([[]],{}, {'r':{}})
    def test_currentness_reports_unresolved_alongside_stale(self):
        x=Basis('x','1','a','r'); y=Basis('y','1','a','r'); z=Basis('x','2','b','r')
        r=assess_manifest({'x':x,'y':y},{'x':z})
        self.assertEqual((r['status'],r['unresolved']),('STALE',('y',)))
    def test_observe_scope_mismatch(self):
        f=lambda _: {'receipt_id':'r','outcome':'PASS','workload':'wrong'}
        self.assertEqual(observe_execution(0,[('a',f)],basis='b',workload='w',environment='e')['invalid'],('a',))
    def test_architect_scalar_handoff_rejected(self):
        with self.assertRaises(ValueError): audit_handoffs(basis='b',obligations=['j'],claims=[],handoffs={'j':'abc'})
    def test_plan_cross_claim_evidence_rejected(self):
        from dataclasses import replace
        from Tools.plan import validate_capability_snapshot
        f=test_plan.CapabilityFitTests(); f.setUp()
        other=replace(f.claim,claim_id='other',route_id='other')
        with self.assertRaisesRegex(ValueError,'WRONG_OWNER'):
            validate_capability_snapshot(replace(f.knowledge,claims=(f.claim,other)))

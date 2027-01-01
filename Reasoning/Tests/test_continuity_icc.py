import unittest
from dataclasses import replace
from Tools.reconcile import Assertion, Absent, reconcile_revisions
from Tools.currentness import Basis, assess_manifest
from Tools.observe import observe_execution
from Tools.plan import audit_route_assignments
from Tools.architect import OwnershipClaim, audit_handoffs
import test_plan

class ContinuityICCRegression(unittest.TestCase):
    def test_explicit_deletion(self):
        a=Assertion('x','a','base'); d=Absent('x','delete')
        r=reconcile_revisions(['x'],{'x':a},{'left':{'x':d},'right':{'x':a}})
        self.assertEqual((r['status'],r['state']),('RECONCILED_RELATIVE',{'x':None}))
    def test_explicit_addition(self):
        r=reconcile_revisions(['x'],{'x':Absent('x','base')},{'left':{'x':Assertion('x','a','add')}})
        self.assertEqual(r['state'],{'x':'a'})
    def test_delete_edit_conflict(self):
        r=reconcile_revisions(['x'],{'x':Assertion('x','a','base')},{'left':{'x':Absent('x','delete')},'right':{'x':Assertion('x','b','edit')}})
        self.assertEqual((r['status'],r['conflicts']),('CONFLICT',{'x':(None,'b')}))
    def test_omission_still_unknown(self):
        r=reconcile_revisions(['x'],{'x':Absent('x','base')},{'left':{}})
        self.assertEqual((r['status'],r['state']),('OPEN',{}))
    def test_required_missing_in_both(self):
        r=assess_manifest({}, {},built_complete=True,latest_complete=True,required_latest=['x'])
        self.assertEqual((r['status'],r['missing_required']),('OPEN',('x',)))
    def test_required_removal(self):
        r=assess_manifest({'x':Basis('x','1','h','e')},{},built_complete=True,latest_complete=True,required_latest=['x'])
        self.assertEqual((r['status'],r['missing_required']),('STALE',('x',)))
    def test_strict_scope(self):
        r=observe_execution(0,[('a',lambda _:{'receipt_id':'1','outcome':'PASS'})],basis='b',workload='w',environment='e',require_scope=True)
        self.assertEqual((r['status'],r['unique_receipt_count']),('OPEN',0))
    def test_conflicting_duplicate(self):
        row=dict(receipt_id='1',outcome='PASS',basis='b',workload='w',environment='e')
        r=observe_execution(0,[('a',lambda _:row),('b',lambda _:{**row,'outcome':'FAIL'})],basis='b',workload='w',environment='e',require_scope=True)
        self.assertEqual((r['status'],r['conflicting_receipts']),('OPEN',('1',)))
    def test_plan_availability_pin(self):
        f=test_plan.CapabilityFitTests();f.setUp()
        r=audit_route_assignments(f.work,['desktop-python'],f.knowledge,f.availability,expected_commit=f.knowledge.commit,expected_availability_basis='wrong')
        self.assertEqual((r['status'],r['eligible']),('STALE',()))
    def test_plan_no_eligible(self):
        f=test_plan.CapabilityFitTests();f.setUp()
        av=replace(f.availability,routes=(replace(f.availability.routes[0],permission=False),))
        r=audit_route_assignments(f.work,['desktop-python'],f.knowledge,av,expected_commit=f.knowledge.commit,expected_availability_basis=av.basis)
        self.assertEqual(r['selection_status'],'NO_ELIGIBLE_ROUTE')
    def test_missing_expected_provider(self):
        r=audit_handoffs(basis='b',obligations=['j'],claims=[OwnershipClaim('j','b','o','OWNER','e')],handoffs={},required_providers={'j':['p']})
        self.assertEqual((r['status'],r['handoffs']['j']['undeclared_providers']),('OPEN',('p',)))
    def test_expected_provider_handoff(self):
        r=audit_handoffs(basis='b',obligations=['j'],claims=[OwnershipClaim('j','b','o','OWNER','e'),OwnershipClaim('j','b','p','PROVIDER','e')],handoffs={'j':[('p','o','e')]},required_providers={'j':['p']})
        self.assertEqual((r['status'],r['execution_status']),('RESOLVED_IN_DECLARATIONS','OPEN'))

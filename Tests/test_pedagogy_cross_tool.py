"""Executable teaching example: separate currentness, plans, evidence and completion."""
import unittest
from Tools.currentness import Basis, assess
from Tools.verify import Witness, verify
from Tools.plan import WorkPackage, validate_work_graph
from Tools.pedagogy import affected_learning_objects
from ICC.icc import Capability, Action, Delta, run


class CrossToolTeachingTests(unittest.TestCase):
    def test_current_and_valid_plan_do_not_imply_verified(self):
        current=Basis('diagram','r2','digest-r2','readback')
        self.assertEqual(assess(current,current)['status'],'CURRENT')
        self.assertEqual(validate_work_graph((WorkPackage('review'),
            WorkPackage('publish',('review',)))).status,'VALID_RELATIVE')
        self.assertEqual(verify('r2',('legibility',),
            (Witness('legibility','r1','old review','PASS'),))['status'],'OPEN')
        self.assertEqual(affected_learning_objects(
            dependencies={'diagram':(),'lesson':('diagram',),'unrelated':()},
            changed=('diagram',))['affected'],('diagram','lesson'))

    def test_icc_distinguishes_return_from_discharge(self):
        def execute(witness_basis):
            cap=Capability('verify','native','test evidence aggregation',
                lambda:verify('r2',('legibility',),
                (Witness('legibility',witness_basis,'synthetic fixture','PASS'),)),
                tool_id='Verify')
            return run('legibility evidence',('legibility',),
                discover=lambda state:(cap,),
                propose=lambda state,caps,receipts:(Action('verify',{}),) if not receipts else (),
                consume=lambda state,r:Delta(proved=(('legibility','current fixture'),))
                    if r.outcome['status']=='PASS_RELATIVE' else Delta(),
                verify=lambda state,receipts:not state.remaining,
                max_calls=2,min_distinct_tools=1,scope_reason='Single-claim teaching fixture')
        stale=execute('r1')
        self.assertEqual(stale.status,'OPEN')
        self.assertTrue(stale.receipts[0].executed)
        self.assertEqual(stale.state.remaining,('legibility',))
        self.assertEqual(execute('r2').status,'COMPLETE_RELATIVE')


if __name__=='__main__':
    unittest.main()

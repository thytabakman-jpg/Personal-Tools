import unittest
from Tools.goal import (GoalDependencyNode as Node, GoalDependencyEdge as Edge,
    GoalDependencyInventory as Inventory, assess_goal_dependencies)

class GoalDependencyTests(unittest.TestCase):
    def assess(self, edges=(), nodes=(), covered=('g',)):
        return assess_goal_dependencies(Inventory('frame:1',('g',),(Node('g'),*nodes),tuple(edges),covered,('inventory audit',) if covered else ())).roots[0]
    def test_empty_verified(self):
        self.assertEqual(self.assess().readiness_status,'READY_RELATIVE')
    def test_empty_unknown(self):
        self.assertEqual(self.assess(covered=()).knowledge_status,'OPEN')
    def test_missing_transitive(self):
        r=self.assess([Edge('g','a','artifact',('e',)),Edge('a','b','evidence',('e',))],[Node('a','SATISFIED',('receipt',))])
        self.assertEqual((r.missing,r.readiness_status),(('b',),'OPEN'))
    def test_cycle(self):
        r=self.assess([Edge('g','a','logical',('e',)),Edge('a','g','logical',('e',))],[Node('a')])
        self.assertEqual((r.cyclic,r.readiness_status),((('a','g'),),'BLOCKED'))
    def test_self_loop(self):
        self.assertEqual(self.assess([Edge('g','g','logical',('e',))]).cyclic,(('g',),))
    def test_optional_and_unknown(self):
        self.assertEqual(self.assess([Edge('g','a','resource',('e',),'OPTIONAL')]).readiness_status,'READY_RELATIVE')
        self.assertEqual(self.assess([Edge('g','a','conditional',('e',),'UNKNOWN')]).readiness_status,'OPEN')
    def test_unsatisfied(self):
        r=self.assess([Edge('g','a','authority',('e',))],[Node('a','UNSATISFIED',('receipt',))])
        self.assertEqual((r.knowledge_status,r.readiness_status),('CLOSED_RELATIVE','BLOCKED'))
    def test_satisfied(self):
        self.assertEqual(self.assess([Edge('g','a','artifact',('e',))],[Node('a','SATISFIED',('receipt',))]).readiness_status,'READY_RELATIVE')

class GoalDependencyIntegrationTests(unittest.TestCase):
    def frame(self,**kwargs):
        from Tools.goal import GoalFrame,GoalSlot,GoalFrameCandidate,GoalCandidate,GoalObject
        return GoalFrame((GoalSlot('g','question','authority',True,True),),
            (GoalFrameCandidate('g',GoalCandidate('c',GoalObject('x','target','scope','done'),(),('source',),True,True,True)),),frame_id='frame',version='1',**kwargs)
    def inventory(self,edges=(),nodes=(),covered=('g',)):
        from Tools.goal import goal_dependency_basis
        return Inventory(goal_dependency_basis('frame','1'),('g',),(Node('g'),*nodes),tuple(edges),covered,('audit',) if covered else ())
    def test_frame_status_separation(self):
        from Tools.goal import recover_goal_frame
        r=recover_goal_frame(self.frame(dependency_inventory=self.inventory([Edge('g','missing','artifact',('source',))])))
        self.assertEqual((r.status,r.dependency_status,r.dependency_readiness),('CLOSED_RELATIVE','OPEN','OPEN'))
        self.assertEqual(r.dependency_assessment.roots[0].missing_paths,(('g','missing'),))
    def test_frame_basis_mismatch(self):
        from Tools.goal import recover_goal_frame
        from dataclasses import replace
        with self.assertRaisesRegex(ValueError,'SCOPE_MISMATCH'):
            recover_goal_frame(self.frame(dependency_inventory=replace(self.inventory(),basis='old')))
    def test_frame_legacy_warning(self):
        from Tools.goal import recover_goal_frame,GoalFrameObject
        r=recover_goal_frame(self.frame(objects=(GoalFrameObject('a','artifact','scope','a',dependencies=('b',)),)))
        self.assertEqual((r.status,r.dependency_status,r.dependency_warnings),('CLOSED_RELATIVE','OPEN',(('a','b'),)))
    def test_frame_legacy_unmapped_not_ready(self):
        from Tools.goal import recover_goal_frame,GoalFrameObject
        r=recover_goal_frame(self.frame(objects=(GoalFrameObject('a','artifact','scope','a',dependencies=('b',)),),dependency_inventory=self.inventory()))
        self.assertEqual(r.dependency_readiness,'OPEN')
    def test_single_goal(self):
        from Tools.goal import recover_goal
        inv=self.inventory()
        r=recover_goal([self.frame().candidates[0].candidate],dependency_inventory=inv,dependency_basis=inv.basis)
        self.assertEqual((r.status,r.dependency_status,r.dependency_readiness),('CLOSED_RELATIVE','CLOSED_RELATIVE','READY_RELATIVE'))
        self.assertEqual(recover_goal([],dependency_inventory=inv,dependency_basis=inv.basis).dependency_readiness,'OPEN')
    def test_single_scope_mismatch(self):
        from Tools.goal import recover_goal
        with self.assertRaisesRegex(ValueError,'SCOPE_MISMATCH'):
            recover_goal([],dependency_inventory=self.inventory(),dependency_basis='stale')
    def test_configured_gate(self):
        from Tools.goal import recover_goal_configured,recover_goal_frame_configured
        inv=self.inventory()
        self.assertEqual(recover_goal_configured([],None,dependency_inventory=inv,dependency_basis=inv.basis).dependency_status,'NOT_EVALUATED')
        self.assertEqual(recover_goal_frame_configured(self.frame(dependency_inventory=inv),None).dependency_status,'NOT_EVALUATED')
    def test_independent_roots(self):
        inv=Inventory('scope',('g','h'),(Node('g'),Node('h')),(Edge('g','g','logical',('e',)),),('g','h'),('audit',))
        a,b=assess_goal_dependencies(inv).roots
        self.assertEqual((a.readiness_status,b.readiness_status),('BLOCKED','READY_RELATIVE'))
    def test_deep_chain(self):
        n=1100
        nodes=tuple(Node(str(i),'SATISFIED',('receipt',)) for i in range(n))
        edges=tuple(Edge(str(i),str(i+1),'logical',('e',)) for i in range(n-1))
        r=assess_goal_dependencies(Inventory('scope',('0',),nodes,edges,('0',),('audit',))).roots[0]
        self.assertEqual((len(r.paths),r.readiness_status),(n-1,'READY_RELATIVE'))
    def test_handoff_to_plan_requires_missing_precedence(self):
        from dataclasses import replace
        from Tools.plan import DependencyAudit,DependencyReview,FinalPlan,WorkPackage,validate_final_plan
        inv=Inventory('migration',('retire',),(Node('retire'),Node('copy'),Node('verify'),Node('census')),
            (Edge('retire','verify','evidence',('retirement contract',)),
             Edge('retire','census','artifact',('consumer census',)),
             Edge('verify','copy','artifact',('copy verification',))),('retire',),('scope review',))
        result=assess_goal_dependencies(inv)
        self.assertEqual(result.roots[0].knowledge_status,'CLOSED_RELATIVE')
        self.assertEqual(result.roots[0].readiness_status,'OPEN')
        # Host maps these goal-level prerequisites to explicit work packages; Plan independently audits precedence.
        audit=DependencyAudit('migration','migration',tuple(DependencyReview(n.node_id,('host mapping review',),
            tuple(e.prerequisite for e in inv.edges if e.consumer==n.node_id),coverage='COMPLETE_RELATIVE') for n in inv.nodes))
        p=FinalPlan('migration','preserve then retire',('retire',),(WorkPackage('copy'),WorkPackage('verify',('copy',)),
            WorkPackage('census'),WorkPackage('retire',('verify',))),('operator',),('local',),('retired',),
            ('preserved',),('loss',),('restore',),'migration',('verify',),dependency_audit=audit)
        self.assertEqual(validate_final_plan(p).dependency_result.missing_precedence,(('retire','census'),))
        p=replace(p,work_packages=p.work_packages[:-1]+(WorkPackage('retire',('verify','census')),))
        self.assertEqual(validate_final_plan(p).status,'PASS_RELATIVE')

"""Bounded application witnesses, including independent finite oracles."""
import unittest
from itertools import product, combinations
from Tools import root_cause as rc

B='fixture'
def row(failure, **kw):
    return dict({'basis':B,'evidence':'fixture evidence','failure':failure,'admitted':True},**kw)

class RootCauseApplicationTests(unittest.TestCase):
    def test_rivals_exhaustive(self):
        probes=('x','y'); ids=('a','b','c')
        for states in product((None,0,1),repeat=6):
            predictions={h:{p:v for p,v in zip(probes,states[2*i:2*i+2]) if v is not None} for i,h in enumerate(ids)}
            r=rc.audit_rival_discrimination(basis=B,probes=probes,predictions=predictions)
            for a,b in combinations(ids,2):
                expected=tuple(p for p in probes if p in predictions[a] and p in predictions[b] and predictions[a][p]!=predictions[b][p])
                self.assertEqual(r['pairs'][a,b]['different'],expected)
                self.assertEqual((a,b) in r['undiscriminated'],not expected)
            self.assertEqual(r['causal_assurance'],'OPEN')
    def test_recurrence_dispositions(self):
        r=rc.audit_recurrence(basis=B,cases=('a','b','c','d','e','f'),observations={'a':row(True),'b':row(False),'c':row(None),'d':row(True,basis='stale'),'e':row(True,admitted=False)})
        self.assertEqual([r[k] for k in ('recurred','not_recurred','unknown','stale','unlicensed','missing')],[('a',),('b',),('c',),('d',),('e',),('f',)])
        self.assertEqual(r['status'],'OPEN')
        self.assertEqual(rc.audit_recurrence(basis=B,cases=('a',),observations={'a':row(False)})['status'],'CLASSIFIED_RELATIVE')
    def test_intervention_truth_table(self):
        for role, after, isolated in product(('REMOVAL','COMPENSATION','OBSERVATION_ONLY'),(True,False,None),(True,False,None)):
            r=rc.audit_interventions(basis=B,mechanism='m',trials=('t',),observations={'t':dict(basis=B,evidence='e',mechanism='m',role=role,before_failure=True,after_failure=after,licensed=True,comparable=True,isolated=isolated)})
            expected='OPEN' if after is None else 'OBSERVATION_ONLY' if role=='OBSERVATION_ONLY' else 'FAILURE_PERSISTED' if after else 'COMPENSATION_ONLY' if role=='COMPENSATION' else 'DECLARED_REMOVAL_WITNESS' if isolated is True else 'RELIEF_WITH_UNRESOLVED_ATTRIBUTION'
            self.assertEqual(r['trials']['t'],expected)
            self.assertEqual(r['causal_assurance'],'OPEN')
    def test_mechanism_sets_exhaustive(self):
        ids=('a','b','c'); sets=tuple(frozenset(s) for n in range(4) for s in combinations(ids,n))
        for flags in product((None,True,False),repeat=len(sets)):
            table=dict(zip(sets,flags)); observations=[row(v,active=tuple(s)) for s,v in table.items() if v is not None]
            result=rc.audit_mechanism_sets(basis=B,mechanisms=ids,configurations=observations)
            for f in result['failing_sets']:
                proper=[k for k in sets if k < frozenset(f['active'])]
                expected='NOT_MINIMAL' if any(table[k] is True for k in proper) else 'MINIMAL_IN_TABLE' if all(table[k] is False for k in proper) else 'OPEN'
                self.assertEqual(f['status'],expected)
            self.assertEqual(result['status'],'CLASSIFIED_RELATIVE' if None not in flags else 'OPEN')
    def test_conflicting_configuration_not_certified(self):
        r=rc.audit_mechanism_sets(basis=B,mechanisms=('a',),configurations=[row(True,active=()),row(False,active=()),row(True,active=('a',))])
        self.assertEqual(r['status'],'CONFLICT');self.assertEqual(r['failing_sets'][0]['status'],'OPEN')
    def test_invalid_inputs_fail_closed(self):
        with self.assertRaises(ValueError):rc.audit_rival_discrimination(basis=B,probes='x',predictions={'a':{}})
        with self.assertRaises(ValueError):rc.audit_recurrence(basis=B,cases=('a',),observations={'a':row(1)})
        with self.assertRaises(ValueError):rc.audit_interventions(basis=B,mechanism='m',trials=('t',),observations={'t':{'basis':B}})
        with self.assertRaises(ValueError):rc.audit_mechanism_sets(basis=B,mechanisms=('a',),configurations=[row(True,active=('unknown',))])

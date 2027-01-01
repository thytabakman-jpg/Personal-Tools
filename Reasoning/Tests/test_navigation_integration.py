import unittest
from ICC.icc import Action, Capability, Delta, run
from Tools.knowledge_web_explorer import audit, propose_repairs
from Tools.verify import verify, Witness

class TestNavigationIntegration(unittest.TestCase):
    def test_icc_actual_repair_and_verify(self):
        src={'README.md':'# Home\n[a](a.md)', 'a.md':'[home](old.md)'}
        cap=(Capability('audit','1','navigation',audit),Capability('candidate','1','candidate repair',propose_repairs),Capability('verify','1','claim closure',lambda basis,required,witnesses:verify(basis,required,[Witness(**w) for w in witnesses])))
        args=dict(basis='frozen',files=list(src),sources=src,authorities=['README.md'],complete=True)
        def propose(state,caps,receipts):
            if 'diagnosis' in state.remaining: return [Action('audit',args)]
            if 'repair' in state.remaining: return [Action('candidate',dict(args,redirects={'old.md':'README.md'}))]
            if 'closure' in state.remaining:
                return [Action('verify',dict(basis='frozen:candidate',required=['navigation'],witnesses=[dict(obligation='navigation',basis='frozen:candidate',source='candidate full rescan',status='PASS')]))]
            return []
        def consume(state,receipt):
            if receipt.name=='audit' and receipt.outcome['defects'][0]['reason']=='MISSING_TARGET': return Delta(proved=(('diagnosis','actual missing target'),))
            if receipt.name=='candidate' and receipt.outcome['status']=='CANDIDATE_PASS_RELATIVE' and receipt.outcome['edits']=={'a.md':'[home](README.md)'}: return Delta(proved=(('repair','exact candidate and rescan'),))
            if receipt.name=='verify' and receipt.outcome['status']=='PASS_RELATIVE': return Delta(proved=(('closure','relative witness conjunction'),))
            return Delta()
        result=run('audit candidate then verify',['diagnosis','repair','closure'],discover=lambda _:cap,propose=propose,consume=consume,min_distinct_tools=3,verify=lambda s,r:len(r)==3 and r[1].outcome['after']['status']=='PASS_RELATIVE' and src['a.md']=='[home](old.md)')
        self.assertEqual(result.status,'COMPLETE_RELATIVE'); self.assertEqual([x.name for x in result.receipts],['audit','candidate','verify'])

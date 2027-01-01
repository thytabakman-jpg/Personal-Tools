"""Transfer: evaluate target-relative semantic transfer proposals, without mutation."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Proposal:
    source: str
    target: str
    item: str
    target_job: str
    provenance: str
    applicability: str='OPEN'
    license: str='OPEN'
    effect: str='OPEN'
    existing: str='OPEN'
    preservation: str='OPEN'

def assess(proposal):
    p=proposal
    if not isinstance(p,Proposal) or not all(isinstance(v,str) and v.strip() for v in (p.source,p.target,p.item,p.target_job,p.provenance)) or p.source==p.target: raise ValueError('invalid transfer identity')
    gates={'applicability':p.applicability,'license':p.license,'effect':p.effect,'existing':p.existing,'preservation':p.preservation}
    if any(not isinstance(v,str) or v not in {'PASS','FAIL','OPEN'} for v in gates.values()): raise ValueError('invalid gate')
    # Existing PASS means already represented; FAIL means no equivalent owner found.
    if p.existing=='PASS': status='ALREADY_COVERED'
    elif 'FAIL' in (p.applicability,p.license,p.effect,p.preservation): status='REJECT'
    elif p.existing=='FAIL' and all(v=='PASS' for k,v in gates.items() if k!='existing'): status='PROPOSED_RELATIVE'
    else: status='OPEN'
    return {'status':status,'proposal':p,'gates':gates,'mutation_authorized':False}

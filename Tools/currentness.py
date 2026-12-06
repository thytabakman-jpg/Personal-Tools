"""Currentness: compare an identified built object with an admitted current basis."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Basis:
    identity: str
    generation: str
    content: str
    evidence: str

def assess(built, latest, *, delta=(), preserved=None, patchable=None, superseded=False, dependents=()):
    if not isinstance(built,Basis) or not isinstance(latest,Basis):
        raise ValueError('basis records required')
    if isinstance(delta,(str,bytes)) or isinstance(dependents,(str,bytes)):
        raise ValueError('invalid delta or dependent inventory')
    changes=tuple(delta)
    dependents=tuple(dependents)
    if any(not isinstance(x,str) or not x.strip() for x in changes+dependents):
        raise ValueError('invalid delta or dependent inventory')
    ready=all(isinstance(x,str) and x.strip() for b in (built,latest) for x in (b.identity,b.generation,b.content,b.evidence))
    if not ready or built.identity!=latest.identity:
        status='OPEN'
    elif superseded is True:
        status='SUPERSEDED'
    elif not changes:
        status='CURRENT' if (built.generation,built.content)==(latest.generation,latest.content) else 'OPEN'
    elif preserved is False:
        status='REPLACE'
    elif preserved is True and patchable is True:
        status='PATCH'
    else:
        status='OPEN'
    return {'status':status,'built':built,'latest':latest,'delta':changes,'dependents':tuple(dependents)}

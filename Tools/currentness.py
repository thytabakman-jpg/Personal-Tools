"""Currentness: compare an identified built object with an admitted current basis."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Basis:
    identity: str
    generation: str
    content: str
    evidence: str

def assess(built, latest, *, delta=(), preserved=None, patchable=None, superseded=False, dependents=()):
    """Compare the built and current identities; CURRENT is not a quality verdict.

    Equal generation and content on one admitted identity yield CURRENT when
    no changes are declared. Different bases without an admitted delta remain
    OPEN. PATCH and REPLACE classify a proposed route, not an executed repair.
    """
    if not isinstance(built,Basis) or not isinstance(latest,Basis):
        raise ValueError('basis records required')
    if isinstance(delta,(str,bytes)) or isinstance(dependents,(str,bytes)):
        raise ValueError('invalid delta or dependent inventory')
    changes=tuple(delta)
    dependents=tuple(dependents)
    if any(not isinstance(x,str) or not x.strip() for x in changes+dependents):
        raise ValueError('invalid delta or dependent inventory')
    ready=all(isinstance(x,str) and x.strip() for b in (built,latest) for x in (b.identity,b.generation,b.content,b.evidence))
    flags_valid=(type(superseded) is bool and
                 all(x is None or type(x) is bool for x in (preserved,patchable)))
    if not ready or not flags_valid or built.identity!=latest.identity:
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


def assess_dependencies(required, latest):
    """Classify declared consumers by their exact dependency generation/content.

    required maps consumer IDs to nonempty identity->Basis maps. latest maps
    dependency identities to admitted current Basis records. Missing evidence
    remains OPEN, not stale. No structural link alone proves dependency.
    """
    from collections.abc import Mapping
    def valid(key, basis):
        return (isinstance(key, str) and bool(key.strip()) and type(basis) is Basis
                and basis.identity == key and all(isinstance(x, str) and x.strip()
                    for x in (basis.generation, basis.content, basis.evidence)))
    if not isinstance(required, Mapping) or not isinstance(latest, Mapping):
        raise ValueError('dependency basis mappings required')
    if any(not valid(key, basis) for key, basis in latest.items()):
        raise ValueError('invalid latest dependency basis')
    consumers = {}
    for consumer, dependencies in required.items():
        if (not isinstance(consumer, str) or not consumer.strip()
                or not isinstance(dependencies, Mapping) or not dependencies
                or any(not valid(key, basis) for key, basis in dependencies.items())):
            raise ValueError('invalid consumer dependency inventory')
        stale = tuple(sorted(key for key, basis in dependencies.items() if key in latest
            and (basis.generation, basis.content) != (latest[key].generation, latest[key].content)))
        missing = tuple(sorted(dependencies.keys() - latest.keys()))
        consumers[consumer] = {'status': 'STALE' if stale else 'OPEN' if missing else 'CURRENT',
                               'stale': stale, 'missing': missing}
    return consumers


def assess_manifest(built, latest, *, built_complete=False, latest_complete=False, required_latest=()):
    """Compare admitted path->Basis manifests; omitted paths are not removals
    unless the corresponding inventory is declared complete by the host."""
    from collections.abc import Mapping
    if type(built_complete) is not bool or type(latest_complete) is not bool:
        raise ValueError('manifest completeness flags required')
    for m in (built, latest):
        if not isinstance(m, Mapping) or any(type(k) is not str or not k.strip() or type(v) is not Basis or v.identity != k or any(type(s) is not str or not s.strip() for s in (v.generation,v.content,v.evidence)) for k,v in m.items()):
            raise ValueError('invalid manifest basis')
    if isinstance(required_latest, (str, bytes, Mapping)):
        raise ValueError("invalid required latest inventory")
    required = tuple(required_latest)
    if any(type(k) is not str or not k.strip() for k in required) or len(set(required)) != len(required):
        raise ValueError("invalid required latest inventory")
    missing_required = tuple(sorted(set(required) - latest.keys()))
    paths = {}
    for k in sorted(built.keys() | latest.keys()):
        if k not in built: status = 'ADDED' if built_complete else 'OPEN'
        elif k not in latest: status = 'REMOVED' if latest_complete else 'OPEN'
        elif built[k].content != latest[k].content: status = 'CHANGED'
        elif built[k].generation != latest[k].generation: status = 'GENERATION_ONLY'
        else: status = 'UNCHANGED'
        paths[k] = status
    changed = any(s in {'ADDED','REMOVED','CHANGED','GENERATION_ONLY'} for s in paths.values())
    return {'status': 'STALE' if changed else 'CURRENT' if built_complete and latest_complete and not missing_required else 'OPEN',
            'paths': paths, 'missing_required': missing_required, 'inventory_complete': built_complete and latest_complete,
            'unresolved': tuple(k for k,s in paths.items() if s == 'OPEN')}

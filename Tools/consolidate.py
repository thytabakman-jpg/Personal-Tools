# Executable responsibility map (logical sections; source order may differ):
# 1. Identity: module docstring and governing specification
# 2. Imports: standard library dataclasses
# 3. Configuration: explicit interpretation keys; no global settings
# 4. Types: Unit and Edge
# 5. Admission: _text, _sequence and run_consolidate input validation
# 6. Primitives: exact representation key and provenance union
# 7. Algorithms: grouping, mapping and incident-edge protection
# 8. Orchestration: run_consolidate
# 9. Result: survivor map, source records and scoped dispositions
# 10. Public interfaces: Unit, Edge, run_consolidate

"""Bounded exact consolidation; see Consolidate Specification §§3–8.

The host supplies frozen units, explicit interpretation keys and provenance.
This does not decide semantic equivalence, synthesize prose or mutate files.
"""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Unit:
    id: str
    text: str
    context: str
    provenance: tuple[str, ...]
    qualifications: tuple[str, ...] = ()


@dataclass(frozen=True)
class Edge:
    source: str
    target: str
    relation: str


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _sequence(value):
    return isinstance(value, tuple) and all(_text(x) for x in value)


def run_consolidate(units, edges=()):
    """Merge identical declared representations with no incident relationships.

    Return survivors, complete original-to-survivor mapping, original units,
    unchanged edges and explicit blocked exact groups. No semantic closure claim.
    """
    units, edges = tuple(units), tuple(edges)
    by_id = {}
    for u in units:
        if (not isinstance(u, Unit) or not all(_text(x) for x in (u.id, u.text, u.context))
                or not _sequence(u.provenance) or not u.provenance
                or not _sequence(u.qualifications) or u.id in by_id):
            raise ValueError('INVALID_OR_DUPLICATE_UNIT')
        by_id[u.id] = u
    incident = set()
    for e in edges:
        if (not isinstance(e, Edge) or not all(_text(x) for x in (e.source, e.target, e.relation))
                or e.source not in by_id or e.target not in by_id):
            raise ValueError('INVALID_EDGE')
        incident.update((e.source, e.target))
    groups = {}
    for u in units:
        groups.setdefault((u.text, u.context, u.qualifications), []).append(u)
    mapping = {u.id: u.id for u in units}
    survivors = dict(by_id)
    blocked = []
    for group in groups.values():
        if len(group) < 2:
            continue
        if any(u.id in incident for u in group):
            blocked.append(tuple(u.id for u in group))
            continue
        first = group[0]
        survivors[first.id] = replace(first, provenance=tuple(dict.fromkeys(
            p for u in group for p in u.provenance)))
        for u in group[1:]:
            mapping[u.id] = first.id
            del survivors[u.id]
    removed = len(units) - len(survivors)
    return {'status': 'IMPROVED_IN_EXACT_SCOPE' if removed else 'NO_EXACT_GAIN',
            'units': tuple(survivors.values()), 'source_map': mapping,
            'original_units': units, 'edges': edges, 'removed_count': removed,
            'blocked_groups': tuple(blocked), 'semantic_status': 'OPEN'}

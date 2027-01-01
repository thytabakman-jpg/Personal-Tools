# Executable responsibility map (logical sections; source order may differ):
# 1. Identity: module docstring and governing specification
# 2. Imports: standard library mapping, dataclasses, hashlib and JSON
# 3. Configuration: explicit interpretation keys; no global settings
# 4. Types: Unit, Edge and ExactSpanWitness
# 5. Admission: unit, edge, text-snapshot and span validation
# 6. Primitives: exact representation key, provenance union and snapshot digests
# 7. Algorithms: grouping, incident-edge protection and source partition verification
# 8. Orchestration: run_consolidate and verify_exact_coverage
# 9. Result: survivor map, source records and scoped evidence or issues
# 10. Public interfaces: Unit, Edge, ExactSpanWitness, run_consolidate, verify_exact_coverage

"""Bounded exact consolidation; see Consolidate Specification §§3–8.

The host supplies frozen units, explicit interpretation keys and provenance.
This does not decide semantic equivalence, synthesize prose or mutate files.
"""
from collections.abc import Mapping
from dataclasses import dataclass, replace
from hashlib import sha256
import json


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


@dataclass(frozen=True)
class ExactSpanWitness:
    source: str
    source_start: int
    source_end: int
    target: str
    target_start: int
    target_end: int


def _snapshot(documents):
    if not isinstance(documents, Mapping):
        raise ValueError("TEXT_SNAPSHOT_MAPPING_REQUIRED")
    snapshot = dict(documents)
    if any(type(key) is not str or not key.strip() or type(value) is not str
           for key, value in snapshot.items()):
        raise ValueError("INVALID_TEXT_SNAPSHOT")
    return snapshot


def _snapshot_digest(snapshot):
    # Canonical encoding: sorted ID/text pairs with ASCII-escaped JSON.
    packed = json.dumps(sorted(snapshot.items()), ensure_ascii=True, separators=(",", ":"))
    return sha256(packed.encode("ascii")).hexdigest()


def verify_exact_coverage(before, after, witnesses):
    """Check exact source-partition coverage on supplied text snapshots.

    Offsets are half-open Python text offsets (Unicode code points).
    Each nonempty source must be partitioned without gaps or overlaps by
    witnesses whose target slices match exactly. Multiple source spans may
    use the same target span. No context, authority or preservation of a
    dependency is inferred, and this operation never authorizes mutation.
    """
    before = _snapshot(before)
    if not before:
        raise ValueError("NONEMPTY_SOURCE_INVENTORY_REQUIRED")
    after = _snapshot(after)
    verified = {source: [] for source in before}
    issues = []
    for w in witnesses:
        if (type(w) is not ExactSpanWitness
                or type(w.source) is not str or type(w.target) is not str
                or any(type(i) is not int for i in (
                    w.source_start, w.source_end, w.target_start, w.target_end))):
            raise ValueError("INVALID_EXACT_SPAN_WITNESS")
        original, candidate = before.get(w.source), after.get(w.target)
        if (original is None or candidate is None
                or not 0 <= w.source_start < w.source_end <= len(original)
                or not 0 <= w.target_start < w.target_end <= len(candidate)):
            issues.append(("INVALID_SPAN", w))
        elif (w.source_end - w.source_start != w.target_end - w.target_start
                or original[w.source_start:w.source_end] != candidate[w.target_start:w.target_end]):
            issues.append(("TEXT_MISMATCH", w))
        else:
            verified[w.source].append(w)

    accepted = []
    for source, text in sorted(before.items()):
        cursor = 0
        for w in sorted(verified[source], key=lambda q: (
                q.source_start, q.source_end, q.target, q.target_start, q.target_end)):
            if w.source_start > cursor:
                issues.append(("SOURCE_GAP", source, cursor, w.source_start))
            elif w.source_start < cursor:
                issues.append(("SOURCE_OVERLAP", source, w.source_start, min(cursor, w.source_end)))
            cursor = max(cursor, w.source_end)
            accepted.append(w)
        if cursor < len(text):
            issues.append(("SOURCE_GAP", source, cursor, len(text)))

    return {
        "status": "EXACT_TEXT_COVERAGE_VERIFIED" if not issues else "OPEN",
        "before_digest": _snapshot_digest(before),
        "after_digest": _snapshot_digest(after),
        "verified_witnesses": tuple(accepted),
        "issues": tuple(issues),
        "semantic_status": "OPEN",
        "dependency_status": "OPEN",
    }

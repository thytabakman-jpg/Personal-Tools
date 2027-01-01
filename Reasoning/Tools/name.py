# Governing specification: Documentation/Tool Specifications/Name Specification.md
"""Bounded, evidence-relative name selection; no external mutation."""
from dataclasses import dataclass
import unicodedata


@dataclass(frozen=True)
class NameCandidate:
    subject: str
    qualifier: str
    evidence: str
    subject_fit: int  # 1 contextual, 2 relevant, 3 governing identity
    qualifier_fit: int  # 0 absent, 1 useful, 2 distinguishing


def _key(text):
    return unicodedata.normalize('NFC', text).casefold()


def select_name(candidates, *, occupied=(), separator=': ', suffix='',
                max_length=80, forbidden=''):
    """Select from host-grounded candidates, preserving ambiguity and collisions.

    Occupied names exclude the target object's own current name. Length is in
    Unicode code points; collision policy is NFC plus casefold. No claim of
    semantic evidence verification or platform-specific filename validity.
    """
    if (type(max_length) is not int or max_length < 1 or
            not all(type(x) is str for x in (separator, suffix, forbidden)) or
            isinstance(occupied, (str, bytes)) or
            isinstance(candidates, (str, bytes))):
        raise ValueError('INVALID_NAME_POLICY')
    occupied = tuple(occupied)
    if any(type(x) is not str or not x.strip() for x in occupied):
        raise ValueError('INVALID_OCCUPIED_NAME')
    occupied_keys = {_key(x) for x in occupied}
    rows = []
    seen = {}
    conflict = False
    for c in candidates:
        if (type(c) is not NameCandidate or
                not all(type(x) is str for x in (c.subject, c.qualifier, c.evidence)) or
                not c.subject.strip() or not c.evidence.strip() or
                c.subject != c.subject.strip() or c.qualifier != c.qualifier.strip() or
                type(c.subject_fit) is not int or c.subject_fit not in (1, 2, 3) or
                type(c.qualifier_fit) is not int or c.qualifier_fit not in (0, 1, 2) or
                bool(c.qualifier) != bool(c.qualifier_fit)):
            raise ValueError('INVALID_NAME_CANDIDATE')
        name = c.subject + (separator + c.qualifier if c.qualifier else '') + suffix
        key = _key(name)
        identity = (_key(c.subject), c.subject_fit, c.qualifier_fit)
        if key in seen and seen[key] != identity:
            conflict = True
        seen[key] = identity
        reasons = []
        if len(name) > max_length:
            reasons.append('LENGTH')
        if any(ch in forbidden or unicodedata.category(ch) == 'Cc' for ch in name):
            reasons.append('FORBIDDEN_CHARACTER')
        if key in occupied_keys:
            reasons.append('COLLISION')
        rows.append((c, name, tuple(reasons)))
    def result(status, reason, alternatives=()):
        return {'status': status, 'name': alternatives[0] if status == 'SELECTED' else None,
                'alternatives': alternatives, 'reason': reason, 'rows': tuple(rows)}
    if conflict:
        return {'status': 'CONFLICT', 'name': None, 'alternatives': (),
                'reason': 'INCONSISTENT_RENDERED_CANDIDATE', 'rows': ()}
    if not rows:
        return result('OPEN', 'NO_GROUNDED_CANDIDATES')
    best_subject = max(c.subject_fit for c, _, _ in rows)
    primary = [(c, n, r) for c, n, r in rows if c.subject_fit == best_subject]
    if len({_key(c.subject) for c, _, _ in primary}) > 1:
        return result('OPEN', 'AMBIGUOUS_SUBJECT', tuple(sorted({n for _, n, _ in primary})))
    feasible = [(c, n) for c, n, r in primary if not r]
    if not feasible:
        return result('BLOCKED', 'NO_ADMISSIBLE_PRIMARY_NAME')
    # Lexicographic rank: maximize qualifier fit, then minimize rendered length.
    best_rank = max((c.qualifier_fit, -len(n)) for c, n in feasible)
    names = tuple(sorted({n for c, n in feasible if (c.qualifier_fit, -len(n)) == best_rank}))
    if len(names) != 1:
        return result('OPEN', 'TIED_NAMES', names)
    return result('SELECTED', 'BEST_ADMITTED_NAME', names)

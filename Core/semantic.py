"""Shared source-bound semantic admission. Truth and independent reasoning remain host responsibilities."""
from dataclasses import dataclass, asdict
from hashlib import sha256
import json
import re


def _digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


@dataclass(frozen=True)
class Source:
    id: str
    text: str | None
    scope: str = 'FULL'
    coverage: str = 'UNKNOWN'
    recovery: str = 'UNTRIED'

    def observed_coverage(self):
        if self.text is None or not self.text.strip():
            return 'MISSING'
        # Only explicit coverage metadata, not arbitrary dialogue, is classified.
        header = '\n'.join(line for line in self.text.splitlines()[:12]
                           if re.match(r'\s*(coverage|transcript coverage|source coverage)\s*:', line, re.I))
        if re.search(r'mid[- ]discussion|mid[- ]sentence|cutoff|incomplete|partial|truncated|still underway|missing', header, re.I):
            return 'PARTIAL'
        return self.coverage


@dataclass(frozen=True)
class Span:
    source: str
    start: int
    end: int
    quote: str


@dataclass(frozen=True)
class Claim:
    id: str
    role: str  # OUTCOME, CONSTRAINT, INSTRUMENT
    text: str
    spans: tuple[Span, ...]


@dataclass(frozen=True)
class Gap:
    id: str
    source: str
    reason: str
    route: str  # RECOVER, ASK, CONTINUE; CONTINUE is nonmaterial only
    question: str = ''


@dataclass(frozen=True)
class Review:
    reviewer: str
    basis: str
    proposal: tuple[str, ...]
    claims: tuple[Claim, ...]
    gaps: tuple[Gap, ...] = ()
    reviewed_sources: tuple[str, ...] = ()


def source_basis(sources):
    rows = tuple(sources)
    if not rows or any(type(s) is not Source or not isinstance(s.id, str) or not s.id.strip()
                       or (s.text is not None and not isinstance(s.text, str))
                       or s.scope not in {'FULL', 'EXCERPT'} or s.coverage not in {'COMPLETE', 'PARTIAL', 'UNKNOWN'}
                       or s.recovery not in {'UNTRIED', 'EXHAUSTED'} for s in rows):
        raise ValueError('INVALID_SOURCE_INVENTORY')
    if len({s.id for s in rows}) != len(rows):
        raise ValueError('DUPLICATE_SOURCE_ID')
    return _digest([asdict(s) for s in sorted(rows, key=lambda s: s.id)])


def valid_span(span, inventory):
    if type(span) is not Span or span.source not in inventory:
        return False
    text = inventory[span.source].text
    return (isinstance(text, str) and type(span.start) is int and type(span.end) is int
            and 0 <= span.start < span.end <= len(text) and isinstance(span.quote, str)
            and bool(span.quote.strip()) and text[span.start:span.end] == span.quote)


def audit(sources, reviews):
    """Never infer semantic truth from matching IDs, positive flags or tool counts."""
    sources, reviews = tuple(sources), tuple(reviews)
    basis = source_basis(sources)
    inventory = {s.id: s for s in sources}
    gaps, issues, frames = [], [], []
    for s in sources:
        coverage = s.observed_coverage()
        if coverage == 'MISSING' or (s.scope == 'FULL' and coverage != 'COMPLETE'):
            route = 'ASK' if s.recovery == 'EXHAUSTED' else 'RECOVER'
            gaps.append(Gap('coverage:' + s.id, s.id, 'Required source coverage: ' + coverage,
                            route, 'Can you provide the missing material for ' + s.id + ', or confirm the narrower scope?'))
        elif coverage != 'COMPLETE':
            gaps.append(Gap('coverage:' + s.id, s.id, 'Excerpt only; full source coverage ' + coverage, 'CONTINUE'))
    for r in reviews:
        if type(r) is not Review or r.basis != basis or not isinstance(r.reviewer, str) or not r.reviewer.strip():
            issues.append('INVALID_OR_STALE_REVIEW'); continue
        if type(r.reviewed_sources) is not tuple or set(r.reviewed_sources) != set(inventory):
            issues.append('SOURCE_REVIEW_COVERAGE_OPEN')
        if type(r.claims) is not tuple or type(r.gaps) is not tuple:
            issues.append('INVALID_REVIEW_COLLECTIONS'); continue
        if type(r.proposal) is not tuple or not r.proposal or any(not isinstance(v, str) or not v.strip() for v in r.proposal):
            issues.append('MISSING_PROPOSAL')
        claims = {}
        for c in r.claims:
            if (type(c) is not Claim or not isinstance(c.id, str) or not c.id.strip() or c.id in claims
                    or c.role not in {'OUTCOME', 'CONSTRAINT', 'INSTRUMENT'} or not isinstance(c.text, str)
                    or not c.text.strip() or not c.spans or not all(valid_span(s, inventory) for s in c.spans)):
                issues.append('INVALID_CLAIM_OR_SPAN'); continue
            claims[c.id] = (c.role, c.text)
        if not any(role == 'OUTCOME' for role, _ in claims.values()):
            issues.append('NO_ACTUAL_OUTCOME')
        frames.append((r.proposal, claims))
        for g in r.gaps:
            if (type(g) is not Gap or g.source not in inventory or not g.id or not g.reason
                    or g.route not in {'RECOVER', 'ASK', 'CONTINUE'} or (g.route == 'ASK' and not g.question.strip())):
                issues.append('INVALID_GAP'); continue
            gaps.append(g)
    reviewers = tuple(r.reviewer for r in reviews if type(r) is Review)
    if len(set(x.strip().casefold() for x in reviewers if isinstance(x, str))) < 2:
        issues.append('SECOND_SOURCE_REVIEW_REQUIRED')
    if frames and any(f != frames[0] for f in frames[1:]):
        issues.append('INTERPRETATIONS_NOT_RECONCILED')
    blocking = tuple(g for g in dict.fromkeys(gaps) if g.route != 'CONTINUE')
    next_action = ('RECOVER' if any(g.route == 'RECOVER' for g in blocking) else 'ASK' if blocking
                   else 'REVIEW' if issues else 'CONTINUE')
    return {'status': 'READY_RELATIVE' if next_action == 'CONTINUE' else 'OPEN', 'basis': basis,
            'next_action': next_action, 'issues': tuple(dict.fromkeys(issues)), 'gaps': tuple(dict.fromkeys(gaps)),
            'reviews': reviews, 'source_inventory': tuple((s.id, s.observed_coverage(), s.scope, _digest(s.text)) for s in sources),
            'proposal': frames[0][0] if frames else (), 'claims': frames[0][1] if frames else {},
            'independence': 'HOST_ATTESTED_NOT_PROVED'}


@dataclass(frozen=True)
class OutcomeWitness:
    obligation: str
    basis: str
    reviewer: str
    status: str
    spans: tuple[Span, ...]
    artifact_basis: str


def check_goal_binding(goal_result, sources):
    admission = goal_result['admission']
    if audit(sources, admission['reviews']) != admission:
        raise ValueError('STALE_OR_MODIFIED_GOAL_ADMISSION')
    if goal_result['status'] == 'CLOSED_RELATIVE':
        recovered = goal_result['recovery']
        if (recovered is None or recovered.status != 'CLOSED_RELATIVE' or recovered.active_goal is None
                or tuple(getattr(recovered.active_goal, k) for k in ('X', 'T', 'I', 'Sigma')) != admission['proposal']
                or admission['status'] != 'READY_RELATIVE'):
            raise ValueError('GOAL_IDENTITY_NOT_BOUND')
    return admission


def verify_outcomes(admission, artifacts, witnesses, *, producer):
    """Require artifact-grounded outcome/constraint witnesses from a distinct reviewer."""
    artifacts, witnesses = tuple(artifacts), tuple(witnesses)
    if not isinstance(producer, str) or not producer.strip():
        raise ValueError('PRODUCER_ID_REQUIRED')
    artifact_basis = source_basis(artifacts) if artifacts else _digest([])
    inventory = {s.id: s for s in artifacts}
    required = {k for k, v in admission['claims'].items() if v[0] != 'INSTRUMENT'}
    states = {k: set() for k in required}
    invalid = []
    for w in witnesses:
        if (type(w) is not OutcomeWitness or w.obligation not in required or w.basis != admission['basis']
                or not isinstance(w.reviewer, str) or not w.reviewer.strip() or w.reviewer.strip().casefold() == producer.strip().casefold()
                or w.artifact_basis != artifact_basis or w.status not in {'PASS', 'FAIL', 'OPEN'} or not w.spans or not all(valid_span(s, inventory) for s in w.spans)):
            invalid.append(w); continue
        states[w.obligation].add(w.status)
    passed = admission['status'] == 'READY_RELATIVE' and bool(artifacts) and bool(required) and not invalid and all(v == {'PASS'} for v in states.values())
    return {'status': 'PASS_RELATIVE' if passed else 'OPEN', 'basis': admission['basis'], 'artifact_basis': artifact_basis,
            'states': {k: tuple(sorted(v)) for k, v in states.items()}, 'invalid': tuple(invalid), 'witnesses': witnesses}

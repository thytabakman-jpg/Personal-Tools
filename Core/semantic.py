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
    role: str  # OUTCOME, CONSTRAINT, INSTRUMENT, STATE, RESOURCE, PREFERENCE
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
class Observation:
    id: str
    value: str
    spans: tuple[Span, ...]


@dataclass(frozen=True)
class Hypothesis:
    id: str
    gap_id: str
    value: str
    effect: str
    spans: tuple[Span, ...]
    predictions: tuple[tuple[str, str], ...] = ()


@dataclass(frozen=True)
class QuestionProbe:
    id: str
    gap_id: str
    text: str
    answers: tuple[tuple[str, str], ...]
    spans: tuple[Span, ...] = ()
    burden: float = 0.0


@dataclass(frozen=True)
class Review:
    reviewer: str
    basis: str
    proposal: tuple[str, ...]
    claims: tuple[Claim, ...]
    gaps: tuple[Gap, ...] = ()
    reviewed_sources: tuple[str, ...] = ()
    observations: tuple[Observation, ...] = ()
    hypotheses: tuple[Hypothesis, ...] = ()
    questions: tuple[QuestionProbe, ...] = ()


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


def _is_partial_function(pairs, domain, valid_value):
    """A finite partial function: each supplied domain key has exactly one value.

    A missing key is permitted; duplicate keys and out-of-domain keys are not.
    The caller owns the codomain predicate.
    """
    if type(pairs) is not tuple or not all(type(pair) is tuple and len(pair) == 2
                                           for pair in pairs):
        return False
    if any(not isinstance(key, str) or key not in domain or not valid_value(value)
           for key, value in pairs):
        return False
    return len({key for key, _ in pairs}) == len(pairs)


def audit(sources, reviews):
    """Never infer semantic truth from matching IDs, positive flags or tool counts."""
    sources, reviews = tuple(sources), tuple(reviews)
    basis = source_basis(sources)
    inventory = {s.id: s for s in sources}
    # The declared gap domain is the union of coverage and review gap IDs.
    coverage_gap_ids = {'coverage:' + s.id for s in sources}
    review_gap_ids = {g.id for review in reviews
                      if type(review) is Review and type(review.gaps) is tuple
                      for g in review.gaps
                      if type(g) is Gap and isinstance(g.id, str) and g.id.strip()}
    declared_gap_ids = coverage_gap_ids | review_gap_ids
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
                    or c.role not in {'OUTCOME', 'CONSTRAINT', 'INSTRUMENT', 'STATE', 'RESOURCE', 'PREFERENCE'} or not isinstance(c.text, str)
                    or not c.text.strip() or not c.spans or not all(valid_span(s, inventory) for s in c.spans)):
                issues.append('INVALID_CLAIM_OR_SPAN'); continue
            claims[c.id] = (c.role, c.text)
        if not any(role == 'OUTCOME' for role, _ in claims.values()):
            issues.append('NO_ACTUAL_OUTCOME')
        frames.append((r.proposal, claims))
        for g in r.gaps:
            if (type(g) is not Gap or not isinstance(g.source, str) or g.source not in inventory
                    or not isinstance(g.id, str) or not g.id.strip()
                    or not isinstance(g.reason, str) or not g.reason.strip()
                    or g.route not in {'RECOVER', 'ASK', 'CONTINUE'}
                    or not isinstance(g.question, str)
                    or (g.route == 'ASK' and not g.question.strip())):
                issues.append('INVALID_GAP'); continue
            gaps.append(g)
        if any(type(rows) is not tuple for rows in (r.observations, r.hypotheses, r.questions)):
            issues.append('INVALID_INFERENCE_COLLECTIONS')
            continue
        observations = {}
        for observation in r.observations:
            if (type(observation) is not Observation or not isinstance(observation.id, str)
                    or not observation.id.strip() or observation.id in observations
                    or not isinstance(observation.value, str) or not observation.value.strip()
                    or type(observation.spans) is not tuple or not observation.spans
                    or not all(valid_span(span, inventory) for span in observation.spans)):
                issues.append('INVALID_OBSERVATION')
                continue
            observations[observation.id] = observation
        hypotheses = {}
        for hypothesis in r.hypotheses:
            predictions = hypothesis.predictions if type(hypothesis) is Hypothesis else ()
            if (type(hypothesis) is not Hypothesis or not isinstance(hypothesis.id, str)
                    or not hypothesis.id.strip() or hypothesis.id in hypotheses
                    or not isinstance(hypothesis.gap_id, str) or hypothesis.gap_id not in declared_gap_ids
                    or not isinstance(hypothesis.value, str) or not hypothesis.value.strip()
                    or not isinstance(hypothesis.effect, str) or not hypothesis.effect.strip()
                    or type(hypothesis.spans) is not tuple or not hypothesis.spans
                    or not all(valid_span(span, inventory) for span in hypothesis.spans)
                    or not _is_partial_function(predictions, observations,
                                                lambda value: isinstance(value, str) and bool(value.strip()))):
                issues.append('INVALID_HYPOTHESIS')
                continue
            hypotheses[hypothesis.id] = hypothesis
        for question in r.questions:
            answers = question.answers if type(question) is QuestionProbe else ()
            if (type(question) is not QuestionProbe or not isinstance(question.id, str)
                    or not question.id.strip() or not isinstance(question.gap_id, str)
                    or question.gap_id not in declared_gap_ids
                    or not isinstance(question.text, str) or not question.text.strip()
                    or not _is_partial_function(answers, hypotheses,
                                                lambda value: isinstance(value, str) and value in {'YES', 'NO', 'UNKNOWN'})
                    or type(question.spans) is not tuple
                    or not all(valid_span(span, inventory) for span in question.spans)
                    or type(question.burden) not in (int, float)
                    or not 0 <= question.burden <= 1):
                issues.append('INVALID_QUESTION_PROBE')
                continue
    reviewers = tuple(r.reviewer for r in reviews if type(r) is Review)
    # Count distinct normalized reviewer identities, not the number of reviews.
    reviewer_ids = {x.strip().casefold() for x in reviewers if isinstance(x, str)}
    if len(reviewer_ids) < 2:
        issues.append('SECOND_SOURCE_REVIEW_REQUIRED')
    if frames and any(f != frames[0] for f in frames[1:]):
        issues.append('INTERPRETATIONS_NOT_RECONCILED')
    unique_gaps = tuple(dict.fromkeys(gaps))
    # Only the set of blocking routes matters for action selection.
    blocking_routes = {g.route for g in unique_gaps if g.route != 'CONTINUE'}
    # First satisfied condition wins: RECOVER > ASK > REVIEW > CONTINUE.
    action_priority = (
        ('RECOVER', 'RECOVER' in blocking_routes),
        ('ASK', bool(blocking_routes)),
        ('REVIEW', bool(issues)),
        ('CONTINUE', True),
    )
    next_action = next(action for action, condition in action_priority if condition)
    return {'status': 'READY_RELATIVE' if next_action == 'CONTINUE' else 'OPEN', 'basis': basis,
            'next_action': next_action, 'issues': tuple(dict.fromkeys(issues)), 'gaps': unique_gaps,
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
    required = {k for k, v in admission['claims'].items() if v[0] in {'OUTCOME', 'CONSTRAINT'}}
    states = {k: set() for k in required}
    invalid = []
    for w in witnesses:
        if (type(w) is not OutcomeWitness or w.obligation not in required or w.basis != admission['basis']
                or not isinstance(w.reviewer, str) or not w.reviewer.strip() or w.reviewer.strip().casefold() == producer.strip().casefold()
                or w.artifact_basis != artifact_basis or w.status not in {'PASS', 'FAIL', 'OPEN'} or not w.spans or not all(valid_span(s, inventory) for s in w.spans)):
            invalid.append(w); continue
        states[w.obligation].add(w.status)
    # P = {o in R : witness_states(o) = {PASS}}. Closure requires P = R,
    # not merely a PASS somewhere, and R must be nonempty.
    passed_obligations = {obligation for obligation, witness_states in states.items()
                          if witness_states == {'PASS'}}
    passed = (admission['status'] == 'READY_RELATIVE'
              and bool(artifacts)
              and bool(required)
              and not invalid
              and passed_obligations == required)
    return {'status': 'PASS_RELATIVE' if passed else 'OPEN', 'basis': admission['basis'], 'artifact_basis': artifact_basis,
            'states': {k: tuple(sorted(v)) for k, v in states.items()}, 'invalid': tuple(invalid), 'witnesses': witnesses}

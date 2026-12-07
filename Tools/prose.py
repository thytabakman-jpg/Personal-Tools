"""Prose: bounded reader-facing acceptance, not rewriting or truth certification."""

def assess(text, *, forbidden=(), ordered=(), semantic_evidence=()):
    if not isinstance(text,str) or not text.strip(): raise ValueError('prose required')
    if isinstance(forbidden,(str,bytes)) or isinstance(ordered,(str,bytes)):
        raise ValueError('invalid constraint inventory')
    forbidden,ordered=tuple(forbidden),tuple(ordered)
    if any(not isinstance(s,str) or not s for s in forbidden+ordered): raise ValueError('invalid constraint')
    violations=[]
    for s in forbidden:
        if s.casefold() in text.casefold(): violations.append(('FORBIDDEN',s))
    start=0
    for s in ordered:
        i=text.find(s,start)
        if i<0: violations.append(('ANCHOR',s))
        else: start=i+len(s)
    gates=('meaning','claim_strength','no_inflation')
    evidence={g:[] for g in gates}
    for gate,status,source in semantic_evidence:
        if not isinstance(gate,str) or gate not in evidence or not isinstance(status,str) or status not in {'PASS','FAIL','OPEN'} or not isinstance(source,str) or not source.strip(): raise ValueError('invalid evidence')
        evidence[gate].append(status)
    missing=tuple(g for g,v in evidence.items() if 'PASS' not in v or 'OPEN' in v)
    failed=tuple(g for g,v in evidence.items() if 'FAIL' in v)
    return {'status':'FAIL' if violations or failed else 'OPEN' if missing else 'PASS_RELATIVE','violations':tuple(violations),'failed':failed,'open':missing}


from fractions import Fraction
from collections.abc import Mapping
import re


def coverage(items):
    """Finite declared (id, positive rational weight, state) inventory."""
    seen = set()
    total = known = possible = Fraction(0)
    rows = []
    for key, weight, state in items:
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError('invalid or duplicate item identity')
        if type(weight) not in (int, Fraction) or weight <= 0:
            raise ValueError('weight must be a positive exact rational')
        if state not in ('CORRECT', 'INCORRECT', 'OPEN'):
            raise ValueError('invalid coverage state')
        seen.add(key)
        rows.append((key, weight, state))
        total += weight
        if state == 'CORRECT':
            known += weight
        if state != 'INCORRECT':
            possible += weight
    if not total:
        return {'status': 'OPEN', 'coverage': None, 'loss': None, 'items': ()}
    return {'status': 'OPEN' if known != possible else 'RESOLVED_RELATIVE',
            'coverage': (known / total, possible / total),
            'loss': (1 - possible / total, 1 - known / total), 'items': tuple(rows)}


def compare(left, right, *, left_status, right_status, criteria):
    """Conservative comparison on one caller-frozen, higher-is-better frame.

    Values are exact rational closed intervals or None; no fabricated scores.
    Caller supplies qualified assessment statuses and comparable scales.
    """
    if isinstance(criteria, (str, bytes)):
        raise ValueError('criteria must be a collection')
    criteria = tuple(criteria)
    if not criteria or any(not isinstance(k, str) or not k.strip() for k in criteria) or len(set(criteria)) != len(criteria):
        raise ValueError('invalid criteria')
    if any(s not in ('PASS_RELATIVE', 'OPEN', 'FAIL') for s in (left_status, right_status)):
        raise ValueError('invalid eligibility status')
    for values in (left, right):
        if not isinstance(values, Mapping) or set(values) != set(criteria):
            raise ValueError('criteria mismatch')
        for value in values.values():
            if value is None:
                continue
            if not isinstance(value, (tuple, list)) or len(value) != 2 or any(type(x) not in (int, Fraction) for x in value) or value[0] > value[1]:
                raise ValueError('invalid exact interval')
    if 'FAIL' in (left_status, right_status):
        return {'status': 'INELIGIBLE', 'relations': ()}
    if 'OPEN' in (left_status, right_status):
        return {'status': 'OPEN', 'relations': ()}
    relations = []
    for key in criteria:
        a, b = left[key], right[key]
        if a is None or b is None:
            relation = 'OPEN'
        elif a[0] == a[1] == b[0] == b[1]:
            relation = 'EQUAL'
        elif a[0] > b[1]:
            relation = 'GREATER'
        elif b[0] > a[1]:
            relation = 'LESS'
        elif a[0] == b[1]:
            relation = 'AT_LEAST'
        elif b[0] == a[1]:
            relation = 'AT_MOST'
        else:
            relation = 'OPEN'
        relations.append((key, relation))
    states = {r for _, r in relations}
    if 'OPEN' in states:
        status = 'OPEN'
    elif states <= {'EQUAL'}:
        status = 'EQUIVALENT_ON_DECLARED_CRITERIA'
    elif states <= {'EQUAL', 'GREATER', 'AT_LEAST'} and 'GREATER' in states:
        status = 'DOMINATES'
    elif states <= {'EQUAL', 'LESS', 'AT_MOST'} and 'LESS' in states:
        status = 'DOMINATED'
    elif {'GREATER', 'LESS'} <= states:
        status = 'TRADE_OFF'
    else:
        status = 'OPEN'
    return {'status': status, 'relations': tuple(relations)}


def profile_checks(text, *, rules, allowed_negative_spans=()):
    """Opt-in bounded historical diagnostics, not semantic certification."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError('prose required')
    if isinstance(rules, (str, bytes)) or isinstance(allowed_negative_spans, (str, bytes)):
        raise ValueError('invalid profile inventory')
    rules, exceptions = tuple(rules), tuple(allowed_negative_spans)
    supported = {'AFFIRMATIVE_FIRST', 'NUMERIC_YEAR_DATES_ONLY', 'QUESTION_TERMINATES_PARAGRAPH', 'PLAIN_LANGUAGE', 'READER_LOAD'}
    if any(not isinstance(r, str) or r not in supported for r in rules):
        raise ValueError('unsupported rule')
    if any(not isinstance(s, str) or not s.strip() for s in exceptions):
        raise ValueError('invalid exception')
    findings = []
    for match in re.finditer(r'\S[^\n]*(?:\n(?!\s*\n)[^\n]*)*', text):
        p = match.group().strip()
        if 'AFFIRMATIVE_FIRST' in rules:
            first = re.split(r'[.!?](?=\s|$)', p, maxsplit=1)[0]
            neg = re.search(r"\b(?:not|never|no|cannot|without|\w+n['’]t)\b", first, re.I)
            if neg:
                prefix = first[:neg.start()]
                affirmative = re.search(r"\b(?:can|has|have|had|is|are|was|were|provides?|shows?|supports?|establishes?|includes?|allows?|creates?|gives?|makes?|states?|explains?|means?|requires?)\b", prefix, re.I)
                # An auxiliary directly preceding negation is not an affirmative assertion.
                direct_aux = re.search(r"\b(?:can|has|have|had|is|are|was|were)\s*$", prefix, re.I)
                excepted = any(m.start() <= neg.start() and m.end() >= neg.end()
                               for s in exceptions for m in re.finditer(re.escape(s), first))
                if (not affirmative or direct_aux) and not excepted:
                    findings.append(('AFFIRMATIVE_FIRST', match.start(), first))
        if 'QUESTION_TERMINATES_PARAGRAPH' in rules and '?' in p and (p.count('?') != 1 or not p.rstrip('"\'”’)]}*').endswith('?')):
            findings.append(('QUESTION_TERMINATES_PARAGRAPH', match.start(), p))
        if 'NUMERIC_YEAR_DATES_ONLY' in rules:
            for m in re.finditer(r'\b(?:\d{1,2}(?:st|nd|rd|th)|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth|thirteenth|fourteenth|fifteenth|sixteenth|seventeenth|eighteenth|nineteenth|twentieth|twenty[- ]first)\s*[- ]?centur(?:y|ies)\b', p, re.I):
                findings.append(('NUMERIC_YEAR_DATES_ONLY', match.start()+m.start(), m.group()))
    return {'status': 'REVIEW_REQUIRED' if findings else 'OPEN', 'findings': tuple(findings),
            'open': tuple(dict.fromkeys(rules))}

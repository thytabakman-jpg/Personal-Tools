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
    lower_coverage, upper_coverage = known / total, possible / total
    return {'status': 'OPEN' if known != possible else 'RESOLVED_RELATIVE',
            'coverage': (lower_coverage, upper_coverage),
            'loss': (1 - upper_coverage, 1 - lower_coverage), 'items': tuple(rows)}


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



from hashlib import sha256
from statistics import mean, median, pstdev
from types import MappingProxyType


_AUTHOR_VOICE_PROFILES = MappingProxyType({
    "ACADEMIC": MappingProxyType({
        "explicit_preferences": (
            "Lead with the substantive claim; place necessary qualifications after it.",
            "Avoid formulaic negative-first contrasts such as 'not X, but Y'; retain negation when it carries a necessary logical distinction.",
            "Develop a central question or conceptual tension rather than mechanically reciting assignment prompts; preserve every actual assignment requirement.",
            "Use varied sentence lengths and connected idea progression rather than repetitive clipped sentences.",
            "Use direct, clear, accessible and intellectually precise language.",
            "Use Canadian English spelling.",
            "Avoid unnecessary colons and em/en dashes.",
            "Keep claims proportionate to evidence; distinguish findings, inferences, hypotheses and unresolved questions.",
            "Use analogies and comparisons only when they advance the central argument.",
            "Use first-person positioning when the task calls for a personal view; do not force it into every paragraph.",
        ),
        "observed_tendencies": (
            "Interrogate definitions and assumptions before accepting a problem's framing.",
            "Develop arguments through distinctions, implications, examples and counterexamples.",
            "Use questions to open or advance a line of reasoning.",
            "Prefer a clear intellectual angle over an answer-key sequence.",
            "Use occasional dry irony or self-aware humour where the context permits.",
        ),
        "sample_basis": (
            "User-authored dictated or transcribed philosophical, academic and reflective passages from 2024-2026.",
            "One user-authored professional email sample.",
            "Explicit user corrections about academic structure, sentence flow, affirmative-first ordering and punctuation.",
        ),
        "sample_exclusions": (
            "Assistant-generated drafts, except where the user explicitly approved the exact wording as representative.",
            "Peer posts, quoted passages, source text and other people's writing.",
            "Speech fillers, transcription errors, repetitions and false starts as evidence of written academic style.",
            "Assignment-specific requirements treated as universal authorial traits.",
        ),
        "review_signals": (
            "Negative-first contrast",
            "Colon use",
            "Em/en dash use",
            "American spelling candidates",
            "Sentence and paragraph length distribution",
        ),
    }),
    "CONVERSATIONAL": MappingProxyType({
        "explicit_preferences": (
            "Keep the language natural, direct and responsive.",
            "Use questions and conversational transitions when they help the exchange progress.",
            "Allow contractions and informal phrasing where they fit the situation.",
            "Preserve intentional emphasis, humour and self-correction when they carry meaning.",
        ),
        "observed_tendencies": (
            "Explore a question by testing its assumptions and asking successive clarifying questions.",
            "Use concrete examples to make abstract distinctions easier to examine.",
            "Move between short emphatic statements and longer explanatory thoughts.",
        ),
        "sample_basis": (
            "User-authored conversational and dictated passages from prior discussions.",
            "Explicit corrections to assistant responses.",
        ),
        "sample_exclusions": (
            "Automatic-speech-recognition errors treated as deliberate wording.",
            "Conversational disfluency transferred into edited academic or professional prose.",
            "Assistant-generated replies treated as user-authored samples.",
            "Peer posts, quoted passages, source text and other people's writing.",
        ),
        "review_signals": (
            "Natural conversational rhythm",
            "Question-led progression",
            "Over-polishing that removes intentional personality",
        ),
    }),
    "EMAIL": MappingProxyType({
        "explicit_preferences": (
            "Use courteous, direct and natural language.",
            "State the request or question clearly.",
            "Keep warmth without unnecessary formality or padding.",
            "Use Canadian English spelling.",
        ),
        "observed_tendencies": (
            "Prefer a straightforward opening and a clear practical request.",
            "Use a conversational rather than ceremonial tone.",
        ),
        "sample_basis": (
            "One user-authored professional email sample, supplemented by explicit communication preferences.",
        ),
        "sample_exclusions": (
            "Assistant-generated email drafts not explicitly approved as representative.",
            "Quoted text and other people's writing.",
            "Typos in a single sample treated as stable stylistic preferences.",
        ),
        "review_signals": (
            "Request clarity",
            "Courtesy and naturalness",
            "Unnecessary formality",
            "American spelling candidates",
        ),
    }),
})


_VOICE_GATES = (
    "voice_fidelity",
    "idea_progression",
    "register_fit",
    "claim_precision",
    "audience_fit",
)

_AMERICAN_SPELLING_PATTERNS = (
    ("behavior", re.compile(r"\bbehavior(?:al|ally)?\b", re.I)),
    ("counseling", re.compile(r"\bcounsel(?:ing|or|ors)\b", re.I)),
    ("color", re.compile(r"\bcolor(?:ed|ing|s)?\b", re.I)),
    ("center", re.compile(r"\bcenter(?:ed|ing|s)?\b", re.I)),
    ("analyze", re.compile(r"\banaly[sz](?:e|ed|es|ing|ation)\b", re.I)),
    ("defense", re.compile(r"\bdefense(?:s)?\b", re.I)),
    ("labor", re.compile(r"\blabor(?:ed|ing|s)?\b", re.I)),
    ("traveled", re.compile(r"\btravel(?:ed|ing)\b", re.I)),
    ("modeling", re.compile(r"\bmodeling\b", re.I)),
    ("labeled", re.compile(r"\blabeled\b", re.I)),
)

_NEGATIVE_SENTENCE_OPEN = re.compile(
    r"^\s*(?:not|never|no|without|cannot|can't|doesn't|don't|isn't|aren't|"
    r"wasn't|weren't|hasn't|haven't|hadn't|won't|wouldn't|couldn't)\b",
    re.I,
)
_NEGATIVE_CONTRAST = re.compile(
    r"\bnot\b[^.!?\n]{1,160}\bbut\b",
    re.I,
)
_WORD_PATTERN = re.compile(r"\b[\w]+(?:[’'][\w]+)?\b", re.UNICODE)


def voice_profile(genre="ACADEMIC"):
    """Return a copy of the declared, genre-specific authorial profile."""
    if not isinstance(genre, str):
        raise ValueError("genre must be text")
    key = genre.strip().upper()
    if key not in _AUTHOR_VOICE_PROFILES:
        raise ValueError("unknown voice genre")
    return {
        "profile_id": "USER_AUTHORIAL_VOICE",
        "profile_version": "1.1",
        "profile_status": "PROVISIONAL",
        "genre": key,
        **{name: tuple(values) for name, values in _AUTHOR_VOICE_PROFILES[key].items()},
    }


def voice_diagnostics(text, *, genre="ACADEMIC"):
    """Return descriptive style signals, never a style score or authorship verdict."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("prose required")
    profile = voice_profile(genre)
    value = text.strip()
    sentence_parts = tuple(
        part.strip() for part in re.split(r"(?<=[.!?])\s+", value) if part.strip()
    )
    if not sentence_parts:
        sentence_parts = (value,)
    sentence_lengths = tuple(len(_WORD_PATTERN.findall(part)) for part in sentence_parts)
    paragraphs = tuple(
        part.strip() for part in re.split(r"\n\s*\n+", value) if part.strip()
    )
    paragraph_lengths = tuple(len(_WORD_PATTERN.findall(part)) for part in paragraphs)

    signals = []
    for match in _NEGATIVE_CONTRAST.finditer(value):
        signals.append(("NEGATIVE_FIRST_CONTRAST_REVIEW", match.start(), match.group(0)))
    offset = 0
    for sentence in sentence_parts:
        match = _NEGATIVE_SENTENCE_OPEN.search(sentence)
        if match:
            signals.append(("NEGATIVE_SENTENCE_OPENING_REVIEW", offset, sentence[:220]))
        offset += len(sentence) + 1
    for match in re.finditer(":", value):
        signals.append(("COLON_REVIEW", match.start(), value[max(0, match.start()-60):match.start()+61]))
    for match in re.finditer(r"[—–]", value):
        signals.append(("DASH_REVIEW", match.start(), match.group(0)))
    spelling = []
    for canonical, pattern in _AMERICAN_SPELLING_PATTERNS:
        for match in pattern.finditer(value):
            spelling.append((canonical, match.group(0), match.start(), match.end()))

    connectors = (
        "although", "because", "consequently", "however", "therefore",
        "whereas", "yet", "nevertheless",
    )
    connector_counts = {
        term: len(re.findall(r"\b" + re.escape(term) + r"\b", value, re.I))
        for term in connectors
    }
    return {
        "status": "DESCRIPTIVE_ONLY",
        "profile_id": profile["profile_id"],
        "profile_version": profile["profile_version"],
        "profile_status": profile["profile_status"],
        "genre": profile["genre"],
        "candidate_sha256": sha256(text.encode("utf-8")).hexdigest(),
        "sentence_word_counts": sentence_lengths,
        "sentence_length_summary": {
            "count": len(sentence_lengths),
            "minimum": min(sentence_lengths),
            "median": median(sentence_lengths),
            "maximum": max(sentence_lengths),
            "mean": round(mean(sentence_lengths), 2),
            "population_sd": round(pstdev(sentence_lengths), 2),
        },
        "paragraph_word_counts": paragraph_lengths,
        "counts": {
            "colons": value.count(":"),
            "em_dashes": value.count("—"),
            "en_dashes": value.count("–"),
            "questions": value.count("?"),
            "first_person": len(re.findall(r"\b(?:I|me|my|mine|we|us|our|ours)\b", value, re.I)),
        },
        "connective_marker_counts": connector_counts,
        "american_spelling_candidates": tuple(spelling),
        "review_signals": tuple(sorted(signals, key=lambda row: row[1])),
        "interpretation": (
            "Descriptive indicators only. Review flagged spans in context. "
            "No automatic rewriting, semantic judgement, author identification or similarity score."
        ),
    }


def assess_voice(text, *, genre="ACADEMIC", semantic_evidence=()):
    """Assess a candidate against a versioned voice profile using attributed evidence.

    Evidence rows are (gate, status, source, candidate_sha256, profile_version).
    PASS_RELATIVE requires a PASS for every gate and no OPEN evidence.
    """
    diagnostics = voice_diagnostics(text, genre=genre)
    if isinstance(semantic_evidence, (str, bytes)):
        raise ValueError("invalid voice evidence inventory")
    evidence = {gate: [] for gate in _VOICE_GATES}
    retained = []
    for row in semantic_evidence:
        if not isinstance(row, (tuple, list)) or len(row) != 5:
            raise ValueError("invalid voice evidence row")
        gate, status, source, candidate_hash, profile_version = row
        if not isinstance(gate, str) or gate not in evidence:
            raise ValueError("unknown voice evidence gate")
        if not isinstance(status, str) or status not in {"PASS", "FAIL", "OPEN"}:
            raise ValueError("invalid voice evidence status")
        if not isinstance(source, str) or not source.strip():
            raise ValueError("voice evidence source required")
        if candidate_hash != diagnostics["candidate_sha256"]:
            raise ValueError("voice evidence candidate hash mismatch")
        if profile_version != diagnostics["profile_version"]:
            raise ValueError("voice evidence profile version mismatch")
        evidence[gate].append(status)
        retained.append((gate, status, source, candidate_hash, profile_version))
    missing = tuple(
        gate for gate, states in evidence.items()
        if "PASS" not in states or "OPEN" in states
    )
    failed = tuple(gate for gate, states in evidence.items() if "FAIL" in states)
    status = "FAIL" if failed else "OPEN" if missing else "PASS_RELATIVE"
    return {
        "status": status,
        "profile_id": diagnostics["profile_id"],
        "profile_version": diagnostics["profile_version"],
        "profile_status": "PROVISIONAL",
        "genre": diagnostics["genre"],
        "candidate_sha256": diagnostics["candidate_sha256"],
        "failed": failed,
        "open": missing,
        "evidence": tuple(retained),
        "diagnostics": diagnostics,
    }


def discover_load_bearing_words(text, *, max_words=3):
    """Enumerate contiguous lexical candidates, not semantic findings."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError('text required')
    if type(max_words) is not int or max_words < 1:
        raise ValueError('positive max_words required')
    tokens = tuple(_WORD_PATTERN.finditer(text))
    spans = []
    for i, token in enumerate(tokens):
        for j in range(i, min(i + max_words, len(tokens))):
            if j > i and not text[tokens[j-1].end():tokens[j].start()].isspace():
                break
            a, b = token.start(), tokens[j].end()
            spans.append((f'{a}:{b}', a, b))
    return {'status': 'OPEN', 'text_sha256': sha256(text.encode()).hexdigest(),
            'occurrences': tuple(spans), 'token_count': len(tokens),
            'max_words': max_words, 'coverage': 'LEXICAL_ONLY'}


def audit_load_bearing_words(text, *, frame, occurrences, evidence=(), coverage_source=None):
    """Assess declared occurrences with attributed text- and frame-bound evidence.

    Occurrence rows: (id, start, end). Evidence rows: (id, role, binding,
    support, sense, artifact, source, text_sha256, frame).
    A coverage source is an external assertion, not an exhaustive extractor.
    """
    def nonblank(value):
        return isinstance(value, str) and bool(value.strip())
    if not nonblank(text) or not nonblank(frame):
        raise ValueError('text and frame required')
    if coverage_source is not None and not nonblank(coverage_source):
        raise ValueError('invalid coverage source')
    digest = sha256(text.encode()).hexdigest()
    if isinstance(occurrences, (str, bytes)) or isinstance(evidence, (str, bytes)):
        raise ValueError('invalid inventory')
    spans, seen, reports = {}, set(), {}
    for row in occurrences:
        if not isinstance(row, (tuple, list)) or len(row) != 3:
            raise ValueError('invalid occurrence')
        key, a, b = row
        if (not nonblank(key) or key in spans or type(a) is not int or type(b) is not int
                or not 0 <= a < b <= len(text) or not text[a:b].strip() or (a, b) in seen):
            raise ValueError('invalid or duplicate occurrence')
        spans[key] = (a, b)
        seen.add((a, b))
        reports[key] = []
    for row in evidence:
        if not isinstance(row, (tuple, list)) or len(row) != 9:
            raise ValueError('invalid evidence row')
        key, role, binding, support, sense, artifact, source, candidate_hash, basis = row
        if (not nonblank(key) or key not in spans or not nonblank(source)
                or candidate_hash != digest or basis != frame
                or role not in ('BEARING', 'NON_BEARING', 'OPEN')
                or binding not in ('BOUND', 'AMBIGUOUS', 'OPEN')
                or support not in ('EXACT', 'PARTIAL', 'KNOWN_OPEN', 'ABSENT', 'OPEN')
                or (sense is not None and not nonblank(sense))
                or (artifact is not None and not nonblank(artifact))):
            raise ValueError('invalid or stale evidence')
        if binding == 'BOUND' and not nonblank(sense):
            raise ValueError('bound sense requires identity')
        if support in ('EXACT', 'PARTIAL', 'KNOWN_OPEN') and not nonblank(artifact):
            raise ValueError('represented support requires locator')
        reports[key].append(tuple(row))
    findings = []
    for key, (a, b) in spans.items():
        rows = reports[key]
        claims = {r[1:5] for r in rows}
        if len(claims) != 1:
            status = 'CONFLICTING_EVIDENCE' if claims else 'OPEN'
        else:
            role, binding, support, sense = next(iter(claims))
            if role == 'NON_BEARING':
                status = 'NON_BEARING_RELATIVE'
            elif role == 'OPEN':
                status = 'OPEN'
            elif support == 'KNOWN_OPEN':
                status = 'KNOWN_UNRESOLVED'
            elif support == 'ABSENT':
                status = 'UNREPRESENTED'
            elif binding == 'AMBIGUOUS' and support in ('EXACT', 'PARTIAL'):
                status = 'OVERLOADED'
            elif support == 'PARTIAL':
                status = 'PARTIAL'
            elif binding == 'BOUND' and support == 'EXACT':
                status = 'EXACT_RELATIVE'
            else:
                status = 'OPEN'
        findings.append({'id': key, 'span': (a, b), 'text': text[a:b],
                         'status': status, 'evidence': tuple(rows)})
    residuals = tuple(r['id'] for r in findings
                      if r['status'] not in ('EXACT_RELATIVE', 'NON_BEARING_RELATIVE'))
    return {'status': 'OPEN' if residuals or not findings or not coverage_source else 'PASS_RELATIVE',
            'frame': frame, 'text_sha256': digest, 'coverage_source': coverage_source,
            'findings': tuple(findings), 'residuals': residuals}


def audit_sense_links(text, *, frame, occurrences, evidence=(), links=(), coverage_source=None):
    """Assess explicitly declared semantic identity dependencies, not inferred arguments.

    Link rows are (id, left_occurrence, right_occurrence, relation, source).
    SAME_REQUIRED links test identical bound senses. DISTINCT_ALLOWED permits
    a difference; it does not certify that the associated inference is valid.
    """
    audit = audit_load_bearing_words(text, frame=frame, occurrences=occurrences,
                                     evidence=evidence, coverage_source=coverage_source)
    findings = {row['id']: row for row in audit['findings']}
    if isinstance(links, (str, bytes)):
        raise ValueError('invalid link inventory')
    seen, results = set(), []
    for row in links:
        if not isinstance(row, (list, tuple)) or len(row) != 5:
            raise ValueError('invalid link row')
        key, left, right, relation, source = row
        if (not all(isinstance(x, str) and x.strip() for x in row) or key in seen
                or left == right or left not in findings or right not in findings
                or relation not in ('SAME_REQUIRED', 'DISTINCT_ALLOWED')):
            raise ValueError('invalid or duplicate link')
        seen.add(key)
        a, b = findings[left], findings[right]
        if a['status'] != 'EXACT_RELATIVE' or b['status'] != 'EXACT_RELATIVE':
            status, senses = 'OPEN', None
        else:
            senses = (a['evidence'][0][4], b['evidence'][0][4])
            status = ('FAIL_RELATIVE' if relation == 'SAME_REQUIRED' and senses[0] != senses[1]
                      else 'PASS_RELATIVE')
        results.append({'id': key, 'left': left, 'right': right, 'relation': relation,
                        'source': source, 'senses': senses, 'status': status})
    statuses = {r['status'] for r in results}
    status = ('FAIL_RELATIVE' if 'FAIL_RELATIVE' in statuses else 'OPEN'
              if not results or 'OPEN' in statuses or audit['status'] != 'PASS_RELATIVE'
              else 'PASS_RELATIVE')
    return {'status': status, 'occurrence_audit': audit, 'links': tuple(results),
            'failed': tuple(r['id'] for r in results if r['status'] == 'FAIL_RELATIVE'),
            'open': tuple(r['id'] for r in results if r['status'] == 'OPEN')}

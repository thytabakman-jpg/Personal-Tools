# Executable responsibility map (logical sections; source order may differ):
# 1. Identity: module docstring and governing specification
# 2. Imports: standard library Mapping, dataclasses and hashlib
# 3. Configuration: explicit requirements and protections
# 4. Types: text patches, text candidates, predicate mappings and result records
# 5. Admission: _checks and run_repair input validation
# 6. Primitives: _evaluate tri-state predicate execution
# 7. Algorithms: defect, regression, protection and gain comparison
# 8. Orchestration: run_repair
# 9. Result: baseline checks, candidate assessments and scoped dispositions
# 10. Public interfaces: make_text_patch, rehydrate_text_patch, run_repair

"""Bounded candidate repair evaluation; see Repair Specification §§3–8.

Checks execute on immutable text. The host owns their semantics and coverage,
proposes candidates and authorizes any external mutation. No automatic edits.
"""
from collections.abc import Mapping
from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class TextEdit:
    start: int
    old: str
    new: str


@dataclass(frozen=True)
class TextPatch:
    before_sha256: str
    after_sha256: str
    edits: tuple[TextEdit, ...]


def _text_digest(text):
    if type(text) is not str:
        raise ValueError("REPAIR_PATCH_TEXT_REQUIRED")
    return sha256(text.encode("utf-8")).hexdigest()


def _edits(edits):
    rows = tuple(edits)
    if not rows or any(
        type(edit) is not TextEdit or type(edit.start) is not int or edit.start < 0
        or type(edit.old) is not str or type(edit.new) is not str or edit.old == edit.new
        for edit in rows
    ):
        raise ValueError("REPAIR_PATCH_INVALID_EDITS")
    return tuple(sorted(rows, key=lambda edit: edit.start))


def _apply_text_edits(original, edits):
    before_cursor = 0
    cumulative_displacement = 0
    pieces, inverse = [], []
    for edit in edits:
        end = edit.start + len(edit.old)
        if end > len(original) or original[edit.start:end] != edit.old:
            raise ValueError("REPAIR_PATCH_SOURCE_SPAN_MISMATCH")
        # A nonempty unchanged gap between edits preserves an unambiguous
        # order when several old or new segments have zero length.
        if inverse and edit.start <= before_cursor:
            raise ValueError("REPAIR_PATCH_SPANS_NOT_SEPARATED")
        unchanged = original[before_cursor:edit.start]
        pieces.extend((unchanged, edit.new))
        # The target coordinate equals the source coordinate plus all prior length changes.
        target_start = edit.start + cumulative_displacement
        inverse.append(TextEdit(target_start, edit.new, edit.old))
        cumulative_displacement += len(edit.new) - len(edit.old)
        before_cursor = end
    pieces.append(original[before_cursor:])
    return "".join(pieces), tuple(inverse)


def make_text_patch(original, edits):
    """Freeze proposed exact edits against a Unicode text snapshot."""
    before = _text_digest(original)
    admitted = _edits(edits)
    candidate, _ = _apply_text_edits(original, admitted)
    return TextPatch(before, _text_digest(candidate), admitted)


def rehydrate_text_patch(original, patch):
    """Purely return the exact proposed text and its inverse patch.

    No file write, defect inference, permission or predicate verification is
    implied by successful reconstruction.
    """
    if type(patch) is not TextPatch or type(patch.edits) is not tuple:
        raise ValueError("REPAIR_PATCH_REQUIRED")
    if _text_digest(original) != patch.before_sha256:
        raise ValueError("REPAIR_PATCH_STALE_BASE")
    candidate, inverse = _apply_text_edits(original, _edits(patch.edits))
    if _text_digest(candidate) != patch.after_sha256:
        raise ValueError("REPAIR_PATCH_TARGET_MISMATCH")
    return candidate, TextPatch(patch.after_sha256, patch.before_sha256, inverse)


def _checks(rows):
    if not isinstance(rows, Mapping):
        raise ValueError('CHECK_MAPPING_REQUIRED')
    result = dict(rows)
    if any(not isinstance(k, str) or not k.strip() or not callable(v)
           for k, v in result.items()):
        raise ValueError('INVALID_CHECK')
    return result


def _evaluate(text, checks):
    results = {}
    for key, check in checks.items():
        try:
            value = check(text)
            if value is not True and value is not False and value is not None:
                raise ValueError('EXPECTED_TRUE_FALSE_OR_NONE')
            results[key] = ('PASS' if value is True else 'FAIL' if value is False else 'OPEN', None)
        except Exception as exc:
            results[key] = ('BLOCKED', type(exc).__name__)
    return results


def run_repair(original, candidates, requirements, protections=()):
    """Evaluate supplied text candidates against executed predicate checks.

    requirements: id -> text predicate. protections: subset of requirement IDs
    that must pass on both states. Retain every non-regressing strict gain;
    unknown evidence is never accepted as preservation or defect correction.
    """
    checks = _checks(requirements)
    if not isinstance(original, str) or not checks or not isinstance(candidates, Mapping):
        raise ValueError('INVALID_REPAIR_FRAME')
    candidates = dict(candidates)
    if any(not isinstance(k, str) or not k.strip() or not isinstance(v, str)
           for k, v in candidates.items()):
        raise ValueError('INVALID_CANDIDATE')
    if isinstance(protections, (str, bytes)):
        raise ValueError('INVALID_PROTECTIONS')
    try:
        protection_ids = tuple(protections)
    except TypeError as exc:
        raise ValueError('INVALID_PROTECTIONS') from exc
    if any(not isinstance(key, str) or not key.strip() for key in protection_ids):
        raise ValueError('INVALID_PROTECTIONS')
    protected = frozenset(protection_ids)
    if not protected <= checks.keys():
        raise ValueError('UNKNOWN_PROTECTION')
    before = _evaluate(original, checks)
    defects = tuple(k for k, v in before.items() if v[0] == 'FAIL')
    assessments, accepted = {}, []
    for key, text in candidates.items():
        after = _evaluate(text, checks)
        resolved = tuple(k for k in defects if after[k][0] == 'PASS')
        regressions = tuple(k for k in checks if before[k][0] == 'PASS' and after[k][0] == 'FAIL')
        unknown = tuple(k for k in checks if before[k][0] in ('OPEN', 'BLOCKED')
                        or after[k][0] in ('OPEN', 'BLOCKED'))
        protection_failures = tuple(k for k in checks if k in protected and
                                    'FAIL' in (before[k][0], after[k][0]))
        if regressions or protection_failures:
            status = 'REJECTED'
        elif unknown:
            status = 'OPEN'
        elif resolved:
            status = 'VERIFIED_GAIN_IN_FRAME'
            accepted.append(key)
        else:
            status = 'NO_GAIN'
        assessments[key] = {'status': status, 'checks': after, 'resolved': resolved,
                            'regressions': regressions, 'unknown': unknown,
                            'protection_failures': protection_failures}
    if accepted:
        status = 'VERIFIED_GAIN_IN_FRAME'
    elif all(v[0] == 'PASS' for v in before.values()):
        status = 'NO_DEFECT_IN_FRAME'
    else:
        status = 'OPEN'
    return {'status': status, 'original': original, 'before': before, 'defects': defects,
            'accepted': tuple(accepted), 'proposals': candidates, 'assessments': assessments,
            'global_status': 'OPEN'}


def compare_generators(original, candidates, contexts, checks, *, protections=()):
    """Run actual supplied generators over the same finite contexts; retain bounded gains."""
    if not callable(original) or not isinstance(candidates,Mapping) or not candidates or any(not callable(v) for v in candidates.values()):
        raise ValueError('INVALID_GENERATOR')
    if not isinstance(contexts,Mapping) or not contexts:
        raise ValueError('CONTEXTS_REQUIRED')
    checks = _checks(checks)
    protected = tuple(protections)
    if not set(protected)<=checks.keys():
        raise ValueError('UNKNOWN_PROTECTION')
    def evaluate(generator):
        rows={}
        for key, context in contexts.items():
            try:
                from copy import deepcopy
                output=generator(deepcopy(context))
                rows[key]=_evaluate(output,checks)
            except Exception as exc:
                rows[key]={name:('BLOCKED',type(exc).__name__) for name in checks}
        return rows
    before=evaluate(original)
    results={}
    for name, generator in candidates.items():
        after=evaluate(generator)
        gains=[]; regressions=[]; unknown=[]; failed=[]
        for unit in contexts:
            for check in checks:
                transition = (before[unit][check][0], after[unit][check][0])
                if transition == ('FAIL', 'PASS'): gains.append((unit,check))
                if transition == ('PASS', 'FAIL'): regressions.append((unit,check))
                if not set(transition) <= {'PASS', 'FAIL'}: unknown.append((unit,check))
                if check in protected and transition[1] == 'FAIL': failed.append((unit,check))
        status='REJECTED' if regressions or failed else 'OPEN' if unknown else 'VERIFIED_GAIN_IN_FRAME' if gains else 'NO_GAIN'
        results[name]={'status':status,'gains':gains,'regressions':regressions,'unknown':unknown,'protection_failures':failed,'checks':after}
    return {'baseline':before,'candidates':results,'scope':tuple(contexts)}


def audit_load_bearing_terms(sources, *, terms, sense_claims=()):
    """Index exact term occurrences and flag admitted sense shifts in one chain.

    A lexical match is a candidate, not a proof of load-bearing status or fallacy.
    Sense claims are host-supplied, exact occurrence IDs, chain IDs, sense IDs and
    evidence strings. Different chains do not establish equivocation. A shared
    chain with distinct senses warrants review, not a semantic verdict.
    """
    import re
    if not isinstance(sources, Mapping) or not sources or any(type(k) is not str or not k.strip() or type(v) is not str for k,v in sources.items()):
        raise ValueError('INVALID_TERM_AUDIT_SOURCES')
    if isinstance(terms, (str, bytes)):
        raise ValueError('INVALID_TERM_INVENTORY')
    words = tuple(terms)
    if not words or any(type(w) is not str or not w.strip() or w != w.strip() for w in words) or len({w.casefold() for w in words}) != len(words):
        raise ValueError('INVALID_TERM_INVENTORY')
    rx = re.compile(r'(?<!\w)(?:' + '|'.join(re.escape(w) for w in sorted(words,key=len,reverse=True)) + r')(?!\w)', re.IGNORECASE)
    occurrences = []
    counts = {}
    for path, text in sorted(sources.items()):
        count = 0
        for line_no, line in enumerate(text.splitlines(), 1):
            for match in rx.finditer(line):
                word = match.group().casefold()
                identity = (path, line_no, match.start()+1, word)
                occurrences.append({'id':identity,'term':word,'source':path,'line':line_no,'column':match.start()+1,'context':line})
                count += 1
        counts[path] = count
    known = {row['id'] for row in occurrences}
    annotations = {}
    grouped = {}
    for claim in sense_claims:
        if not isinstance(claim, Mapping) or set(claim) != {'occurrence','chain','sense','evidence'}:
            raise ValueError('INVALID_SENSE_CLAIM')
        occurrence = claim['occurrence']
        if not isinstance(occurrence, (tuple,list)) or len(occurrence) != 4 or any(not isinstance(x,(str,int)) for x in occurrence):
            raise ValueError('INVALID_OCCURRENCE_ID')
        identity = tuple(occurrence)
        if identity not in known or any(type(claim[k]) is not str or not claim[k].strip() for k in ('chain','sense','evidence')):
            raise ValueError('UNMATCHED_OR_UNGROUNDED_SENSE_CLAIM')
        key = (identity, claim['chain'])
        annotations.setdefault(key, set()).add(claim['sense'])
        grouped.setdefault((identity[3],claim['chain']),{}).setdefault(claim['sense'],[]).append({'occurrence':identity,'evidence':claim['evidence']})
    candidates = tuple({'term':term,'chain':chain,'senses':senses,'status':'SENSE_SHIFT_CANDIDATE'}
        for (term,chain),senses in sorted(grouped.items()) if len(senses)>1)
    conflicts = tuple({'occurrence':identity,'chain':chain,'senses':sorted(senses)} for (identity,chain),senses in annotations.items() if len(senses)>1)
    return {'status':'SCANNED_RELATIVE','semantic_status':'OPEN','files_scanned':len(counts),
        'file_counts':counts,'occurrences':tuple(occurrences),'occurrence_count':len(occurrences),
        'annotated_occurrences':len({identity for identity,_ in annotations}),
        'sense_shift_candidates':candidates,'annotation_conflicts':conflicts}

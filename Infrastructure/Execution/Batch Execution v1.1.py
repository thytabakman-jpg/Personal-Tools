"""Private local adapter for Personal Tools v1.64. Run with python -I -B.
From the verified extracted directory, pass one profile and a new absolute
private packet path. Supply a JSON array of argument objects on stdin.
For mixed jobs use profile mixed and rows [profile, arguments]. For retrieval
pass detail, packet path, printed digest and one or more integer call IDs.
No network, remote dispatch, dynamic operation lookup or model calls.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys


def encode(value):
    return json.dumps(value, allow_nan=False, sort_keys=True, separators=(',', ':'))


def execute(session, jobs, *, basis, packet):
    """Host API for pre-authorized read-only callbacks and a fresh session."""
    if session.receipts() or not 1 <= len(jobs) <= min(100, session.remaining):
        raise ValueError('INVALID_BATCH_SIZE_OR_SESSION')
    allowed = {row[0] for row in session.applications()}
    for name, args in jobs:
        if name not in allowed or type(args) is not dict:
            raise ValueError('INVALID_BATCH_JOB')
        encode(args)
    completed = 0
    for name, args in jobs:
        if not session.remaining:
            break
        receipt = session.invoke(name, arguments=args, basis=basis, purpose='Scoped batch')
        completed += 1
        if receipt.status != 'RETURNED':
            break
    return report(session, packet, len(jobs) - completed)


def report(session, packet, skipped=0):
    """Also usable after existing ICC sessions. All evidence stays private."""
    export = session.write_delivery_packet(packet)
    brief = session.brief(max_signals=4, max_chars=96)
    rows = session.receipts()
    states = Counter()
    for row in rows:
        result = row.result
        state = result.get('status') if isinstance(result, dict) else None
        states[state if isinstance(state, str) and len(state) <= 48 else 'UNCLASSIFIED'] += 1
    attention = brief['attention_ids']
    return dict(calls=len(rows), skipped=skipped, errors_or_open=len(attention),
                first_attention=list(attention[:4]), states=states.most_common(6),
                other_states=len(states) - min(6, len(states)),
                signals=[(k, v, len(ids), ids[0]) for k, v, ids in brief['signals']],
                omitted=brief['omitted_signals'], unprojected=len(brief['unprojected_ids']),
                sha256=export['sha256'], semantic_review='OPEN', partial_index=True)


def adaptive(session, data, *, packet):
    """Decide locally among explicitly supplied read-only alternatives."""
    basis = hashlib.sha256(encode(data).encode()).hexdigest()
    done = []
    if type(data) is not list or not 1 <= len(data) <= 100:
        raise ValueError('INVALID_REQUEST_SIZE')

    def call(name, args):
        row = session.invoke(name, arguments=args, basis=basis,
                             purpose=f'Local decision for task {len(done) + 1}')
        return row.result if row.status == 'RETURNED' else None

    for task in data:
        if not session.remaining:
            break
        if type(task) is not dict:
            raise ValueError('EXPECTED_TASK')
        if set(task) == {'decision', 'questions'}:
            result = call('decision', task['decision'])
            if result is None:
                break
            if result['status'] == 'INVARIANT_IN_MODEL':
                done.append(('NO_QUESTION_IN_MODEL', None))
                continue
            if result['status'] != 'MATERIAL_IN_MODEL':
                done.append(('CHECK_EVIDENCE', None))
                continue
            if not session.remaining:
                break
            choice = call('rank', dict(candidates=task['questions']))
            if choice is None:
                break
            if choice['pending'] or len(choice['selected']) != 1:
                done.append(('REVIEW_QUESTIONS', None))
            else:
                done.append(('QUESTION_FOR_REVIEW', choice['selected'][0]))
        elif set(task) == {'comparison', 'checks'}:
            spec, checks = task['comparison'], task['checks']
            if not isinstance(spec.get('continuation_admission'), dict) or not spec.get('protections'):
                raise ValueError('REQUIRE_ADMISSION_AND_PROTECTIONS')
            if type(checks) is not dict:
                raise ValueError('EXPECTED_CHECKS')
            for name, args in checks.values():
                if name not in ('prose', 'voice', 'contrast', 'decision', 'rank') or type(args) is not dict:
                    raise ValueError('INVALID_CHECK')
            result = call('ceiling', spec)
            if result is None:
                break
            if result['unresolved'] or len(result['frontier']) != 1:
                done.append(('REVIEW_ALTERNATIVES' if result['unresolved'] or result['frontier']
                             else 'NO_GAIN_IN_SET', None))
                continue
            key = result['frontier'][0]
            if key not in checks:
                done.append(('MISSING_CHECK', key))
                continue
            if not session.remaining:
                break
            check = call(*checks[key])
            if check is None:
                break
            done.append(('CHECK_' + check['status'], key))
        elif set(task) == {'prose'}:
            result = call('prose', task['prose'])
            if result is None:
                break
            if result['violations'] or result['failed']:
                done.append(('REPAIR_REQUIRED', None))
                continue
            if not session.remaining:
                break
            if call('voice', {'text': task['prose']['text']}) is None:
                break
            done.append(('REVIEW_MEANING' if result['open'] else 'REVIEW_VOICE', None))
        else:
            raise ValueError('UNSUPPORTED_TASK')
    summary = report(session, packet, len(data) - len(done))
    summary['actions'] = dict(Counter(action for action, key in done))
    summary['examples'] = [(i, action, key[:64] if key else None)
                           for i, (action, key) in enumerate(done, 1)
                           if key or action == 'REPAIR_REQUIRED'][:4]
    return summary


def main(profile, path, *detail):
    if not sys.flags.isolated or not sys.dont_write_bytecode:
        raise ValueError('USE_PYTHON_ISOLATED_WITH_NO_BYTECODE')
    root = Path.cwd()
    activation = root / 'Core/activation.py'
    if hashlib.sha256(activation.read_bytes()).hexdigest() != 'a2cd67425fb14eccfad68d9d2c741a8c8b65a316e94f2612352b83d10bd4a328':
        raise ValueError('UNEXPECTED_ACTIVATION')
    import runpy
    runpy.run_path(str(activation))['verify_release'](root,
        expected_commit='7eff8482c6d7ded8d44ee8fe34453287a0a86c0e',
        expected_manifest_sha256='a2c9f8a5e5f1425de56825d307b226fea0e782bab7457159b9246995d664b307')
    sys.path.append(str(root))
    from Core.collaboration import Application, CollaborationSession, read_delivery_packet
    from Tools import prose, pedagogy, question, raise_the_ceiling

    if profile == 'detail':
        digest, *ids = detail
        packet = read_delivery_packet(path, expected_sha256=digest)['packet']
        index = {r['call_id']: r for r in packet['receipts']}
        if not ids:
            raise ValueError('SELECT_RECEIPTS')
        print(encode([index[int(i)] for i in ids]))
        return

    def rank(candidates):
        value = question.select([question.Candidate(**c) for c in candidates])
        if value['worth'] is not None:
            value['worth'] = str(value['worth'])
        return value

    def contrast(a, b, minimum):
        if type(minimum) not in (float, int) or not 1 <= minimum <= 21:
            raise ValueError('INVALID_MINIMUM')
        ratio = pedagogy.contrast_ratio(a, b)
        return dict(status='BELOW' if ratio < minimum else 'MEETS', ratio=ratio)

    def bind(name, family, fn):
        def call(session, **args):
            return fn(**args)
        return Application(name, family, '1.64', 'Scoped read-only computation', call)

    apps = [bind('ceiling', 'Raise the Ceiling', raise_the_ceiling.run_raise_the_ceiling),
            bind('prose', 'Prose', prose.assess),
            bind('voice', 'Prose', prose.voice_diagnostics),
            bind('contrast', 'Pedagogy', contrast),
            bind('rank', 'Question', rank),
            bind('decision', 'Question', question.decision_footprint)]
    if profile == 'document' and not detail:
        import re
        data = [{'prose': {'text': p}} for p in re.split(r'\n[ \t]*\n+', sys.stdin.read()) if p.strip()]
        if len(data) > 50:
            raise ValueError('MAX_50_PARAGRAPHS')
        profile = 'auto'
    else:
        data = json.load(sys.stdin)
    if type(data) is not list or detail:
        raise ValueError('EXPECTED_JOB_ARRAY')
    if profile == 'auto':
        result = adaptive(CollaborationSession(apps), data, packet=path)
        print(encode(result))
        if result['errors_or_open'] or result['skipped']:
            raise SystemExit(2)
        return
    jobs = data if profile == 'mixed' else [[profile, item] for item in data]
    basis = hashlib.sha256(encode(jobs).encode()).hexdigest()
    result = execute(CollaborationSession(apps), jobs, basis=basis, packet=path)
    print(encode(result))
    if result['errors_or_open'] or result['skipped']:
        raise SystemExit(2)


if __name__ == '__main__':
    main(*sys.argv[1:])

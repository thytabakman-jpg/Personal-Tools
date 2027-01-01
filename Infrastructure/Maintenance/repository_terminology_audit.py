"""Read-only host adapter: coordinate native tools over pinned repository text.
Lexical inventory and finite counterfactuals never establish semantic closure.
"""
import argparse
import base64
import hashlib
import json
import lzma
from pathlib import Path
import re
import subprocess
import sys

TERMS = ('complete', 'verified', 'current', 'available', 'full', 'budget',
         'independent', 'automatic', 'native', 'semantic', 'evidence', 'scope',
         'permission', 'authority', 'required', 'minimum', 'maximum', 'all',
         'some', 'open', 'blocked', 'qualified', 'activation', 'equivocation',
         'load bearing', 'proof', 'necessary', 'sufficient', 'relative')
FAMILIES = ('Prose', 'PD', 'Repair', 'Architect', 'Show Me the Math',
            'Multi-Object', 'Observe', 'Currentness', 'Verify', 'Integrity')


def blob(data):
    return hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()


def read_inventory(root, portable):
    if portable:
        m = json.loads((root/'manifest.json').read_text())
        commit = m['source_commit']
        expected = {**m['python_files_git_blob_sha1'], **m['support_files_git_blob_sha1']}
    else:
        def git(*args):
            return subprocess.check_output(['git', '-C', str(root), *args])
        commit = git('rev-parse', 'HEAD').decode().strip()
        expected = {}
        for row in git('ls-tree', '-r', '-z', commit).split(b'\0'):
            if not row:
                continue
            info, name = row.split(b'\t', 1)
            mode, kind, sha = info.decode().split()
            if kind != 'blob' or mode not in ('100644', '100755'):
                raise ValueError('Unsupported tracked entry: '+name.decode())
            expected[name.decode()] = sha
    sources, identities, blocked = {}, {}, {}
    for name, sha in sorted(expected.items()):
        try:
            p = root/name
            if not p.resolve().is_relative_to(root) or p.is_symlink():
                raise ValueError('unsafe path')
            data = p.read_bytes()
            if blob(data) != sha:
                raise ValueError('Git blob mismatch')
            decoded = name.endswith('.xz.b64')
            if decoded:
                d = lzma.LZMADecompressor()
                data = d.decompress(base64.b64decode(b''.join(data.split()), validate=True), max_length=32*1024*1024+1)
                if not d.eof or d.unused_data or len(data)>32*1024*1024:
                    raise ValueError('encoded evidence exceeds bound or has trailing data')
            sources[name] = data.decode('utf-8')
            identities[name] = {'git_blob':sha, 'decoded':decoded, 'text_sha256':hashlib.sha256(data).hexdigest()}
        except (OSError, ValueError, lzma.LZMAError) as exc:
            blocked[name] = str(exc)
    return commit, expected, sources, identities, blocked


def campaign(root, portable=False):
    root = Path(root).resolve()
    sys.path.insert(0, str(root / "Reasoning" if (root / "Reasoning").is_dir() else root))
    from Core.collaboration import Application, CollaborationSession, SupportRequest, collaborative_application
    from ICC.icc import Action, Delta, run_full
    from Tools import prose, pd, repair, architect, show_me_the_math as math, multiobject, observe, currentness, verify, integrity
    commit, expected, sources, identities, blocked = read_inventory(root, portable)
    if len(sources) < len(FAMILIES):
        raise ValueError('Insufficient admitted files')
    # Each file is assigned exactly once; every batch receives ten distinct operations.
    batches = [dict(list(sources.items())[i::len(FAMILIES)]) for i in range(len(FAMILIES))]
    census = {}
    termset = set(TERMS)
    def selected(text, span):
        value = text[span[1]:span[2]].casefold().replace('_', ' ')
        return value in termset or bool(set(value.split()) & termset) and '_' in text[span[1]:span[2]]
    def linguistic(group):
        rows = {}
        for path, text in group.items():
            if not text.strip():
                rows[path] = {'count':0, 'status':'EMPTY_TEXT', 'terms':{}}
                continue
            d = prose.discover_load_bearing_words(text, max_words=2)
            spans = tuple(x for x in d['occurrences'] if selected(text,x))
            a = prose.audit_load_bearing_words(text, frame=commit+':'+path, occurrences=spans)
            terms = {}
            for r in a['findings']:
                terms[r['text'].casefold()] = terms.get(r['text'].casefold(),0)+1
            rows[path] = {'count':len(spans),'status':a['status'],'terms':terms,
                          'occurrences':[[r['span'][0],r['span'][1],r['text'],r['status']] for r in a['findings']]}
        census.update(rows)
        return {'files':len(rows),'candidates':sum(r['count'] for r in rows.values()),'semantic_status':'OPEN'}
    def structural(group):
        return architect.static_source_relationships({p:group.get(p,'') for p in sources})
    def op(family, group):
        paths = tuple(group)
        if family == 'Prose':
            return linguistic(group)
        if family == 'Repair':
            r = repair.audit_load_bearing_terms(group, terms=TERMS)
            return {'counts':r['file_counts'],'status':r['semantic_status']}
        if family == 'PD':
            # Deliberately compare a lossy vocabulary-only representation against
            # a declared triage decision, not an inferred semantic truth function.
            cases = tuple((p, Path(p).suffix, bool(re.search(r'\b(?:verified|complete|current)\b',t,re.I)),
                           bool(re.search(r'\b(?:OPEN|RELATIVE|BLOCKED)\b',t,re.I))) for p,t in group.items())
            r = pd.run_pd_audit(cases, rho=lambda x:(x[2],x[3]), approx=lambda a,b:a==b,
                representations={'file_type':lambda x:(x[1],),'claim_only':lambda x:(x[2],),'claim_and_qualification':lambda x:x[2:]},
                kappa_cases=len, kappa_representations=len)
            v = r['result']; return {'status':r['status'],'cases':v['kappa_A'],'representations':v['kappa_Lambda'],
                'minimal_sensitive':v['minimal_sensitive'],'collapse':v['representation_collapse'],'meaning':'finite triage only'}
        if family == 'Architect':
            s = structural(group)
            return {'references':[x for x in s['references'] if x['source'] in group],
                    'unresolved':[x for x in s['unresolved'] if x['source'] in group]}
        if family == 'Show Me the Math':
            deps = {p:{'dependencies':[]} for p in sources}
            for x in structural(group)['references']:
                if x['source'] in group:
                    deps[x['source']]['dependencies'].append(x['target'])
            return {'declared_reference_closure':math.load_bearing_closure({'load_bearing_symbols':paths,'definitions':deps}),
                    'meaning':'static references only'}
        if family == 'Multi-Object':
            rows = tuple({(Path(p).suffix or 'none',str(bool(re.search(r'\bcomplete\b',t,re.I))),str(bool(re.search(r'\bopen\b',t,re.I)))) for p,t in group.items()})
            domains = tuple(tuple(sorted({r[i] for r in rows})) for i in range(3))
            r = multiobject.analyze_projection_hierarchy(domains,rows)
            return {'status':r.status,'minimum_order':r.minimum_order,'meaning':'finite file-feature relation'}
        if family == 'Observe':
            return observe.observe(group,(('lines',lambda g:sum(len(t.splitlines()) for t in g.values())),('paths',lambda g:tuple(g))))
        if family == 'Currentness':
            a = {p:currentness.Basis(p,commit,identities[p]['git_blob'],'verified bytes') for p in paths}
            b = {p:currentness.Basis(p,commit,expected[p],'pinned tree') for p in paths}
            return currentness.assess_manifest(a,b,built_complete=True,latest_complete=True,required_latest=paths)
        if family == 'Verify':
            return verify.verify(commit,paths,tuple(verify.Witness(p,commit,'byte hash versus pinned manifest','PASS' if identities[p]['git_blob']==expected[p] else 'FAIL') for p in paths))
        if family == 'Integrity':
            return integrity.run_integrity(object_id='group:'+paths[0],direction=integrity.REVERSE_GROUNDING,
                job='semantic evidence coverage',basis=commit,obligations=paths,
                routes=({'id':'semantic review','covers':paths,'terminal_valid':None},),completeness=False)
        raise ValueError(family)
    apps = []
    for i, owner in enumerate(FAMILIES):
        group = batches[i]
        helpers = tuple(x for x in FAMILIES if x != owner)
        for family in helpers:
            apps.append(Application(f'{i}:{family}',family,'1','Batch '+str(i)+' '+family,lambda session,f=family,g=group:op(f,g)))
        primary = Application('full:'+owner,owner,'1','Batch '+str(i)+' primary',lambda session,f=owner,g=group:op(f,g))
        def choose(result, receipts, i=i, helpers=helpers):
            # Each check answers a different question of the same admitted batch.
            if len(receipts)>=len(helpers): return None
            f = helpers[len(receipts)]
            return SupportRequest(f'{i}:{f}',commit,'Batch '+str(i)+' '+f,{})
        apps.append(collaborative_application(primary,choose_support=choose,
            integrate=lambda primary,receipts:{'primary':primary,'support':[(r.tool_id,r.status) for r in receipts]}))
    session = CollaborationSession(apps,max_calls=100)
    ids = tuple('full:'+f for f in FAMILIES)
    def consume(state, receipt):
        if len(receipt.outcome['support'])==9 and all(s=='RETURNED' for _,s in receipt.outcome['support']):
            return Delta(proved=((receipt.name,'nine distinct native batch checks returned'),))
        return Delta()
    result = run_full('Execute bounded file audit, not certify semantics',ids,session=session,basis=commit,
        review_support=lambda owner,r:r.tool_id!=owner and r.status=='RETURNED' and r.result is not None,
        propose=lambda s,c,r:[Action(n,{}) for n in s.remaining],consume=consume,
        verify=lambda s,r:set(census)==set(sources) and session.remaining==0 and not blocked)
    receipts = session.receipts()
    return {'commit':commit,'scope':'portable manifest' if portable else 'complete tracked Git tree',
            'tracked_count':len(expected),'verified_text_count':len(sources),'blocked':blocked,'files':identities,
            'census':census,'candidate_count':sum(r['count'] for r in census.values()),'semantic_status':'OPEN',
            'icc_status':result.status,'icc_reason':result.reason,'calls':len(receipts),
            'roots':sum(r.parent_id is None for r in receipts),'errors':[{'call':r.application_id,'error':r.error,'status':r.status} for r in receipts if r.status!='RETURNED'],
            'receipt_results':[{'call':r.application_id,'family':r.tool_id,'status':r.status,'result':r.result} for r in receipts]}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,required=True);p.add_argument('--portable',action='store_true');p.add_argument('--report',type=Path,required=True)
    a=p.parse_args();r=campaign(a.root,a.portable)
    a.report.write_text(json.dumps(r,indent=2,default=lambda x:sorted(x) if isinstance(x,(set,frozenset)) else str(x)),encoding='utf-8')
    print(json.dumps({k:r[k] for k in ('commit','scope','tracked_count','verified_text_count','candidate_count','semantic_status','icc_status','calls','roots','errors','blocked')}))
    raise SystemExit(0 if r['icc_status']=='COMPLETE_RELATIVE' and not r['errors'] else 1)

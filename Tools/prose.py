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

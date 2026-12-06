"""Requirements: recover attributed required, prohibited and preferred coordinates."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Evidence:
    coordinate: str
    polarity: str
    source: str
    statement: str

def recover(expected, evidence):
    if isinstance(expected,(str,bytes)):
        raise ValueError('invalid declared coordinates')
    keys=tuple(expected)
    if not keys or any(not isinstance(k,str) or not k.strip() for k in keys) or len(set(keys))!=len(keys):
        raise ValueError('invalid declared coordinates')
    rows={k:[] for k in keys}
    for e in evidence:
        if not isinstance(e,Evidence) or not isinstance(e.coordinate,str) or e.coordinate not in rows or not isinstance(e.polarity,str) or e.polarity not in {'REQUIRE','PROHIBIT','PREFER','AVOID','UNKNOWN'} or not all(isinstance(v,str) and v.strip() for v in (e.source,e.statement)):
            raise ValueError('invalid evidence')
        rows[e.coordinate].append(e)
    result={}
    for k,es in rows.items():
        p={e.polarity for e in es}-{'UNKNOWN'}
        conflict={'REQUIRE','PROHIBIT'}<=p
        tension=any(x<=p for x in ({'PREFER','AVOID'},{'REQUIRE','AVOID'},{'PROHIBIT','PREFER'}))
        status='CONFLICT' if conflict else 'TENSION' if tension else 'OPEN' if not p else 'RECOVERED_RELATIVE'
        result[k]={'status':status,'polarities':tuple(sorted(p)),'evidence':tuple(es)}
    statuses={v['status'] for v in result.values()}
    return {'status':'CONFLICT' if 'CONFLICT' in statuses else 'OPEN' if statuses & {'OPEN','TENSION'} else 'RECOVERED_RELATIVE','coordinates':result}

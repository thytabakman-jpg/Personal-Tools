"""Search: bounded lexical evidence retrieval over a declared corpus."""
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class Document:
    id: str
    text: str
    source: str

def search(query, expected_ids, documents):
    tokens=lambda s:set(re.findall(r'\w+',s.casefold()))
    if not isinstance(query, str) or isinstance(expected_ids, (str, bytes)):
        raise ValueError('invalid query or corpus')
    q=tokens(query)
    ids=tuple(expected_ids)
    docs=tuple(documents)
    if not q or any(not isinstance(i,str) or not i.strip() for i in ids) or len(set(ids))!=len(ids):
        raise ValueError('invalid query or corpus')
    seen=set(); matches=[]
    for d in docs:
        if not isinstance(d,Document) or not isinstance(d.id,str) or d.id not in ids or d.id in seen or not isinstance(d.text,str) or not isinstance(d.source,str) or not d.source.strip():
            raise ValueError('invalid document inventory')
        seen.add(d.id)
        hits=q & tokens(d.text)
        if hits: matches.append((d,tuple(sorted(hits))))
    matches.sort(key=lambda row:(-len(row[1]),row[0].id))
    missing=tuple(i for i in ids if i not in seen)
    return {'status':'OPEN' if missing or not ids else 'SEARCHED_RELATIVE','matches':tuple(matches),'missing':missing,'searched':len(seen)}

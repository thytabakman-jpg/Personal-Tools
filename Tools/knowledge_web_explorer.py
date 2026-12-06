"""Knowledge Web Explorer: frozen-snapshot navigation, dependency and link diagnostics.
Contract: Documentation/Tool Specifications/Knowledge Web Explorer Specification.md.
Admission, parsing, graph traversal, candidate repair and relative evidence; no I/O.
"""
from collections import deque
import hashlib
import json
import posixpath as path
import re
from urllib.parse import quote, unquote, urlsplit

_LINK = re.compile(r'''!?\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s()<>]+))(?:\s+["'][^\n]*?["'])?\s*\)|^ {0,3}\[(?!\^)[^\]\n]+\]:\s*(?:<([^>\n]+)>|([^\s<>]+))|\b(?:href|src)\s*=\s*["']([^"']+)["']''', re.M | re.I)
_MASK = re.compile(r'<!--.*?-->|`+[^`\n]*`+', re.S)
_HEADING = re.compile(r'^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$', re.M)
_ANCHOR = re.compile(r'''<(?:a|[a-z][a-z\d-]*)\b[^>]*\b(?:id|name)=["']([^"']+)["']''', re.I)


def _valid(p):
    return isinstance(p, str) and bool(p) and '\\' not in p and not p.startswith('/') and all(x not in ('', '.', '..') for x in p.split('/'))


def _mask(text):
    def blank(s):
        return ''.join('\n' if c == '\n' else ' ' for c in s)
    out = []
    fence = None
    for line in text.splitlines(keepends=True):
        match = re.match(r'^ {0,3}(`{3,}|~{3,})', line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence) and not line[match.end():].strip():
                fence = None
            out.append(blank(line))
        else:
            out.append(blank(line) if fence else line)
    return _MASK.sub(lambda m: blank(m.group()), ''.join(out))


def _anchors(masked):
    result = set(_ANCHOR.findall(masked))
    counts = {}
    for heading in _HEADING.findall(masked):
        slug = re.sub(r'[^\w\- ]', '', re.sub(r'<[^>]*>', '', heading).lower()).replace(' ', '-')
        n = counts.get(slug, 0)
        candidate = slug if not n else f'{slug}-{n}'
        while candidate in result:
            n += 1
            candidate = f'{slug}-{n}'
        counts[slug] = n + 1
        result.add(candidate)
    return result


def _resolve(source, raw):
    try:
        u = urlsplit(raw)
        if u.scheme or u.netloc or raw.startswith('//'):
            return None, '', 'EXTERNAL'
        if u.query or re.search(r'%(?![0-9a-fA-F]{2})', raw):
            return None, '', 'UNSUPPORTED'
        p, fragment = unquote(u.path, errors='strict'), unquote(u.fragment, errors='strict')
        if '\\' in p or '\x00' in p:
            return None, '', 'UNSUPPORTED'
        target = path.normpath(path.join('' if p.startswith('/') else path.dirname(source), p.lstrip('/'))) if p else source
        if target == '..' or target.startswith('../'):
            return target, fragment, 'ESCAPES_ROOT'
        return target, fragment, 'LOCAL'
    except (UnicodeError, ValueError):
        return None, '', 'UNSUPPORTED'


def _scan(sources):
    anchors, refs, gaps = {}, [], []
    for source, text in sorted(sources.items()):
        masked = _mask(text)
        anchors[source] = _anchors(masked)
        spans = []
        for m in _LINK.finditer(masked):
            group = next(i for i in range(1, 6) if m.group(i) is not None)
            start, end = m.span(group)
            raw = text[start:end]
            target, fragment, kind = _resolve(source, raw)
            # Definitions and embeds are checked, but never fabricate clickable routes.
            token=m.group(0).lstrip()
            relation='reference' if group in (1,2) and not token.startswith('!') or group==5 and token.lower().startswith('href') else 'non-navigation-reference'
            refs.append(dict(source=source, start=start, end=end, raw=raw, target=target, fragment=fragment, kind=kind, relation=relation))
            spans.append(m.span())
        rest = list(masked)
        for start, end in spans:
            rest[start:end] = [' '] * (end-start)
        if re.search(r'\]\s*\(|\]\s*\[|^ {0,3}\[[^\]\n]+\]:|\b(?:href|src)\s*=|https?://github\.com/', ''.join(rest), re.M | re.I):
            gaps.append(source)
    return anchors, refs, gaps


def _reachable(seed, graph):
    distances = {seed: 0}
    queue = deque([seed])
    while queue:
        a = queue.popleft()
        for b in sorted(graph[a]):
            if b not in distances:
                distances[b] = distances[a]+1
                queue.append(b)
    return distances


def audit(basis, files, sources, authorities, *, complete=False, folder_entries=None):
    """Check every declared file/folder entry against declared authority targets.
    Forward links are distinct from reverse discovery. complete is host evidence.
    Non-Markdown bodies and external destinations are outside the link scan.
    """
    if not isinstance(basis, str) or not basis.strip() or type(complete) is not bool or isinstance(files, str) or isinstance(authorities, str):
        raise ValueError('invalid basis or inventory')
    ids, required = tuple(files), tuple(authorities)
    if not ids or len(set(ids)) != len(ids) or not all(_valid(p) for p in ids) or not required or len(set(required)) != len(required) or not set(required) <= set(ids):
        raise ValueError('invalid inventory or authorities')
    fileset = set(ids)
    if not isinstance(sources, dict) or not set(sources) <= fileset or not all(isinstance(t, str) and p.lower().endswith(('.md', '.mdx')) for p,t in sources.items()):
        raise ValueError('invalid sources')
    folders = {'.'}
    for f in fileset:
        parent = path.dirname(f)
        while parent:
            folders.add(parent)
            parent = path.dirname(parent)
    if fileset & folders:
        raise ValueError('file/folder collision')
    routes = dict(folder_entries or {})
    if any(f not in folders or t not in fileset or (f != '.' and not t.startswith(f+'/')) for f,t in routes.items()):
        raise ValueError('invalid folder entry')
    # README is a named entry route, not an inferred semantic dependency.
    for f in folders:
        readme = path.join('' if f == '.' else f, 'README.md')
        if readme in fileset:
            routes.setdefault(f, readme)
    anchors, refs, gaps = _scan(sources)
    forward = {p:set() for p in fileset | folders}
    reverse = {p:set() for p in forward}
    edges, defects, unchecked = [], [], []
    def edge(a,b,kind):
        if kind != 'non-navigation-reference':
            forward[a].add(b); reverse[b].add(a)
        edges.append((a,b,kind))
    for f,t in sorted(routes.items()): edge(f,t,'folder-entry')
    for ref in refs:
        target, frag, kind = ref['target'], ref['fragment'], ref['kind']
        if kind == 'EXTERNAL': unchecked.append(dict(ref, reason='EXTERNAL_NOT_CHECKED')); continue
        if kind == 'UNSUPPORTED': unchecked.append(dict(ref, reason='UNSUPPORTED')); continue
        reason = None
        if kind == 'ESCAPES_ROOT': reason = kind
        elif target not in forward: reason = 'MISSING_TARGET' if complete else 'TARGET_NOT_IN_INVENTORY'
        elif frag and target not in anchors: reason = 'ANCHOR_UNCHECKED'
        elif frag and frag not in anchors[target]: reason = 'MISSING_OR_UNSUPPORTED_ANCHOR'
        if reason:
            defects.append(dict(ref, reason=reason)); continue
        edge(ref['source'],target,ref['relation'])
    missing_bodies = sorted(p for p in fileset if p.lower().endswith(('.md','.mdx')) and p not in sources)
    entries = sorted(forward)
    # A forward path from an entry to an authority has exactly the same
    # length as its reversed path. Compute the requested distance columns
    # by authority rather than repeating a forward traversal for every entry.
    distances = {entry: {} for entry in entries}
    for authority in required:
        for entry, distance in _reachable(authority, reverse).items():
            distances[entry][authority] = distance
    unreachable, isolated = {}, []
    required_set = set(required)
    for entry in entries:
        missing = sorted(required_set - distances[entry].keys())
        if missing: unreachable[entry] = missing
        if not forward[entry] and not reverse[entry]: isolated.append(entry)
    open_scope = not complete or bool(missing_bodies or gaps or any(r['kind']=='UNSUPPORTED' for r in unchecked))
    return dict(status='OPEN' if open_scope or defects or unreachable else 'PASS_RELATIVE', basis=basis, snapshot_sha256=hashlib.sha256(json.dumps([sorted(fileset), sources, sorted(required), sorted(routes.items())],sort_keys=True,ensure_ascii=True).encode()).hexdigest(),
                scope='DECLARED_INVENTORY_AND_SUPPORTED_LINK_SYNTAX_ONLY', entries=entries, authorities=sorted(required), edges=edges, references=refs,
                defects=defects, unchecked=unchecked, unsupported_sources=gaps, missing_bodies=missing_bodies,
                unscanned_non_markdown=sorted(fileset-set(sources)-set(missing_bodies)), unreachable=unreachable,
                isolated=isolated, distances=distances, complete_inventory_declared=complete)


def closure(report, seeds, *, direction='both'):
    """Traverse admitted edges; folder-entry edges are not dependency evidence."""
    if direction not in ('forward','reverse','both') or isinstance(seeds,str): raise ValueError('invalid direction or seeds')
    graph = {p:set() for p in report['entries']}
    for a,b,kind in report['edges']:
        if kind not in ('reference','non-navigation-reference'): continue
        if direction in ('forward','both'): graph[a].add(b)
        if direction in ('reverse','both'): graph[b].add(a)
    seeds = tuple(seeds)
    if not seeds or not set(seeds) <= graph.keys(): raise ValueError('unknown seed')
    result = {}
    for s in seeds:
        for node,d in _reachable(s,graph).items(): result[node]=min(result.get(node,d),d)
    return {'basis':report['basis'],'direction':direction,'distances':result,'scope':'ADMITTED_EDGES_ONLY'}


def propose_repairs(basis, files, sources, authorities, redirects, *, complete=False, folder_entries=None):
    """Return candidate source texts; redirects explicitly map old path#anchor to new.
    Only recognized defective local links are edited; never infer target identity.
    Re-audit the entire candidate. No external mutation or success claim for writes.
    """
    files, authorities = tuple(files), tuple(authorities)
    before=audit(basis,files,sources,authorities,complete=complete,folder_entries=folder_entries)
    if not isinstance(redirects,dict) or not all(isinstance(k,str) and isinstance(v,str) for k,v in redirects.items()): raise ValueError('invalid redirects')
    changes={}
    for ref in before['defects']:
        if ref['kind']!='LOCAL' or ref['reason'] in ('TARGET_NOT_IN_INVENTORY','ANCHOR_UNCHECKED'): continue
        old=ref['target']+('#'+ref['fragment'] if ref['fragment'] else '')
        if old not in redirects: continue
        target,_,fragment=redirects[old].partition('#')
        if target not in before['entries'] or (fragment and (target not in sources or fragment not in _anchors(_mask(sources[target])))): raise ValueError('unverified repair target')
        if ref['fragment'] and not fragment: raise ValueError('anchor preservation requires explicit target anchor')
        relative=path.relpath(target,path.dirname(ref['source']) or '.')
        raw=quote(relative,safe='/')+('#'+quote(fragment,safe='') if fragment else '')
        changes.setdefault(ref['source'],[]).append((ref['start'],ref['end'],raw))
    candidate=dict(sources)
    for source, edits in changes.items():
        for start,end,raw in sorted(edits,reverse=True): candidate[source]=candidate[source][:start]+raw+candidate[source][end:]
    after=audit(basis+':candidate',files,candidate,authorities,complete=complete,folder_entries=folder_entries)
    return {'status':'CANDIDATE_PASS_RELATIVE' if changes and after['status']=='PASS_RELATIVE' else 'OPEN', 'before':before,'after':after,'edits':{p:candidate[p] for p in changes},'mutation':'NOT_EXECUTED'}

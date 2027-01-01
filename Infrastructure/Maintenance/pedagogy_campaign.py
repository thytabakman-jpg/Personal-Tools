"""Read-only, revision-pinned component inventory and native Pedagogy review.

Discovery and source-relative review are not semantic or learner qualification.
Outputs are external receipts; this adapter never edits the reviewed tree.
"""
import argparse
import ast
from collections import Counter
import json
from pathlib import Path
import re
import sys

from repository_terminology_audit import read_inventory


def components(path, text):
    """Return explicit source spans; do not interpret source labels as behaviour."""
    lines = text.splitlines()
    rows = []
    def add(kind, name, start, end, detail=''):
        rows.append({'kind':kind,'name':name,'start':start,'end':end,'detail':detail})
    if path.endswith('.py'):
        tree = ast.parse(text, filename=path)
        def visit(nodes, prefix=''):
            for node in nodes:
                if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)):
                    name=prefix+node.name
                    kind=('class-schema' if isinstance(node,ast.ClassDef) else
                          'test-case' if node.name.startswith('test_') else
                          'internal-operation' if node.name.startswith('_') else 'operation')
                    doc=ast.get_docstring(node)
                    add(kind,name,node.lineno,node.end_lineno,
                        doc.splitlines()[0] if doc else '')
                    visit(node.body,name+'.')
                elif isinstance(node,ast.stmt):
                    visit([x for x in ast.iter_child_nodes(node) if isinstance(x,ast.stmt)],prefix)
        visit(tree.body)
    elif path.endswith('.md'):
        heads=[]
        fence=None
        for i,line in enumerate(lines,1):
            m=re.match(r'^\s{0,3}(\x60{3,}|~{3,})(.*)$',line)
            if m:
                mark=m[1]
                if fence is None:
                    fence=(mark[0],len(mark))
                elif mark[0]==fence[0] and len(mark)>=fence[1] and not m[2].strip():
                    fence=None
                continue
            if fence is not None:
                continue
            m=re.match(r'^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$',line)
            if m:
                heads.append((i,len(m[1]),m[2]))
        for index,(start,level,name) in enumerate(heads):
            end=next((s-1 for s,l,n in heads[index+1:] if l<=level),len(lines))
            add('document-section',name,start,end,'heading level '+str(level))
    elif path.endswith('.xz.b64'):
        # The input has already passed bounded decoding and blob verification.
        try:
            obj=json.loads(text)
        except ValueError:
            add('decoded-evidence','decoded text',1,max(1,len(lines)))
        else:
            if isinstance(obj,dict):
                for key in obj:
                    add('evidence-field',key,1,max(1,len(lines)),'decoded JSON root key; not an exact key span')
            else:
                add('decoded-evidence','decoded JSON',1,max(1,len(lines)))
    elif path.endswith('.json'):
        obj=json.loads(text)
        if isinstance(obj,dict):
            for key in obj:
                add('config-field',key,1,max(1,len(lines)),'JSON root key; not an exact key span')
    elif path.endswith(('.yml','.yaml')):
        for i,line in enumerate(lines,1):
            m=re.match(r'^([ \t]*)([A-Za-z_][A-Za-z0-9_-]*):(?:\s|$)',line)
            if m:
                add('config-declaration',m[2],i,i,'indent '+str(len(m[1])))
    else:
        for i,line in enumerate(lines,1):
            if line.strip() and not line.lstrip().startswith('#'):
                add('config-entry',line.strip(),i,i)
    return rows


def campaign(root):
    """Run ICC over full tracked source, Plan graph and Pedagogy evidence."""
    root=Path(root).resolve()
    sys.path.insert(0,str(root / "Reasoning"))
    from Tools import pedagogy,plan,architect
    from ICC.icc import Capability,Action,Delta,run
    commit,expected,sources,identities,blocked=read_inventory(root,False)
    objects={}
    scopes={}
    observations={}
    groups={}
    bases={}
    discovery_errors={}
    def register(oid,row,kind,sha,reason):
        objects[oid]=row
        scopes[oid]=('interaction.discoverability','instructional.fidelity','instructional.explanation')
        groups[oid]=kind
        bases[oid]=sha
        if reason:
            observations[oid]={'basis':sha,'reviews':{'interaction.discoverability':{
                'status':'examined','reason':'source-relative orientation only',
                'evidence':reason,'alternative':'Retain useful identifiers; examine meaning and examples separately.'}}}
    def discover():
        for path,sha in sorted(expected.items()):
            oid='file:'+path
            if path not in sources:
                register(oid,{'path':path,'kind':'file','blob':sha},'file',sha,None)
                continue
            try:
                rows=components(path,sources[path])
            except (SyntaxError,ValueError) as exc:
                discovery_errors[path]=str(exc)
                rows=[]
            register(oid,{'path':path,'kind':'file','blob':sha,'components':len(rows)},
                     'file',sha,sha+'; '+str(len(rows))+' explicit source components')
            for i,row in enumerate(rows):
                key=path+':'+str(row['start'])+':'+str(i)+':'+row['kind']
                register(key,{**row,'path':path,'blob':sha,'parent':oid},row['kind'],sha,
                         sha+'; '+row['name']+' lines '+str(row['start'])+'–'+str(row['end']))
        return {'tracked':len(expected),'registered_files':sum(x['kind']=='file' for x in objects.values()),
                'components':len(objects)-len(expected),'blocked':blocked,'discovery_errors':discovery_errors}
    population={}
    graph={}
    relationships={}
    def review():
        population.update(pedagogy.review_population(basis=commit,scopes=scopes,observations=observations,
                          groups=groups,unit_bases=bases))
        return {'status':population['status'],'totals':population['totals']}
    def plan_graph():
        # Discovery dependencies are parent-before-child; actual improvement routes remain open.
        packages=tuple(plan.WorkPackage(oid,tuple([r['parent']] if 'parent' in r else ()))
                       for oid,r in objects.items())
        result=plan.validate_work_graph(packages)
        graph.update({'status':result.status,'count':len(packages),'cycles':result.cycles,
                      'missing_dependencies':result.missing_dependencies})
        return graph
    def architecture():
        relationships.update(architect.static_source_relationships(sources))
        return {'references':len(relationships.get('references',())),
                'unresolved':len(relationships.get('unresolved',()))}
    caps=(Capability('discover','1','source component discovery',discover,tool_id='Observe'),
          Capability('plan','native','review dependency graph',plan_graph,tool_id='Plan'),
          Capability('review','1.7','native population review',review,tool_id='Pedagogy'),
          Capability('architecture','native','declared source relationships',architecture,tool_id='Architect'))
    required=('discover','plan','review','architecture')
    def consume(state,receipt):
        if not receipt.executed or receipt.error:
            return Delta()
        outcome=receipt.outcome
        valid={'discover':lambda:outcome['tracked']==outcome['registered_files'],
               'plan':lambda:outcome['status']=='VALID_RELATIVE',
               'review':lambda:outcome['totals']['units']==len(objects),
               'architecture':lambda:isinstance(outcome['references'],int)}
        return Delta(proved=((receipt.name,'Pinned source report: '+commit),)) if valid[receipt.name]() else Delta()
    result=run('Discover and review source structure; semantic review remains open',required,
               discover=lambda state:caps,
               propose=lambda state,capabilities,receipts:tuple(Action(n,{}) for n in required if n in state.remaining),
               consume=consume,verify=lambda state,receipts:not state.remaining,
               max_calls=4,min_distinct_tools=4,
               scope_reason='Four distinct capabilities for bounded inventory and first-pass review, not campaign completion')
    return {'commit':commit,'tracked_files':expected,'identities':identities,'blocked':blocked,
            'discovery_errors':discovery_errors,'objects':objects,'observations':observations,
            'counts':dict(Counter(x['kind'] for x in objects.values())),
            'population':population,'plan_graph':graph,'relationships':relationships,
            'icc':{'status':result.status,'reason':result.reason,'remaining':result.state.remaining,
                   'receipts':[{'name':r.name,'executed':r.executed,'error':r.error,'outcome':r.outcome} for r in result.receipts]},
            'semantic_status':'OPEN','limitation':'Source discovery and orientation only; no mastery, semantic, renderer or repair certification.'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,required=True)
    parser.add_argument('--report',type=Path,required=True)
    args=parser.parse_args()
    if args.report.resolve().is_relative_to(args.root.resolve()):
        raise ValueError('REPORT_MUST_BE_OUTSIDE_REVIEWED_TREE')
    data=campaign(args.root)
    args.report.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({'commit':data['commit'],'files':len(data['tracked_files']),
                      'counts':data['counts'],'population':data['population'].get('totals'),
                      'icc':data['icc']['status'],'semantic':data['semantic_status'],
                      'blocked':data['blocked'],'discovery_errors':data['discovery_errors']}))
    if data['icc']['status']!='COMPLETE_RELATIVE':
        raise SystemExit(1)


if __name__=='__main__':
    main()

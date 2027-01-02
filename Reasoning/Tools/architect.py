# Governing specification: Documentation/Tool Specifications/Architect Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring
# 2. Imports and dependencies: Imports at module start
# 3. Constants and configuration: REQUIRED_OUTPUTS, UNIT_JOB_PURITY
# 4. Types and data structures: Architecture/contract mappings, OwnershipClaim, HierarchyReview and declared result fields
# 5. Input admission and normalization: _normalized_jobs, _unit_ids; entry validation
# 6. Mathematical primitives: declared_dependency_paths, cyclic_components
# 7. Derived operations and algorithms: static_source_relationships; protected-constraint diagnostics
# 8. Execution and orchestration: run_architecture_analysis; semantic analyzer callback
# 9. Result construction and validation: _unit_job_failure, _protected_constraint_failure, _architecture_status; entry-point results
# 10. Public interfaces: run_architecture_analysis, audit_declared_ownership, audit_hierarchy and public graph diagnostics

"""Native contract-relative architecture-analysis semantic core."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Any, Callable, Mapping, Iterable

# I. Architecture contract and input normalization.
REQUIRED_OUTPUTS=(
    "ArchClass","Violations","LocalizationFamilies","DependencyState",
    "InteractionState","TransformationFrontier","SuccessorFrontier",
    "Coverage","OpenConflictBlocked","Provenance",
)

UNIT_JOB_PURITY="UNIT_JOB_PURITY"


def _normalized_jobs(value:Any)->tuple[str,...]:
    if value is None:
        return ()
    if isinstance(value,str):
        return (value,) if value.strip() else ()
    if isinstance(value, Mapping):
        raise ValueError("UNIT_JOB_IDENTITIES_REQUIRED")
    try:
        jobs=tuple(value)
    except TypeError as exc:
        raise ValueError("UNIT_JOB_IDENTITIES_REQUIRED") from exc
    if any(not isinstance(job,str) for job in jobs):
        raise ValueError("UNIT_JOB_IDENTITIES_REQUIRED")
    if any(not job.strip() for job in jobs):
        raise ValueError("UNIT_JOB_IDENTITIES_REQUIRED")
    return tuple(dict.fromkeys(jobs))

def _unit_ids(value:Any)->set[str]:
    if not isinstance(value,(list,tuple,set,frozenset)) or any(
        not isinstance(x,str) or not x.strip() for x in value
    ):
        raise ValueError("UNIT_ID_COLLECTION_REQUIRED")
    return set(value)


@dataclass(frozen=True, order=True)
class OwnershipClaim:
    """One declared role, with an identifier for its source or evidence."""

    obligation: str
    basis: str
    actor: str
    role: str
    evidence: str


def audit_declared_ownership(*, basis, obligations, claims):
    """Audit declared roles for obligations requiring one accountable owner.

    This checks scoped declarations, not the truth of evidence, actual
    assignments, completeness of the obligation inventory, or architecture
    closure. Providing input and reviewing it do not imply ownership.
    """
    def text(value):
        return type(value) is str and bool(value.strip())

    if not text(basis):
        raise ValueError("ARCHITECTURE_OWNERSHIP_BASIS_REQUIRED")
    if isinstance(obligations, (str, bytes)):
        raise ValueError("ARCHITECTURE_OWNERSHIP_OBLIGATION_COLLECTION_REQUIRED")
    obligations = tuple(obligations)
    if (not obligations or not all(text(job) for job in obligations)
            or len(set(obligations)) != len(obligations)):
        raise ValueError("ARCHITECTURE_UNIQUE_OWNERSHIP_OBLIGATIONS_REQUIRED")

    covered = {job: set() for job in sorted(obligations)}
    ignored = set()
    for claim in claims:
        if (type(claim) is not OwnershipClaim
                or not all(text(value) for value in (
                    claim.obligation, claim.basis, claim.actor, claim.role, claim.evidence))
                or claim.role not in {"OWNER", "PROVIDER", "REVIEWER"}):
            raise ValueError("ARCHITECTURE_OWNERSHIP_CLAIM_INVALID")
        if claim.basis != basis:
            ignored.add(("BASIS_MISMATCH", claim))
        elif claim.obligation not in covered:
            ignored.add(("OUTSIDE_DECLARED_SCOPE", claim))
        else:
            covered[claim.obligation].add(claim)

    dispositions = {}
    for job, job_claims in covered.items():
        owners = tuple(sorted({claim.actor for claim in job_claims if claim.role == "OWNER"}))
        if not owners:
            status = "OWNER_OPEN"
        elif len(owners) == 1:
            status = "DECLARED_OWNER"
        else:
            status = "CONFLICTING_OWNER_DECLARATIONS"
        dispositions[job] = {
            "status": status,
            "owner_ids": owners,
            "claims": tuple(sorted(job_claims)),
        }

    labels = {r["status"] for r in dispositions.values()}
    if "CONFLICTING_OWNER_DECLARATIONS" in labels:
        outcome = "CONFLICT"
    elif "OWNER_OPEN" in labels:
        outcome = "OPEN"
    else:
        outcome = "RESOLVED_IN_DECLARATIONS"
    return {"status": outcome, "basis": basis, "obligations": dispositions,
            "ignored_claims": tuple(sorted(ignored)),
            "authority_status": "OPEN", "inventory_completeness": "OPEN"}


# II. Schema-neutral graph diagnostics.
def declared_dependency_paths(dependencies, *, roots=None):
    """Shortest deterministic path witnesses within a finite declared graph.

    Edges point from a consumer to its dependency. Missing targets are not
    traversed; a path is a possible channel, not causal or execution evidence.
    Self-reachability is left to the separate cyclic-components diagnostic.
    Supply roots to bound the search; omitted roots request all declared nodes.
    """
    from collections import deque

    selected = set(dependencies) if roots is None else set(roots)
    if not selected <= dependencies.keys():
        raise ValueError("ARCHITECTURE_PATH_ROOT_NOT_DECLARED")
    paths = {}
    adjacency = {}
    for start in sorted(selected):
        witnesses = {start: [start]}
        pending = deque([start])
        while pending:
            node = pending.popleft()
            # Read each reachable adjacency once. A one-shot iterable is a
            # description of edges, not a different graph for each root.
            if node not in adjacency:
                adjacency[node] = tuple(sorted(set(dependencies[node])))
            for target in adjacency[node]:
                if target not in dependencies or target in witnesses:
                    continue
                witnesses[target] = witnesses[node] + [target]
                pending.append(target)
        del witnesses[start]
        paths[start] = witnesses
    return paths


def declared_dependency_predecessors(dependencies, *, roots=None):
    """Shortest deterministic predecessor witnesses within a finite declared graph.

    Edges point from a consumer to its dependency. Missing targets are not
    traversed; a path is a possible channel, not causal or execution evidence.
    Self-reachability is left to the separate cyclic-components diagnostic.
    Supply roots to bound the search; omitted roots request all declared nodes.
    """
    from collections import deque

    selected = set(dependencies) if roots is None else set(roots)
    if not selected <= dependencies.keys():
        raise ValueError("ARCHITECTURE_PATH_ROOT_NOT_DECLARED")
    paths = {}
    adjacency = {}
    for start in sorted(selected):
        witnesses = {start: None}
        pending = deque([start])
        while pending:
            node = pending.popleft()
            # Read each reachable adjacency once. A one-shot iterable is a
            # description of edges, not a different graph for each root.
            if node not in adjacency:
                adjacency[node] = tuple(sorted(set(dependencies[node])))
            for target in adjacency[node]:
                if target not in dependencies or target in witnesses:
                    continue
                witnesses[target] = node
                pending.append(target)
        del witnesses[start]
        paths[start] = witnesses
    return paths


def dependency_path(predecessors, root, target):
    """Reconstruct a path from a predecessor map returned by Architect."""
    if target not in predecessors[root]:
        raise KeyError(target)
    path = [target]
    seen = {target}
    while path[-1] != root:
        parent = predecessors[root][path[-1]]
        if parent in seen:
            raise ValueError("CYCLIC_PREDECESSOR_WITNESS")
        path.append(parent)
        seen.add(parent)
    return list(reversed(path))


def cyclic_components(dependencies):
    """Return deterministic cyclic SCCs as lists; dangling targets ignored."""
    from Core.core import cyclic_components as shared_components
    return [list(component) for component in shared_components(dependencies)]


def static_source_relationships(sources):
    """Extract bounded explicit references between exact selected source paths.

    Import matches are possible channels, not proof of resolution or execution.
    Simple relative inline and explicit reference-style Markdown links are
    supported. Outside-basis targets are unresolved, not proven broken.
    """
    import ast
    import posixpath
    import re
    from urllib.parse import unquote, urlsplit

    paths=set(sources)
    directories={'.'}
    for path in paths:
        parent=posixpath.dirname(path)
        while parent and parent not in directories:
            directories.add(parent)
            parent=posixpath.dirname(parent)
    modules={}
    for path in paths:
        if path.endswith('.py'):
            name=path[:-3].replace('/','.')
            aliases={name,name.rsplit('.',1)[-1]}
            if name.endswith('.__init__'):
                aliases.add(name[:-len('.__init__')])
            for alias in aliases:
                modules.setdefault(alias,set()).add(path)
    references=[]
    unresolved=[]

    def record(path,line,token,targets,kind,missing,ambiguous):
        if len(targets)==1:
            references.append({'source':path,'target':next(iter(targets)),
                'kind':kind,'line':line,'token':token})
        else:
            row={'source':path,'reason':ambiguous if targets else missing,
                 'line':line,'token':token}
            if targets:
                row['candidates']=sorted(targets)
            unresolved.append(row)

    def markdown_target(path,line,token,kind):
        try:
            url=urlsplit(token)
        except ValueError:
            unresolved.append({'source':path,'reason':'MARKDOWN_URL_INVALID','line':line,'token':token})
            return
        if url.scheme or url.netloc or not url.path or url.path.startswith('/'):
            return
        target=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(url.path)))
        if target in directories and target not in paths:
            record(path,line,token,{target},'MARKDOWN_DIRECTORY_LINK',
                   'MARKDOWN_TARGET_OUTSIDE_SELECTED_BASIS','AMBIGUOUS_MARKDOWN_TARGET')
        else:
            record(path,line,token,{target} & paths,kind,
                   'MARKDOWN_TARGET_OUTSIDE_SELECTED_BASIS','AMBIGUOUS_MARKDOWN_TARGET')

    def label_key(value):
        return ' '.join(value.split()).casefold()

    for path,body in sorted(sources.items()):
        if path.endswith('.py'):
            try:
                tree=ast.parse(body,filename=path)
            except SyntaxError as exc:
                unresolved.append({'source':path,'reason':'PYTHON_PARSE_FAILED','line':exc.lineno})
                continue
            for node in ast.walk(tree):
                if isinstance(node,ast.Import):
                    names=[alias.name for alias in node.names]
                elif isinstance(node,ast.ImportFrom) and node.level==0 and node.module:
                    # A from-import may name a package member module rather than
                    # a symbol defined in the base module. Only exact known
                    # package paths license the additional member lookup.
                    package_dir=node.module.replace('.','/')
                    if package_dir in directories:
                        names=[node.module] if node.module in modules else []
                        for alias in node.names:
                            member=node.module+'.'+alias.name
                            targets=modules.get(member,set())
                            if targets:
                                record(path,node.lineno,member,targets,'PYTHON_IMPORT_NAME_MATCH',
                                       'IMPORT_OUTSIDE_SELECTED_BASIS','AMBIGUOUS_IMPORT_NAME')
                            elif node.module not in modules:
                                record(path,node.lineno,member,set(),'PYTHON_IMPORT_NAME_MATCH',
                                       'IMPORT_OUTSIDE_SELECTED_BASIS','AMBIGUOUS_IMPORT_NAME')
                    else:
                        names=[node.module]
                elif isinstance(node,ast.ImportFrom) and node.level:
                    package=path.split('/')[:-1]
                    up=node.level-1
                    prefix=package[:len(package)-up] if up<len(package) else []
                    base='/'.join(prefix+(node.module.split('.') if node.module else []))
                    token='.'*node.level+(node.module or '')
                    kind='PYTHON_RELATIVE_IMPORT_MATCH'
                    missing='RELATIVE_IMPORT_OUTSIDE_SELECTED_BASIS'
                    ambiguous='AMBIGUOUS_RELATIVE_IMPORT'
                    targets={base+'.py',base+'/__init__.py'} & paths if prefix else set()
                    if prefix and base in directories:
                        # Mirror absolute package-member lookup on the exact relative basis.
                        if targets and (node.module or path not in targets):
                            record(path,node.lineno,token,targets,kind,missing,ambiguous)
                        for alias in node.names:
                            name=alias.name
                            member=base+'/'+name
                            matches={member+'.py',member+'/__init__.py'} & paths if name!='*' else set()
                            if matches or not targets:
                                member_token=token+('.' if node.module else '')+name
                                record(path,node.lineno,member_token,matches,kind,missing,ambiguous)
                    else:
                        record(path,node.lineno,token,targets,kind,missing,ambiguous)
                    continue
                else:
                    continue
                for name in names:
                    record(path,node.lineno,name,modules.get(name,set()),'PYTHON_IMPORT_NAME_MATCH',
                           'IMPORT_OUTSIDE_SELECTED_BASIS','AMBIGUOUS_IMPORT_NAME')
        elif path.lower().endswith(('.md','.markdown')):
            fence=None
            definitions={}
            visible_lines=[]
            for lineno,line in enumerate(body.splitlines(),1):
                fence_match=re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$',line)
                if fence is not None:
                    if fence_match:
                        marker, suffix = fence_match.groups()
                        if marker[0] == fence[0] and len(marker) >= len(fence) and not suffix.strip(' \t'):
                            fence = None
                    continue
                if fence_match:
                    marker, suffix = fence_match.groups()
                    if marker[0] != '`' or '`' not in suffix:
                        fence = marker
                        continue
                if line.startswith(('    ','\t')):
                    continue
                visible=re.sub(r'(\x60+).*?\1','',line)
                # Explicit same-line TeX math is not a Markdown link context.
                # Leave unmatched delimiters visible rather than masking prose.
                visible=re.sub(r'(?<!\\)\\\(.*?(?<!\\)\\\)|(?<!\\)\\\[.*?(?<!\\)\\\]','',visible)
                definition=re.match(r'^ {0,3}\[([^\]\n]+)\]:\s*(<[^>\n]+>|[^\s()\n]+)(?:\s+.*)?$',visible)
                if definition:
                    definitions.setdefault(label_key(definition.group(1)),set()).add(definition.group(2).strip('<>'))
                else:
                    visible_lines.append((lineno,visible))
            for lineno,visible in visible_lines:
                # Same-line optional Markdown titles are not part of the target.
                # Keep this bounded parser explicit; nested destinations and
                # multiline title syntax remain outside its supported subset.
                inline=(r'(?<!!)(?<!\\)\[[^\]\n]*\]\((<[^>\n]+>|[^\s()\n]+)'
                        r"(?:[ \t]+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^()\n]*\)))?[ \t]*\)")
                for match in re.finditer(inline,visible):
                    markdown_target(path,lineno,match.group(1).strip('<>'),'MARKDOWN_RELATIVE_LINK')
                visible=re.sub(inline,'',visible)
                for match in re.finditer(r'(?<!!)(?<!\\)\[([^\]\n]+)\]\[([^\]\n]*)\]',visible):
                    key=label_key(match.group(2) or match.group(1))
                    tokens=definitions.get(key,set())
                    if len(tokens)==1:
                        markdown_target(path,lineno,next(iter(tokens)),'MARKDOWN_REFERENCE_LINK')
                    else:
                        row={'source':path,'line':lineno,'token':key,
                             'reason':'AMBIGUOUS_MARKDOWN_DEFINITION' if tokens else 'MARKDOWN_DEFINITION_UNRESOLVED'}
                        if tokens:
                            row['candidates']=sorted(tokens)
                        unresolved.append(row)
        else:
            unresolved.append({'source':path,'reason':'UNSUPPORTED_SOURCE_FORMAT'})
    # Reuse the shared bounded JavaScript intake rather than claiming that
    # JavaScript source is categorically unsupported.
    from Core.source_intake import extract_javascript_references
    js = extract_javascript_references(sources)
    references.extend(js['references'])
    unresolved.extend(js['unresolved'])
    unresolved = [row for row in unresolved if not (
        row.get('reason') == 'UNSUPPORTED_SOURCE_FORMAT'
        and row.get('source', '').endswith(('.js','.mjs','.cjs','.jsx','.ts','.tsx')))]
    return {'references':sorted(references,key=lambda r:(r['source'],r['line'],r['target'],r['kind'])),
            'unresolved':unresolved,'scope':'EXPLICIT_STATIC_REFERENCES_ONLY'}


# III. Native protected-constraint checks.
def _unit_job_failure(result, exceptions, expected_units):
    unit_jobs=result.get("UnitJobState")
    if not isinstance(unit_jobs,Mapping):
        return {
            "status":"OPEN",
            "blocker":"ARCHITECTURE_UNIT_JOB_STATE_MISSING",
            "result":result,
        }
    unit_job_evidence=result.get("UnitJobEvidence")
    if not unit_job_evidence:
        return {
            "status":"OPEN",
            "blocker":"ARCHITECTURE_UNIT_JOB_EVIDENCE_MISSING",
            "result":result,
        }
    try:
        reported_exceptions=_unit_ids(result.get("UnitJobExceptions",()))
    except ValueError:
        return {"status":"OPEN","blocker":"ARCHITECTURE_UNIT_JOB_EXCEPTIONS_INVALID","result":result}
    if reported_exceptions-exceptions:
        return {"status":"OPEN","blocker":"ARCHITECTURE_UNIT_JOB_EXCEPTIONS_UNAUTHORIZED:"+",".join(sorted(reported_exceptions-exceptions)),"result":result}
    if any(not isinstance(uid,str) or not uid.strip() for uid in unit_jobs):
        return {"status":"OPEN","blocker":"ARCHITECTURE_UNIT_JOB_IDS_INVALID","result":result}
    if expected_units is None and exceptions - set(unit_jobs):
        return {"status":"OPEN","blocker":"ARCHITECTURE_UNIT_JOB_EXCEPTIONS_OUTSIDE_INVENTORY","result":result}
    if expected_units is not None:
        observed=set(unit_jobs)
        if observed!=expected_units or len(observed)!=len(unit_jobs):
            return {"status":"OPEN","blocker":"ARCHITECTURE_UNIT_JOB_INVENTORY_MISMATCH","result":result,
                    "missing_units":tuple(sorted(expected_units-observed)),
                    "unexpected_units":tuple(sorted(observed-expected_units))}
    bad=[]
    unknown=[]
    for unit_id,raw_jobs in unit_jobs.items():
        uid=str(unit_id)
        if uid in exceptions:
            continue
        try:
            jobs=_normalized_jobs(raw_jobs)
        except ValueError:
            return {"status":"OPEN","blocker":"ARCHITECTURE_UNIT_JOB_IDENTITIES_INVALID:"+uid,"result":result}
        if not jobs:
            unknown.append(uid)
        elif len(jobs)>1:
            bad.append(uid+"="+"/".join(jobs))
    if bad:
        return {
            "status":"OPEN",
            "blocker":"ARCHITECTURE_UNIT_JOB_PURITY_VIOLATION:"+",".join(bad),
            "unresolved_units":tuple(sorted(unknown)),
            "result":result,
        }
    if unknown:
        return {"status":"OPEN",
                "blocker":"ARCHITECTURE_UNIT_JOB_ASSIGNMENT_OPEN",
                "unresolved_units":tuple(sorted(unknown)), "result":result}
    return None


def audit_declared_unit_jobs(*, expected_units, unit_jobs, evidence, exceptions=()):
    """Audit a frozen unit inventory against conditional unit-job purity.

    Evidence is supplied, not authenticated. An empty assignment is OPEN;
    authorized exception IDs waive this constraint only, not other obligations.
    """
    expected = _unit_ids(expected_units)
    exempt = _unit_ids(exceptions)
    if not exempt <= expected:
        raise ValueError("ARCHITECTURE_UNIT_JOB_EXCEPTIONS_OUTSIDE_INVENTORY")
    result = {"UnitJobState": unit_jobs, "UnitJobEvidence": evidence}
    failure = _unit_job_failure(result, exempt, expected)
    if failure is not None:
        return {**failure, "scope": "DECLARED_UNIT_JOBS_ONLY", "semantic_adequacy": "OPEN"}
    return {"status": "RESOLVED_IN_DECLARATIONS", "result": result,
            "scope": "DECLARED_UNIT_JOBS_ONLY", "semantic_adequacy": "OPEN"}


def _protected_constraint_failure(result, remaining):
    if remaining:
        state=result.get("ProtectedConstraintState")
        if not isinstance(state,Mapping):
            return {
                "status":"OPEN",
                "blocker":"ARCHITECTURE_PROTECTED_CONSTRAINT_STATE_MISSING",
                "result":result,
            }
        bad=[]
        for constraint_id in remaining:
            status=str(state.get(constraint_id,"MISSING")).upper()
            if status not in {"PRESERVED","PASS","VERIFIED"}:
                bad.append(f"{constraint_id}:{status}")
        if bad:
            return {
                "status":"OPEN",
                "blocker":"ARCHITECTURE_PROTECTED_CONSTRAINT_UNPRESERVED:"+",".join(bad),
                "result":result,
            }
    return None


# IV. Final architecture disposition.
def _architecture_status(result):
    boundary=result["OpenConflictBlocked"]
    if boundary:
        if isinstance(boundary,Mapping):
            labels={str(boundary.get(k,"")).upper() for k in ("status","state","disposition")}
            labels.update(str(k).upper() for k,v in boundary.items() if v and str(k).upper() in {"OPEN","BLOCKED","CONFLICT"})
        elif isinstance(boundary,(list,tuple,set,frozenset)):
            labels={str(x).upper() for x in boundary}
        else:
            labels={str(boundary).upper()}
        if "CONFLICT" in labels:
            status="CONFLICT"
        elif "BLOCKED" in labels:
            status="BLOCKED"
        else:
            status="OPEN"
    else:
        status="RELATIVE_CLOSE"

    return status

# V. Native architecture analysis orchestration.
def run_architecture_analysis(
    architecture:Any,
    contract:Any,
    *,
    analyze_architecture:Callable[[Any,Any],Mapping[str,Any]],
    protected_constraints:Iterable[str]=(),
)->dict[str,Any]:
    """Return the current AA_K(A) carrier while preserving OPEN/CONFLICT/BLOCKED.

    For a bounded object review, analyze the target in its evidenced parent-purpose and consumer context, not as an isolated object to maximize. A test exists to detect consequential failures in the feature it protects; a gate exists only for an evidenced protection or operational need. Review whether the target is necessary, proportionate, correctly placed and useful to its governing outcome before strengthening it. Compare keeping, simplifying, replacing or removing it where appropriate. Distinguish necessary protections, optional diagnostic evidence and ordinary-use/release prerequisites. Do not convert local test improvements, unverified risks or open research into mandatory runtime or publication gates without evidence of necessity and authority. Use existing direct routes, account for compatibility, burden and downstream effects, and recommend no change when justified. Context informs the bounded review; it does not expand mutation authority or require a whole-system audit.
    The existing contract can carry FileReviewContext (target role, parent purpose,
    consumers and evidence); pass it to the analyzer without imposing a new gate.
    """
    if not callable(analyze_architecture):
        raise TypeError("ARCHITECTURE_ANALYZER_CALLABLE_REQUIRED")

    protected=tuple(dict.fromkeys(str(x) for x in protected_constraints if str(x)))
    # Freeze governing authority before invoking the external analyzer. The
    # optional contract fields are UnitJobExceptions and ExpectedUnitIds.
    exceptions=set()
    expected_units=None
    if UNIT_JOB_PURITY in protected and isinstance(contract,Mapping):
        try:
            exceptions=_unit_ids(contract.get("UnitJobExceptions",()))
            if "ExpectedUnitIds" in contract:
                expected_units=_unit_ids(contract["ExpectedUnitIds"])
                if not exceptions <= expected_units:
                    raise ValueError("ARCHITECTURE_UNIT_JOB_EXCEPTIONS_OUTSIDE_INVENTORY")
        except ValueError:
            return {"status":"BLOCKED","blocker":"ARCHITECTURE_UNIT_JOB_CONTRACT_INVALID","result":None}

    if isinstance(contract,Mapping) and 'FileReviewContext' in contract:
        contract={**contract, 'FileReviewGuidance': "For a bounded object review, analyze the target in its evidenced parent-purpose and consumer context, not as an isolated object to maximize. A test exists to detect consequential failures in the feature it protects; a gate exists only for an evidenced protection or operational need. Review whether the target is necessary, proportionate, correctly placed and useful to its governing outcome before strengthening it. Compare keeping, simplifying, replacing or removing it where appropriate. Distinguish necessary protections, optional diagnostic evidence and ordinary-use/release prerequisites. Do not convert local test improvements, unverified risks or open research into mandatory runtime or publication gates without evidence of necessity and authority. Use existing direct routes, account for compatibility, burden and downstream effects, and recommend no change when justified. Context informs the bounded review; it does not expand mutation authority or require a whole-system audit."}
    raw=analyze_architecture(architecture,contract)
    if not isinstance(raw,Mapping):
        return {"status":"BLOCKED","blocker":"ARCHITECTURE_INVALID_RETURN","result":raw}

    result=dict(raw)
    missing=tuple(k for k in REQUIRED_OUTPUTS if k not in result)
    if missing:
        return {
            "status":"OPEN",
            "blocker":"ARCHITECTURE_OUTPUT_MISSING:"+",".join(missing),
            "result":result,
        }

    # Null output is unavailable, not an empty established result. Preserve
    # an explicit conflict/blocker if the analyzer supplies one.
    null_fields=tuple(k for k in REQUIRED_OUTPUTS if result[k] is None)
    if null_fields:
        status=_architecture_status(result)
        return {"status":status if status in {"CONFLICT", "BLOCKED"} else "OPEN",
                "blocker":"ARCHITECTURE_OUTPUT_NULL:"+",".join(null_fields),
                "result":result}

    native_preserved=set()

    if UNIT_JOB_PURITY in protected:
        failure=_unit_job_failure(result,exceptions,expected_units)
        if failure is not None:
            return failure
        native_preserved.add(UNIT_JOB_PURITY)

    remaining=tuple(x for x in protected if x not in native_preserved)
    failure=_protected_constraint_failure(result,remaining)
    if failure is not None:
        return failure

    return {"status":_architecture_status(result),"result":result}

# VI. Declared hierarchy review and bottom-up coverage.
@dataclass(frozen=True)
class HierarchyReview:
    """Host-supplied review of an existing unit on the specified basis."""
    basis: str
    job: str
    disposition: str
    evidence: str
    parent_alignment: bool | None = None


HIERARCHY_DISPOSITIONS = frozenset({
    "RETAIN", "IMPROVE", "MOVE", "MERGE", "SPLIT", "REMOVE", "INVESTIGATE",
})


def audit_hierarchy(*, basis, parents, reviews, inventory_complete=False):
    """Account for a declared rooted hierarchy; never infer semantic closure.

    Parents map every unit to its immediate parent (None for the sole root).
    Reviews contain evidence-bearing host judgments, not verified facts.
    An unresolved review propagates to every ancestor's subtree coverage.
    Inventory completeness is an explicit host declaration, not a discovery.
    No filesystem writes, transformation execution or dependency inference.
    """
    def text(value):
        return type(value) is str and bool(value.strip())

    if not text(basis) or type(inventory_complete) is not bool:
        raise ValueError("ARCHITECTURE_HIERARCHY_BASIS_REQUIRED")
    if not isinstance(parents, Mapping) or not parents or not isinstance(reviews, Mapping):
        raise ValueError("ARCHITECTURE_HIERARCHY_MAPPING_REQUIRED")
    parents, reviews = dict(parents), dict(reviews)
    if not all(text(u) for u in parents) or not all(text(u) for u in reviews):
        raise ValueError("ARCHITECTURE_HIERARCHY_UNIT_ID_INVALID")
    roots = [u for u, p in parents.items() if p is None]
    if len(roots) != 1:
        raise ValueError("ARCHITECTURE_HIERARCHY_SINGLE_ROOT_REQUIRED")
    root = roots[0]
    children = {u: [] for u in parents}
    for u, p in parents.items():
        if p is not None:
            if not text(p) or p not in parents:
                raise ValueError("ARCHITECTURE_HIERARCHY_PARENT_UNKNOWN")
            children[p].append(u)
    # A single-parent graph with one root is a tree iff all nodes are reachable.
    order = [root]
    for u in order:
        order.extend(sorted(children[u]))
    if len(order) != len(parents):
        raise ValueError("ARCHITECTURE_HIERARCHY_DISCONNECTED_OR_CYCLIC")
    if set(reviews) - set(parents):
        raise ValueError("ARCHITECTURE_HIERARCHY_REVIEW_OUTSIDE_INVENTORY")

    units = {}
    for u in reversed(order):
        review = reviews.get(u)
        reasons = []
        findings = []
        if review is None:
            reasons.append("REVIEW_MISSING")
        else:
            if (type(review) is not HierarchyReview
                    or not all(text(v) for v in (review.basis, review.job, review.evidence))
                    or not text(review.disposition)
                    or review.disposition not in HIERARCHY_DISPOSITIONS
                    or (review.parent_alignment is not None and type(review.parent_alignment) is not bool)
                    or (u == root and review.parent_alignment is not None)):
                raise ValueError("ARCHITECTURE_HIERARCHY_REVIEW_INVALID")
            if review.basis != basis:
                reasons.append("REVIEW_BASIS_MISMATCH")
            else:
                if review.disposition == "INVESTIGATE":
                    reasons.append("INVESTIGATION_REQUIRED")
                elif review.disposition != "RETAIN":
                    findings.append("STRUCTURAL_CHANGE_PROPOSED")
                if u != root:
                    if review.parent_alignment is None:
                        reasons.append("PARENT_ALIGNMENT_OPEN")
                    elif review.parent_alignment is False:
                        findings.append("PARENT_MISALIGNMENT_DECLARED")
        # A parent review cannot hide an unresolved descendant.
        local_open = bool(reasons)
        # Each node contributes one unit and, if locally complete, one review.
        subtree_units = 1 + sum(units[c]["subtree_units"] for c in children[u])
        subtree_reviewed = int(not local_open) + sum(
            units[c]["subtree_reviewed"] for c in children[u])
        units[u] = {
            "parent": parents[u], "review": review,
            "open_reasons": tuple(reasons), "findings": tuple(findings),
            "local_review_complete": not local_open,
            "subtree_review_complete": subtree_reviewed == subtree_units,
            "subtree_units": subtree_units,
            "subtree_reviewed": subtree_reviewed,
        }
    complete = inventory_complete and units[root]["subtree_review_complete"]
    findings = tuple(u for u in order if units[u]["findings"])
    return {
        "status": ("OPEN" if not complete else "REVIEWED_WITH_FINDINGS" if findings
                   else "REVIEWED_IN_DECLARATIONS"),
        "basis": basis, "root": root, "units": {u: units[u] for u in order},
        "coverage": {"expected": len(parents), "reviewed": units[root]["subtree_reviewed"],
                     "inventory_declared_complete": inventory_complete,
                     "review_complete_on_declared_basis": complete},
        "open_units": tuple(u for u in order if units[u]["open_reasons"]),
        "finding_units": findings, "semantic_adequacy": "OPEN",
        "scope": "DECLARED_HIERARCHY_REVIEW_ONLY",
    }


@dataclass(frozen=True)
class RouteReview:
    """Comparable host-declared route on one goal/evidence basis."""
    id: str
    basis: str
    obligations: tuple[str, ...]
    feasible: bool | None
    protected: bool | None
    costs: tuple[int | None, ...]  # user interventions, operations, added structures
    evidence: str


def audit_route_complexity(*, basis, required, chosen, routes):
    """Reject strict Pareto dominance without inventing a scalar utility."""
    def text(x): return type(x) is str and bool(x.strip())
    def ids(x): return type(x) is tuple and all(text(v) for v in x) and len(set(x)) == len(x)
    if not text(basis) or not ids(required) or not required or not text(chosen):
        raise ValueError("INVALID_ROUTE_FRAME")
    rows = {}
    for r in routes:
        if (type(r) is not RouteReview or not text(r.id) or r.id in rows
                or r.basis != basis or not ids(r.obligations) or not text(r.evidence)
                or any(v is not None and type(v) is not bool for v in (r.feasible, r.protected))
                or type(r.costs) is not tuple or len(r.costs) != 3
                or any(v is not None and (type(v) is not int or v < 0) for v in r.costs)):
            raise ValueError("INVALID_ROUTE_REVIEW")
        rows[r.id] = r
    if chosen not in rows:
        raise ValueError("CHOSEN_ROUTE_MISSING")
    def admitted(r):
        return r.feasible is True and r.protected is True and set(required) <= set(r.obligations)
    def known(r): return None not in r.costs
    selected = rows[chosen]
    alternatives = tuple(r.id for r in rows.values() if r.id != chosen and admitted(r)
                         and known(r) and known(selected)
                         and all(a <= b for a, b in zip(r.costs, selected.costs))
                         and r.costs != selected.costs)
    unresolved = tuple(r.id for r in rows.values() if r.feasible is not False
                       and r.protected is not False and (not admitted(r) or not known(r)))
    status = ("INADMISSIBLE" if selected.feasible is False or selected.protected is False
              else "OPEN" if not admitted(selected) else "DOMINATED" if alternatives
              else "OPEN" if unresolved or not known(selected) else "UNDOMINATED_RELATIVE")
    return {"status": status, "simpler_routes": alternatives, "unresolved_routes": unresolved}


def audit_handoffs(*, basis, obligations, claims, handoffs, required_providers=None):
    """Check declared ownership and explicitly evidenced provider->owner handoffs.

    handoffs maps each required obligation to (provider, receiving owner,
    evidence reference) triples. An owner does not imply a working transfer.
    No claim of real execution, authority or completeness beyond declarations.
    """
    report = audit_declared_ownership(basis=basis, obligations=obligations, claims=claims)
    if not isinstance(handoffs, Mapping) or set(handoffs) - report['obligations'].keys():
        raise ValueError('invalid handoff inventory')
    required_providers = {} if required_providers is None else required_providers
    if not isinstance(required_providers, Mapping) or set(required_providers) - report["obligations"].keys():
        raise ValueError("invalid expected provider inventory")
    declared_expected = {}
    for job, raw in required_providers.items():
        if isinstance(raw, (str, bytes, Mapping)):
            raise ValueError("invalid expected provider inventory")
        ids = tuple(raw)
        if any(type(x) is not str or not x.strip() for x in ids) or len(set(ids)) != len(ids):
            raise ValueError("invalid expected provider inventory")
        declared_expected[job] = set(ids)
    dispositions = {}
    for job, row in report['obligations'].items():
        owners = row['owner_ids']
        providers = {c.actor for c in row['claims'] if c.role == 'PROVIDER'}
        raw = handoffs.get(job, ())
        if isinstance(raw,(str,bytes,Mapping)):
            raise ValueError('invalid handoff inventory')
        supplied = tuple(raw)
        for triple in supplied:
            if not isinstance(triple,(tuple,list)) or len(triple)!=3 or any(type(x) is not str or not x.strip() for x in triple):
                raise ValueError('invalid handoff declaration')
        # A valid handoff targets the unique owner from a declared provider.
        def valid_handoff(t):
            return t[0] in providers and len(owners) == 1 and t[1] == owners[0]
        accepted = {p for p,o,e in supplied if valid_handoff((p,o,e))}
        invalid = tuple(tuple(t) for t in supplied if not valid_handoff(t))
        undeclared = tuple(sorted(declared_expected.get(job, set()) - providers))
        missing = tuple(sorted(providers-accepted))
        dispositions[job] = {'missing_providers':missing,'undeclared_providers':undeclared,'invalid':invalid,'declared':supplied}
    return {'status':'CONFLICT' if report['status']=='CONFLICT' else 'OPEN' if report['status']=='OPEN' or any(x['missing_providers'] or x['undeclared_providers'] or x['invalid'] for x in dispositions.values()) else 'RESOLVED_IN_DECLARATIONS',
            'ownership':report,'handoffs':dispositions,'execution_status':'OPEN'}


def shared_dependency_opportunities(dependencies, *, consumers=None, minimum=2):
    """Find shared declared dependencies and shortest consumer paths, not proof of defects."""
    if type(minimum) is not int or minimum < 2:
        raise ValueError('MINIMUM_TWO_CONSUMERS')
    graph = {k: tuple(v) for k,v in dependencies.items()}
    paths = declared_dependency_paths(graph, roots=consumers)
    shared = {}
    for consumer, targets in paths.items():
        for target, path in targets.items():
            shared.setdefault(target, {})[consumer] = tuple(path)
    return {k: v for k,v in sorted(shared.items()) if len(v) >= minimum}

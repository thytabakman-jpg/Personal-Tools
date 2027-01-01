# Governing specification: Documentation/Tool Specifications/Multi-Object Specification.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring
# 2. Imports and dependencies: Imports at module start; conditional Architect imports in provider
# 3. Constants and configuration: Route, reconciliation, residual and provider constants
# 4. Types and data structures: FrozenObject and result/state records; MultiObjectProvider
# 5. Input admission and normalization: _validate_objects, _provider_gap, _validate_route
# 6. Mathematical primitives: Provider relation generation, reconciliation and finite projection closure
# 7. Derived operations and algorithms: Pair combinations, synthesis, reducibility and triggered views
# 8. Execution and orchestration: run_multiobject; DeclaredReferenceProvider
# 9. Result construction and validation: _empty_state, _open, _terminal_from_state and validated results
# 10. Public interfaces: run_multiobject; DeclaredReferenceProvider; analyze_projection_hierarchy; analyze_adaptive_projection_rank; FiniteRelationProvider; EvidenceRuleProvider

"""Native MultiObject v0.2 orchestration core.

This runtime owns the recovered control semantics of MultiObject:
- freeze/validate >=3 distinct objects;
- an independent full-joint route;
- every currently required unordered pair route;
- lower-order synthesis;
- reducibility challenge for every joint finding;
- gated view expansion;
- typed reconciliation with OPEN/CONFLICT preservation.

Domain relation generation remains an explicit provider boundary.  The provider
must return route-isolation receipts; missing semantic machinery fails OPEN.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from itertools import combinations
import json
from typing import Any, Iterable, Protocol


ROUTE_STATUSES={"EXECUTED","OPEN","CONFLICT"}
RECONCILIATION_STATUSES={
    "CONVERGENT","PAIRWISE_ONLY","JOINT_ONLY","REFINEMENT","CONFLICT","OPEN"
}
RESIDUAL_STATUSES={
    "PAIRWISE_RECOVERABLE","ZERO_RELATIVE_RESIDUAL","EXPLAINED_RESIDUAL",
    "HIGHER_ORDER_RESIDUAL","OPEN_REDUCIBILITY","CONFLICT","OPEN"
}


@dataclass(frozen=True)
class FrozenObject:
    object_id:str
    semantic_type:str
    scope:str
    target:str
    primitives:tuple[str,...]=()
    dependencies:tuple[str,...]=()
    role:str=""
    outputs:tuple[str,...]=()
    open_coordinates:tuple[str,...]=()


@dataclass(frozen=True)
class RelationFinding:
    finding_id:str
    support:tuple[str,...]
    relation_type:str
    grounds:tuple[str,...]=()
    evidence:tuple[str,...]=()


@dataclass(frozen=True)
class RouteResult:
    route_id:str
    route_kind:str
    support:tuple[str,...]
    findings:tuple[RelationFinding,...]
    status:str="EXECUTED"
    isolation_receipt:str=""


@dataclass(frozen=True)
class ResidualJudgment:
    finding_id:str
    status:str
    grounds:tuple[str,...]=()


@dataclass(frozen=True)
class ViewRequest:
    view_id:str
    axis:str
    support:tuple[str,...]
    reason:str


@dataclass(frozen=True)
class ReconciledFinding:
    finding_id:str
    status:str
    grounds:tuple[str,...]=()


@dataclass(frozen=True)
class MultiObjectState:
    objects:tuple[FrozenObject,...]
    joint_route:RouteResult|None
    pair_routes:tuple[RouteResult,...]
    pair_synthesis:RouteResult|None
    residuals:tuple[ResidualJudgment,...]
    view_requests:tuple[ViewRequest,...]
    view_results:tuple[RouteResult,...]
    reconciliation:tuple[ReconciledFinding,...]


@dataclass(frozen=True)
class MultiObjectResult:
    status:str
    state:MultiObjectState
    blocker:str|None
    evidence:tuple[str,...]
    material_delta:bool
    recurrence_signature:tuple[str,...]=()

    @property
    def execution_truth(self)->str:
        if self.status=="CLOSED_RELATIVE":
            return "IMPLEMENTATION_EXECUTED"
        return self.status


class MultiObjectProvider(Protocol):
    def joint(
        self,
        objects:tuple[FrozenObject,...],
        *,
        route_id:str,
    )->RouteResult: ...

    def pair(
        self,
        left:FrozenObject,
        right:FrozenObject,
        *,
        route_id:str,
    )->RouteResult: ...

    def synthesize_pairs(
        self,
        pair_routes:tuple[RouteResult,...],
    )->RouteResult: ...

    def challenge_reducibility(
        self,
        joint_route:RouteResult,
        pair_routes:tuple[RouteResult,...],
        pair_synthesis:RouteResult,
    )->tuple[ResidualJudgment,...]: ...

    def triggered_views(
        self,
        objects:tuple[FrozenObject,...],
        joint_route:RouteResult,
        pair_routes:tuple[RouteResult,...],
        pair_synthesis:RouteResult,
        residuals:tuple[ResidualJudgment,...],
    )->tuple[ViewRequest,...]: ...

    def analyze_view(
        self,
        request:ViewRequest,
        objects:tuple[FrozenObject,...],
    )->RouteResult: ...

    def reconcile(
        self,
        pair_routes:tuple[RouteResult,...],
        pair_synthesis:RouteResult,
        joint_route:RouteResult,
        residuals:tuple[ResidualJudgment,...],
        view_results:tuple[RouteResult,...],
    )->tuple[ReconciledFinding,...]: ...


_REQUIRED_PROVIDER_METHODS=(
    "joint","pair","synthesize_pairs","challenge_reducibility",
    "triggered_views","analyze_view","reconcile",
)


def _empty_state(objects:tuple[FrozenObject,...]=())->MultiObjectState:
    return MultiObjectState(objects,None,(),None,(),(),(),())


def _open(
    objects:tuple[FrozenObject,...],
    blocker:str,
    *,
    state:MultiObjectState|None=None,
    evidence:Iterable[str]=(),
)->MultiObjectResult:
    return MultiObjectResult(
        "OPEN",
        state or _empty_state(objects),
        blocker,
        tuple(evidence),
        False,
    )


def _validate_objects(objects:tuple[FrozenObject,...])->str|None:
    if len(objects)<3:
        return "MULTIOBJECT_REQUIRES_AT_LEAST_THREE_OBJECTS"
    if any(not isinstance(o,FrozenObject) for o in objects):
        return "MULTIOBJECT_FROZEN_OBJECT_REQUIRED"
    ids=[o.object_id for o in objects]
    if any(not isinstance(x,str) or not x.strip() for x in ids):
        return "MULTIOBJECT_OBJECT_ID_REQUIRED"
    if len(ids)!=len(set(ids)):
        return "MULTIOBJECT_OBJECT_IDS_NOT_UNIQUE"
    for obj in objects:
        if not obj.semantic_type:
            return f"MULTIOBJECT_TYPE_REQUIRED:{obj.object_id}"
        if not obj.scope:
            return f"MULTIOBJECT_SCOPE_REQUIRED:{obj.object_id}"
        if not obj.target:
            return f"MULTIOBJECT_TARGET_REQUIRED:{obj.object_id}"
    return None


def _provider_gap(provider:Any)->tuple[str,...]:
    return tuple(
        name for name in _REQUIRED_PROVIDER_METHODS
        if not callable(getattr(provider,name,None))
    )


def _validate_route(
    route:RouteResult,
    *,
    expected_kind:str,
    expected_support:tuple[str,...],
    expected_route_id:str|None=None,
)->str|None:
    if not isinstance(route,RouteResult):
        return "MULTIOBJECT_ROUTE_RESULT_REQUIRED"
    if not isinstance(route.route_id,str) or not route.route_id.strip():
        return "MULTIOBJECT_ROUTE_ID_REQUIRED"
    if expected_route_id is not None and route.route_id!=expected_route_id:
        return f"MULTIOBJECT_ROUTE_ID_MISMATCH:{route.route_id}"
    if route.route_kind!=expected_kind:
        return f"MULTIOBJECT_ROUTE_KIND_MISMATCH:{route.route_id}"
    if (not isinstance(route.support,(tuple,list))
            or any(not isinstance(v,str) for v in route.support)
            or tuple(route.support)!=tuple(expected_support)):
        return f"MULTIOBJECT_ROUTE_SUPPORT_MISMATCH:{route.route_id}"
    if not isinstance(route.status,str) or route.status not in ROUTE_STATUSES:
        return f"MULTIOBJECT_ROUTE_STATUS_INVALID:{route.route_id}"
    if not isinstance(route.isolation_receipt,str) or not route.isolation_receipt.strip():
        return f"MULTIOBJECT_ISOLATION_RECEIPT_REQUIRED:{route.route_id}"
    if not isinstance(route.findings,(tuple,list)):
        return f"MULTIOBJECT_FINDINGS_INVALID:{route.route_id}"
    seen=set()
    for finding in route.findings:
        if not isinstance(finding,RelationFinding):
            return f"MULTIOBJECT_FINDING_REQUIRED:{route.route_id}"
        if (type(finding.finding_id) is not str or not finding.finding_id.strip()
                or finding.finding_id in seen):
            return f"MULTIOBJECT_FINDING_ID_INVALID:{route.route_id}"
        seen.add(finding.finding_id)
        if (not isinstance(finding.support,(tuple,list)) or not finding.support
                or any(not isinstance(v,str) for v in finding.support)
                or len(set(finding.support))!=len(finding.support)
                or not set(finding.support)<=set(expected_support)):
            return f"MULTIOBJECT_FINDING_SUPPORT_INVALID:{finding.finding_id}"
        if not isinstance(finding.relation_type,str) or not finding.relation_type.strip():
            return f"MULTIOBJECT_RELATION_TYPE_REQUIRED:{finding.finding_id}"
    return None


def _terminal_from_state(state:MultiObjectState)->tuple[str,str|None]:
    route_statuses=[
        r.status for r in (
            ((state.joint_route,) if state.joint_route else ())
            +state.pair_routes
            +((state.pair_synthesis,) if state.pair_synthesis else ())
            +state.view_results
        )
    ]
    recon_statuses=[r.status for r in state.reconciliation]
    residual_statuses=[r.status for r in state.residuals]

    if "CONFLICT" in route_statuses or "CONFLICT" in recon_statuses or "CONFLICT" in residual_statuses:
        return "CONFLICT","MULTIOBJECT_CONFLICT_PRESERVED"
    if (
        any(obj.open_coordinates for obj in state.objects)
        or "OPEN" in route_statuses
        or "OPEN" in recon_statuses
        or "OPEN" in residual_statuses
        or "OPEN_REDUCIBILITY" in residual_statuses
    ):
        return "OPEN","MULTIOBJECT_OPEN_PRESERVED"
    return "CLOSED_RELATIVE",None


def run_multiobject(
    objects:Iterable[FrozenObject],
    provider:MultiObjectProvider|None,
    *,
    previous_signature:tuple[str,...]|None=None,
)->MultiObjectResult:
    """Execute the recovered MultiObject orchestration against a semantic provider."""
    frozen=tuple(objects)
    blocker=_validate_objects(frozen)
    if blocker:
        return _open(frozen,blocker)

    if provider is None:
        return _open(frozen,"MULTIOBJECT_PROVIDER_REQUIRED")
    gaps=_provider_gap(provider)
    if gaps:
        return _open(frozen,"MULTIOBJECT_PROVIDER_INCOMPLETE:"+",".join(gaps))

    object_ids=tuple(o.object_id for o in frozen)
    evidence=[]

    # The full-joint route is intentionally called before any pair result exists
    # and receives only the frozen object tuple. This enforces dataflow
    # independence from same-cycle lower-order findings.
    try:
        joint=provider.joint(frozen,route_id="JOINT:"+",".join(object_ids))
    except Exception as exc:
        return _open(frozen,f"MULTIOBJECT_JOINT_PROVIDER_ERROR:{type(exc).__name__}")
    blocker=_validate_route(
        joint,
        expected_kind="FULL_JOINT",
        expected_support=object_ids,
        expected_route_id="JOINT:"+",".join(object_ids),
    )
    if blocker:
        return _open(frozen,blocker)
    evidence.append(joint.isolation_receipt)

    pair_routes=[]
    route_ids={joint.route_id}
    for left,right in combinations(frozen,2):
        support=(left.object_id,right.object_id)
        route_id="PAIR:"+left.object_id+"|"+right.object_id
        if route_id in route_ids:
            state=MultiObjectState(frozen,joint,tuple(pair_routes),None,(),(),(),())
            return _open(frozen,"MULTIOBJECT_PAIR_ROUTE_ID_COLLISION",state=state,evidence=evidence)
        try:
            route=provider.pair(left,right,route_id=route_id)
        except Exception as exc:
            state=MultiObjectState(frozen,joint,tuple(pair_routes),None,(),(),(),())
            return _open(
                frozen,
                f"MULTIOBJECT_PAIR_PROVIDER_ERROR:{route_id}:{type(exc).__name__}",
                state=state,
                evidence=evidence,
            )
        blocker=_validate_route(
            route,expected_kind="PAIR",expected_support=support,
            expected_route_id=route_id,
        )
        if blocker:
            state=MultiObjectState(frozen,joint,tuple(pair_routes),None,(),(),(),())
            return _open(frozen,blocker,state=state,evidence=evidence)
        pair_routes.append(route)
        route_ids.add(route.route_id)
        evidence.append(route.isolation_receipt)

    required_pairs={
        tuple(sorted((a.object_id,b.object_id)))
        for a,b in combinations(frozen,2)
    }
    actual_pairs={tuple(sorted(r.support)) for r in pair_routes}
    if actual_pairs!=required_pairs:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),None,(),(),(),())
        return _open(frozen,"MULTIOBJECT_PAIR_COVERAGE_INCOMPLETE",state=state,evidence=evidence)

    try:
        synthesis=provider.synthesize_pairs(tuple(pair_routes))
    except Exception as exc:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),None,(),(),(),())
        return _open(
            frozen,
            f"MULTIOBJECT_SYNTHESIS_PROVIDER_ERROR:{type(exc).__name__}",
            state=state,
            evidence=evidence,
        )
    blocker=_validate_route(
        synthesis,
        expected_kind="PAIR_SYNTHESIS",
        expected_support=object_ids,
    )
    if blocker:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),None,(),(),(),())
        return _open(frozen,blocker,state=state,evidence=evidence)
    # Synthesis is a distinct route, not an alias for the independent joint
    # route or an individual pair. Its name remains provider-defined, but it
    # cannot reuse an existing route identity.
    if synthesis.route_id in route_ids:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,(),(),(),())
        return _open(frozen,"MULTIOBJECT_SYNTHESIS_ROUTE_ID_COLLISION",state=state,evidence=evidence)
    route_ids.add(synthesis.route_id)
    evidence.append(synthesis.isolation_receipt)

    try:
        residuals=tuple(provider.challenge_reducibility(
            joint,tuple(pair_routes),synthesis
        ))
    except Exception as exc:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,(),(),(),())
        return _open(
            frozen,
            f"MULTIOBJECT_REDUCIBILITY_PROVIDER_ERROR:{type(exc).__name__}",
            state=state,
            evidence=evidence,
        )

    residual_by_id={}
    for residual in residuals:
        if not isinstance(residual,ResidualJudgment):
            state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,(),(),())
            return _open(frozen,"MULTIOBJECT_RESIDUAL_JUDGMENT_REQUIRED",state=state,evidence=evidence)
        if residual.status not in RESIDUAL_STATUSES:
            state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,(),(),())
            return _open(
                frozen,
                f"MULTIOBJECT_RESIDUAL_STATUS_INVALID:{residual.finding_id}",
                state=state,
                evidence=evidence,
            )
        if residual.finding_id in residual_by_id:
            state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,(),(),())
            return _open(
                frozen,
                f"MULTIOBJECT_DUPLICATE_RESIDUAL:{residual.finding_id}",
                state=state,
                evidence=evidence,
            )
        residual_by_id[residual.finding_id]=residual

    joint_ids={f.finding_id for f in joint.findings}
    if any(residual_by_id.get(f.finding_id) is not None
           and residual_by_id[f.finding_id].status == "HIGHER_ORDER_RESIDUAL"
           and len(f.support) < 3 for f in joint.findings):
        state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,(),(),())
        return _open(frozen,"MULTIOBJECT_HIGHER_ORDER_SUPPORT_INSUFFICIENT",state=state,evidence=evidence)
    if set(residual_by_id)!=joint_ids:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,(),(),())
        return _open(
            frozen,
            "MULTIOBJECT_REDUCIBILITY_COVERAGE_INCOMPLETE",
            state=state,
            evidence=evidence,
        )

    try:
        view_requests=tuple(provider.triggered_views(
            frozen,joint,tuple(pair_routes),synthesis,residuals
        ))
    except Exception as exc:
        state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,(),(),())
        return _open(
            frozen,
            f"MULTIOBJECT_VIEW_TRIGGER_ERROR:{type(exc).__name__}",
            state=state,
            evidence=evidence,
        )

    view_results=[]
    seen_views=set()
    for request in view_requests:
        if not isinstance(request,ViewRequest) or not request.view_id or request.view_id in seen_views:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),()
            )
            return _open(frozen,"MULTIOBJECT_VIEW_REQUEST_INVALID",state=state,evidence=evidence)
        seen_views.add(request.view_id)
        # A triggered view without a documented discriminator is not a
        # licensed branch. Empty support, axis or reason cannot establish
        # provenance, even if the provider later fabricates a VIEW receipt.
        if not request.axis or not request.reason or not request.support:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),()
            )
            return _open(frozen,"MULTIOBJECT_VIEW_PROVENANCE_REQUIRED",state=state,evidence=evidence)
        if not set(request.support)<=set(object_ids):
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),()
            )
            return _open(
                frozen,
                f"MULTIOBJECT_VIEW_SUPPORT_INVALID:{request.view_id}",
                state=state,
                evidence=evidence,
            )
        try:
            route=provider.analyze_view(request,frozen)
        except Exception as exc:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),()
            )
            return _open(
                frozen,
                f"MULTIOBJECT_VIEW_PROVIDER_ERROR:{request.view_id}:{type(exc).__name__}",
                state=state,
                evidence=evidence,
            )
        blocker=_validate_route(
            route,
            expected_kind="VIEW",
            expected_support=tuple(request.support),
            expected_route_id="VIEW:"+request.view_id,
        )
        if blocker:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),()
            )
            return _open(frozen,blocker,state=state,evidence=evidence)
        if route.route_id in route_ids:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),()
            )
            return _open(frozen,"MULTIOBJECT_VIEW_ROUTE_ID_COLLISION",state=state,evidence=evidence)
        view_results.append(route)
        route_ids.add(route.route_id)
        evidence.append(route.isolation_receipt)

    # An ID may recur as the same claim with independent evidence, but one
    # reconciliation row cannot account for two different claim identities.
    identities = {}
    for route in (joint, *pair_routes, synthesis, *view_results):
        for finding in route.findings:
            claim = (frozenset(finding.support), finding.relation_type, finding.grounds)
            if finding.finding_id in identities and identities[finding.finding_id] != claim:
                state=MultiObjectState(frozen,joint,tuple(pair_routes),synthesis,residuals,
                                       view_requests,tuple(view_results),())
                return _open(frozen,"MULTIOBJECT_FINDING_ID_CONFLICT:"+finding.finding_id,
                             state=state,evidence=evidence)
            identities[finding.finding_id] = claim

    try:
        reconciliation=tuple(provider.reconcile(
            tuple(pair_routes),synthesis,joint,residuals,tuple(view_results)
        ))
    except Exception as exc:
        state=MultiObjectState(
            frozen,joint,tuple(pair_routes),synthesis,residuals,
            view_requests,tuple(view_results),()
        )
        return _open(
            frozen,
            f"MULTIOBJECT_RECONCILIATION_PROVIDER_ERROR:{type(exc).__name__}",
            state=state,
            evidence=evidence,
        )

    recon_by_id={}
    for row in reconciliation:
        if not isinstance(row,ReconciledFinding):
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),reconciliation
            )
            return _open(frozen,"MULTIOBJECT_RECONCILIATION_ROW_REQUIRED",state=state,evidence=evidence)
        if row.status not in RECONCILIATION_STATUSES:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),reconciliation
            )
            return _open(
                frozen,
                f"MULTIOBJECT_RECONCILIATION_STATUS_INVALID:{row.finding_id}",
                state=state,
                evidence=evidence,
            )
        if row.finding_id in recon_by_id:
            state=MultiObjectState(
                frozen,joint,tuple(pair_routes),synthesis,residuals,
                view_requests,tuple(view_results),reconciliation
            )
            return _open(
                frozen,
                f"MULTIOBJECT_DUPLICATE_RECONCILIATION:{row.finding_id}",
                state=state,
                evidence=evidence,
            )
        recon_by_id[row.finding_id]=row

    # Positive pair findings must survive lower-order reconciliation.
    # NO_LICENSED_RELATION stays recorded in the pair ledger.
    material_ids={f.finding_id for f in synthesis.findings}|joint_ids
    material_ids.update(
        f.finding_id for route in pair_routes for f in route.findings
        if f.relation_type!="NO_LICENSED_RELATION"
    )
    material_ids.update(
        f.finding_id for route in view_results for f in route.findings
    )
    if not material_ids<=set(recon_by_id):
        state=MultiObjectState(
            frozen,joint,tuple(pair_routes),synthesis,residuals,
            view_requests,tuple(view_results),reconciliation
        )
        return _open(
            frozen,
            "MULTIOBJECT_RECONCILIATION_COVERAGE_INCOMPLETE",
            state=state,
            evidence=evidence,
        )

    state=MultiObjectState(
        frozen,joint,tuple(pair_routes),synthesis,residuals,
        view_requests,tuple(view_results),reconciliation
    )
    status,blocker=_terminal_from_state(state)

    # A finding ID is a locator, not a content hash. Include semantic types,
    # evidence, grounds, object packets and all typed route/judgment fields so a
    # same-ID changed result cannot be mistaken for an HF002 fixed point.
    # The versioned signature prevents accidental equivalence to the historical
    # identifier-only recurrence signatures.
    signature=("MO_SIG_V2:"+json.dumps(
        asdict(state),sort_keys=True,separators=(",",":"),
    ),)
    material_delta=previous_signature is None or signature!=tuple(previous_signature)

    return MultiObjectResult(
        status,
        state,
        blocker,
        tuple(dict.fromkeys(evidence)),
        material_delta,
        signature,
    )

class DeclaredReferenceProvider:
    """Finite relation algebra over explicit source-reference edges.

    The joint route computes from frozen objects before any pair routes exist.
    Pair routes see only their two objects. Reconciliation reconstructs joint
    direct links, common-reference groups and cyclic components from pair facts.
    No semantic dependency, causal relation or irreducible higher-order claim
    follows from a static reference.
    """
    def __init__(self, objects, source_evidence):
        self.ids=tuple(o.object_id for o in objects)
        self.source_evidence=dict(source_evidence)

    def _finding(self, prefix, support, relation, grounds):
        key=json.dumps([relation,list(support),list(grounds)],separators=(',',':'))
        return RelationFinding(prefix+':'+key,tuple(support),relation,tuple(grounds),
                               tuple(self.source_evidence[x] for x in support))

    def joint(self, objects, *, route_id):
        from Tools.architect import cyclic_components
        ids=tuple(o.object_id for o in objects)
        graph={o.object_id:tuple(o.dependencies) for o in objects}
        findings=[]
        positions = {identity: i for i, identity in enumerate(ids)}
        postings = {}
        for source in ids:
            for target in set(graph[source]):
                postings.setdefault(target, []).append(source)
            for target in sorted(set(graph[source]) & positions.keys()):
                support=tuple(sorted({source,target}, key=positions.__getitem__))
                findings.append(self._finding('JOINT',support,'DECLARED_REFERENCE',(source,target)))
        for target in sorted(postings):
            support=tuple(postings[target])
            if len(support)>1:
                findings.append(self._finding('JOINT',support,'COMMON_REFERENCE_TARGET',(target,)))
        for members in cyclic_components(graph):
            # Self-links are direct facts, not a multi-object interaction.
            if len(members)>1:
                support=tuple(x for x in ids if x in members)
                findings.append(self._finding('JOINT',support,'DECLARED_REFERENCE_CYCLE',tuple(sorted(members))))
        return RouteResult(route_id,'FULL_JOINT',ids,tuple(findings),
                           isolation_receipt='direct-frozen-reference-graph:'+json.dumps(graph,sort_keys=True))

    def pair(self,left,right,*,route_id):
        support=(left.object_id,right.object_id)
        findings=[]
        for source,target in ((left,right),(right,left)):
            if target.object_id in source.dependencies:
                findings.append(self._finding(route_id,support,'DECLARED_REFERENCE',
                                              (source.object_id,target.object_id)))
        # Self-edges are witnessed on every incident pair with singleton support.
        for obj in (left,right):
            if obj.object_id in obj.dependencies:
                findings.append(self._finding(route_id,(obj.object_id,),'DECLARED_REFERENCE',
                                              (obj.object_id,obj.object_id)))
        for target in sorted(set(left.dependencies)&set(right.dependencies)):
            findings.append(self._finding(route_id,support,'COMMON_REFERENCE_TARGET',(target,)))
        return RouteResult(route_id,'PAIR',support,tuple(findings),
                           isolation_receipt='isolated-two-object-reference-data:'+json.dumps(
                               [(o.object_id,o.dependencies) for o in (left,right)]))

    def synthesize_pairs(self,pair_routes):
        findings=tuple(f for route in pair_routes for f in route.findings)
        return RouteResult('REFERENCE-PAIR-UNION','PAIR_SYNTHESIS',self.ids,findings,
                           isolation_receipt='pair-only-reference-union:'+json.dumps([r.route_id for r in pair_routes]))

    def challenge_reducibility(self,joint_route,pair_routes,pair_synthesis):
        from Tools.architect import cyclic_components
        direct=set()
        common={}
        for f in pair_synthesis.findings:
            if f.relation_type=='DECLARED_REFERENCE':
                direct.add(f.grounds)
            elif f.relation_type=='COMMON_REFERENCE_TARGET':
                common.setdefault(f.grounds[0],set()).add(frozenset(f.support))
        graph={x:[] for x in self.ids}
        for source,target in direct:
            graph[source].append(target)
        cycles={frozenset(c) for c in cyclic_components(graph) if len(c)>1}
        results=[]
        for f in joint_route.findings:
            if f.relation_type=='DECLARED_REFERENCE':
                matches=f.grounds in direct
            elif f.relation_type=='COMMON_REFERENCE_TARGET':
                required={frozenset(p) for p in combinations(f.support,2)}
                matches=required==common.get(f.grounds[0],set())
            elif f.relation_type=='DECLARED_REFERENCE_CYCLE':
                matches=frozenset(f.support) in cycles
            else:
                matches=False
            results.append(ResidualJudgment(f.finding_id,
                'PAIRWISE_RECOVERABLE' if matches else 'OPEN_REDUCIBILITY',
                ('reconstructed from isolated pair reference facts' if matches else 'unreconstructed joint reference finding',)))
        return tuple(results)

    def triggered_views(self,*args):
        # No additional view is licensed by this explicit reference algebra.
        # Broader semantic view adequacy remains OPEN on the frozen objects.
        return ()

    def analyze_view(self,*args):
        raise ValueError('NO_DECLARED_REFERENCE_VIEW_TRIGGER')

    def reconcile(self,pair_routes,pair_synthesis,joint_route,residuals,view_results):
        return tuple(ReconciledFinding(f.finding_id,'PAIRWISE_ONLY',
                                      ('retained isolated reference witness',))
                     for f in pair_synthesis.findings)+tuple(
            ReconciledFinding(r.finding_id,'CONVERGENT' if r.status=='PAIRWISE_RECOVERABLE' else 'OPEN',r.grounds)
            for r in residuals)



@dataclass(frozen=True)
class ProjectionLevel:
    order: int
    residual_count: int
    witness: tuple[str, ...] | None
    scopes_checked: int
    scopes_total: int


@dataclass(frozen=True)
class ProjectionHierarchy:
    """Exact relative rank, or a witnessed lower bound if budget is exhausted."""
    status: str
    minimum_order: int | None
    lower_bound: int
    levels: tuple[ProjectionLevel, ...]
    universe_size: int
    work: int
    blocker: str | None = None


def analyze_projection_hierarchy(domains, allowed, *, max_universe=100_000,
                                 max_work=2_000_000):
    """Least nonempty projection arity reconstructing a complete finite relation.

    Coordinates are ordered, domain values are strings, and allowed tuples are
    the complete extensional relation, not a sample. Composition is natural
    join of projections. Scope counts refer to evaluated projections, not to
    independent semantic routes. Work counts row projections (not wall time).
    This does not replace the general provider or certify semantic adequacy.
    """
    from itertools import product
    from math import comb, prod

    if any(type(v) is not int or v < 0 for v in (max_universe, max_work)):
        raise ValueError('NONNEGATIVE_INTEGER_BUDGET_REQUIRED')
    domains, frozen_rows = _finite_relation(domains, allowed)
    n = len(domains)
    rows = set(frozen_rows)
    universe = prod(map(len, domains))
    if universe > max_universe:
        return ProjectionHierarchy('OPEN', None, 1, (), universe, 0, 'UNIVERSE_BUDGET')
    remaining = set(product(*domains)) - rows
    levels = []
    work = 0
    lower_bound = 1
    # C_(k+1) is contained in C_k, so eliminate false positives monotonically.
    # For k=n the sole projection is the given relation itself.
    for k in range(1, n + 1):
        total = comb(n, k)
        checked = 0
        if k == n:
            remaining.clear()
        else:
            for scope in combinations(range(n), k):
                if not remaining:
                    break
                cost = len(rows) + len(remaining)
                if work + cost > max_work:
                    return ProjectionHierarchy('OPEN', None, lower_bound,
                        tuple(levels), universe, work, 'PROJECTION_WORK_BUDGET')
                project = lambda row: tuple(row[i] for i in scope)
                projection = {project(row) for row in rows}
                remaining = {row for row in remaining if project(row) in projection}
                work += cost
                checked += 1
        # If no residual remains, skipped constraints cannot reintroduce it.
        witness = min(remaining) if remaining else None
        levels.append(ProjectionLevel(k, len(remaining), witness, checked, total))
        if not remaining:
            return ProjectionHierarchy('CLOSED_RELATIVE', k, k, tuple(levels), universe, work)
        lower_bound = k + 1
    raise AssertionError('full projection must reconstruct the relation')


@dataclass(frozen=True)
class AdaptiveProjectionRank:
    """Bounds on least maximum projection arity; OPEN retains proven bounds."""
    status: str
    minimum_order: int | None
    lower_bound: int
    upper_bound: int
    witness: tuple[str, ...] | None
    forbidden_checked: int
    forbidden_total: int
    work: int
    blocker: str | None = None


def _finite_relation(domains, allowed):
    """Validate and freeze a complete declared finite extensional relation."""
    if not isinstance(domains, (tuple, list)) or len(domains) < 3:
        raise ValueError('AT_LEAST_THREE_ORDERED_DOMAINS_REQUIRED')
    if any(not isinstance(d, (tuple, list)) or not d or
           any(type(x) is not str for x in d) or len(set(d)) != len(d) for d in domains):
        raise ValueError('DISTINCT_STRING_DOMAIN_VALUES_REQUIRED')
    domains = tuple(tuple(d) for d in domains)
    if not isinstance(allowed, (tuple, list, set, frozenset)):
        raise ValueError('FINITE_RELATION_REQUIRED')
    sets = tuple(map(set, domains))
    rows = set()
    for row in allowed:
        if (not isinstance(row, (tuple, list)) or len(row) != len(domains) or
                any(type(x) is not str or x not in sets[i] for i, x in enumerate(row))):
            raise ValueError('RELATION_ROW_OUTSIDE_DOMAIN')
        rows.add(tuple(row))
    return domains, tuple(sorted(rows))


def analyze_adaptive_projection_rank(domains, allowed, *, max_universe=100_000,
                                     max_work=2_000_000):
    """Witness-directed rank by bounded hitting-set decision, not full subset enumeration.

    Work units: coordinate comparisons constructing mismatch masks, and
    mask inspections in search. Full-scope identity gives a safe upper bound.
    No missing forbidden tuple is silently treated as checked. This is not a
    universal semantic relation generator or a claim of polynomial complexity.
    """
    from itertools import product
    from math import prod
    if any(type(v) is not int or v < 0 for v in (max_universe, max_work)):
        raise ValueError('NONNEGATIVE_INTEGER_BUDGET_REQUIRED')
    domains, rows = _finite_relation(domains, allowed)
    n = len(domains)
    size = prod(map(len, domains))
    total = size - len(rows)
    lower, upper, checked, work, witness = 1, n, 0, 0, None
    def outcome(status, blocker=None):
        return AdaptiveProjectionRank(status, lower if status == 'CLOSED_RELATIVE' else None,
                                      lower, upper, witness, checked, total, work, blocker)
    if not total or not rows:
        # All tuples or no tuples: unary projections suffice exactly.
        upper = 1
        checked = total
        return outcome('CLOSED_RELATIVE')
    if size > max_universe:
        return outcome('OPEN', 'UNIVERSE_BUDGET')
    class Budget(Exception):
        pass
    def charge(amount=1):
        nonlocal work
        if work + amount > max_work:
            raise Budget
        work += amount
    def hit_possible(masks, limit):
        # Iterative branching avoids recursion-depth dependence. A state is
        # the coordinates already chosen. Branch on one unhit mismatch set.
        stack = [0]
        seen = set()
        while stack:
            selected = stack.pop()
            charge()
            if selected in seen:
                continue
            seen.add(selected)
            unhit = None
            for mask in masks:
                charge()
                if not selected & mask:
                    unhit = mask
                    break
            if unhit is None:
                return True
            if selected.bit_count() == limit:
                continue
            while unhit:
                bit = unhit & -unhit
                unhit ^= bit
                stack.append(selected | bit)
        return False
    rowset = set(rows)
    try:
        for row in product(*domains):
            charge()  # budget universe scan as well as actual searches
            if row in rowset:
                continue
            masks = set()
            for good in rows:
                charge(n)
                mismatch_coordinates = (i for i in range(n) if row[i] != good[i])
                masks.add(sum(1 << i for i in mismatch_coordinates))
            ordered = tuple(sorted(masks, key=lambda m: (m.bit_count(), m)))
            # Ask only whether this row needs more than the largest already
            # proved order. Failed decisions are rigorous lower witnesses.
            while lower < n and not hit_possible(ordered, lower):
                lower += 1
                witness = row
            checked += 1
            if lower == n:
                # Lower and universal upper meet; remaining rows cannot raise rank.
                return outcome('CLOSED_RELATIVE')
    except Budget:
        return outcome('OPEN', 'ADAPTIVE_WORK_BUDGET')
    upper = lower
    return outcome('CLOSED_RELATIVE')


class FiniteRelationProvider:
    """Exact declared-table provider for the existing seven-method interface.

    Joint and pair routes are dataflow-isolated computations from the same
    immutable table, not independent sources of empirical/semantic evidence.
    The caller explicitly attests table completeness and supplies provenance.
    """
    def __init__(self, objects, domains, allowed, *, complete, source_evidence,
                 max_universe=100_000, max_work=2_000_000):
        from hashlib import sha256
        from math import prod
        self.objects = tuple(objects)
        if _validate_objects(self.objects):
            raise ValueError('VALID_FROZEN_OBJECTS_REQUIRED')
        if complete is not True or not isinstance(source_evidence, str) or not source_evidence.strip():
            raise ValueError('COMPLETE_DECLARED_RELATION_AND_PROVENANCE_REQUIRED')
        if any(type(v) is not int or v < 0 for v in (max_universe, max_work)):
            raise ValueError('NONNEGATIVE_INTEGER_BUDGET_REQUIRED')
        self.domains, self.rows = _finite_relation(domains, allowed)
        self.ids = tuple(o.object_id for o in self.objects)
        if len(self.ids) != len(self.domains):
            raise ValueError('OBJECT_DOMAIN_ARITY_MISMATCH')
        self.source_evidence = source_evidence
        self.max_universe, self.max_work = max_universe, max_work
        self.size = prod(map(len, self.domains))
        self.digest = sha256(json.dumps([self.ids, self.domains, self.rows], separators=(',', ':')).encode()).hexdigest()

    def _finding(self, key, support, kind, grounds):
        return RelationFinding(key, tuple(support), kind, tuple(grounds),
                               (self.source_evidence, 'table-sha256:'+self.digest))

    def joint(self, objects, *, route_id):
        if tuple(objects) != self.objects:
            raise ValueError('FROZEN_OBJECTS_CHANGED')
        f = self._finding('FINITE:JOINT', self.ids, 'COMPLETE_DECLARED_RELATION',
                          (self.digest, str(len(self.rows))))
        return RouteResult(route_id, 'FULL_JOINT', self.ids, (f,),
                           isolation_receipt='direct-declared-table:'+self.digest)

    def pair(self, left, right, *, route_id):
        i, j = self.objects.index(left), self.objects.index(right)
        support = (left.object_id, right.object_id)
        if len(self.rows)*2 > self.max_work:
            return RouteResult(route_id, 'PAIR', support, (), 'OPEN',
                               'pair-projection-budget:'+self.digest)
        data = sorted({(r[i], r[j]) for r in self.rows})
        f = self._finding(route_id+':PROJECTION', support, 'DECLARED_PAIR_PROJECTION',
                          (json.dumps(data, separators=(',', ':')),))
        return RouteResult(route_id, 'PAIR', support, (f,),
                           isolation_receipt='direct-pair-projection:'+self.digest+':'+str((i,j)))

    def synthesize_pairs(self, pair_routes):
        from itertools import product
        from math import comb
        # Only the admitted pair ledger determines the composed relation.
        # Domain metadata is shared; joint findings and full table rows are not read here.
        if (len(pair_routes) != comb(len(self.ids), 2) or
                any(r.status != 'EXECUTED' or len(r.findings) != 1 for r in pair_routes) or
                self.size > self.max_universe or
                self.size * len(pair_routes) > self.max_work):
            return RouteResult('FINITE:SYNTHESIS', 'PAIR_SYNTHESIS', self.ids, (), 'OPEN',
                               'pair-ledger-or-join-budget:'+self.digest)
        projections = [(tuple(self.ids.index(x) for x in r.support),
                        {tuple(a) for a in json.loads(r.findings[0].grounds[0])}) for r in pair_routes]
        # Natural join: each tuple satisfies every declared pair projection.
        def in_pair_join(row):
            return all(tuple(row[i] for i in scope) in allowed
                       for scope, allowed in projections)
        join_cardinality = sum(in_pair_join(row) for row in product(*self.domains))
        f = self._finding('FINITE:PAIR_JOIN', self.ids, 'PAIR_PROJECTION_JOIN', (str(join_cardinality),))
        return RouteResult('FINITE:SYNTHESIS', 'PAIR_SYNTHESIS', self.ids, (f,),
                           isolation_receipt='pair-ledger-natural-join:'+self.digest)

    def challenge_reducibility(self, joint_route, pair_routes, pair_synthesis):
        if pair_synthesis.status != 'EXECUTED':
            status, grounds = 'OPEN_REDUCIBILITY', ('PAIR_JOIN_NOT_ESTABLISHED',)
        else:
            extra = int(pair_synthesis.findings[0].grounds[0]) - len(self.rows)
            # R is contained in its pair join by construction, so exact counts suffice.
            status = 'HIGHER_ORDER_RESIDUAL' if extra > 0 else 'PAIRWISE_RECOVERABLE' if extra == 0 else 'CONFLICT'
            grounds = ('PAIR_JOIN_EXCESS:'+str(extra),)
        return (ResidualJudgment(joint_route.findings[0].finding_id, status, grounds),)

    def triggered_views(self, objects, joint_route, pair_routes, pair_synthesis, residuals):
        if residuals[0].status not in ('HIGHER_ORDER_RESIDUAL', 'PAIRWISE_RECOVERABLE'):
            return ()
        return (ViewRequest('FINITE_RANK', 'ARITY', self.ids,
                            'resolve minimum projection arity beyond binary classification'),)

    def analyze_view(self, request, objects):
        rank = analyze_adaptive_projection_rank(self.domains, self.rows,
                                                max_universe=self.max_universe, max_work=self.max_work)
        f = self._finding('FINITE:RANK', self.ids, 'PROJECTION_RANK',
                          (json.dumps(asdict(rank), sort_keys=True, separators=(',', ':')),))
        return RouteResult('VIEW:'+request.view_id, 'VIEW', self.ids, (f,),
                           'EXECUTED' if rank.status == 'CLOSED_RELATIVE' else 'OPEN',
                           'witness-directed-hitting-set:'+self.digest)

    def reconcile(self, pair_routes, pair_synthesis, joint_route, residuals, view_results):
        mapping = {'HIGHER_ORDER_RESIDUAL':'JOINT_ONLY', 'PAIRWISE_RECOVERABLE':'CONVERGENT',
                   'OPEN_REDUCIBILITY':'OPEN', 'CONFLICT':'CONFLICT'}
        result = [ReconciledFinding(residuals[0].finding_id, mapping[residuals[0].status], residuals[0].grounds)]
        for route in (*pair_routes, pair_synthesis, *view_results):
            for f in route.findings:
                status = 'OPEN' if route.status == 'OPEN' else 'REFINEMENT'
                if f.relation_type == 'PROJECTION_RANK':
                    rank = json.loads(f.grounds[0])
                    order = rank['minimum_order']
                    if order is not None and ((order <= 2) != (residuals[0].status == 'PAIRWISE_RECOVERABLE')):
                        status = 'CONFLICT'
                result.append(ReconciledFinding(f.finding_id, status, f.grounds))
        return tuple(result)


@dataclass(frozen=True)
class SemanticLiteral:
    """A caller-defined proposition; negative is explicit, not negation by failure."""
    atom: str
    positive: bool = True


@dataclass(frozen=True)
class SemanticSource:
    object_id: str
    text: str


@dataclass(frozen=True)
class SemanticSpan:
    object_id: str
    start: int
    end: int
    quote: str


@dataclass(frozen=True)
class SemanticFact:
    fact_id: str
    literal: SemanticLiteral
    evidence: tuple[SemanticSpan, ...]


@dataclass(frozen=True)
class SemanticRule:
    rule_id: str
    premises: tuple[SemanticLiteral, ...]
    conclusion: SemanticLiteral
    evidence: tuple[SemanticSpan, ...]


class EvidenceRuleProvider:
    """Finite explicit signed Horn ledger with source-checked proof provenance.

    Text interpretation, atom identity, rule validity and domain completeness
    are host admissions, not consequences of matching quotes. No implicit
    negation, explosion, probabilistic or causal inference is licensed.
    Pair/joint routes use independent computations over the same ledger.
    """
    def __init__(self, objects, sources, facts, rules, *, complete, max_work=200_000):
        from hashlib import sha256
        self.objects = tuple(objects)
        if _validate_objects(self.objects):
            raise ValueError('VALID_FROZEN_OBJECTS_REQUIRED')
        if type(complete) is not bool or type(max_work) is not int or max_work < 0:
            raise ValueError('EXPLICIT_COMPLETENESS_AND_NONNEGATIVE_BUDGET_REQUIRED')
        self.complete, self.max_work = complete, max_work
        self.ids = tuple(o.object_id for o in self.objects)
        self._order = {x:i for i,x in enumerate(self.ids)}
        sources = tuple(sources)
        if (any(not isinstance(s, SemanticSource) or type(s.text) is not str
                or type(s.object_id) is not str for s in sources)
                or len(sources) != len(self.ids) or {s.object_id for s in sources} != set(self.ids)):
            raise ValueError('ONE_SOURCE_PER_FROZEN_OBJECT_REQUIRED')
        self._sources = {s.object_id:s.text for s in sources}
        self._digests = {i:sha256(t.encode('utf-8')).hexdigest() for i,t in self._sources.items()}
        self.facts, self.rules = tuple(facts), tuple(rules)
        self._entries = {}
        if any(not isinstance(f,SemanticFact) for f in self.facts) or any(not isinstance(r,SemanticRule) for r in self.rules):
            raise ValueError('FACT_RULE_LEDGER_TYPE_MISMATCH')
        for entry in (*self.facts, *self.rules):
            if isinstance(entry, SemanticFact):
                key, literals = entry.fact_id, (entry.literal,)
            else:
                if type(entry.premises) is not tuple or not entry.premises:
                    raise ValueError('NONEMPTY_RULE_PREMISES_REQUIRED')
                key, literals = entry.rule_id, (*entry.premises, entry.conclusion)
            if type(key) is not str or not key.strip() or key in self._entries:
                raise ValueError('UNIQUE_LEDGER_ID_REQUIRED')
            if any(not isinstance(l, SemanticLiteral) or type(l.atom) is not str
                   or not l.atom.strip() or type(l.positive) is not bool for l in literals):
                raise ValueError('TYPED_LITERAL_REQUIRED')
            if type(entry.evidence) is not tuple or not entry.evidence:
                raise ValueError('NONEMPTY_SOURCE_EVIDENCE_REQUIRED')
            for s in entry.evidence:
                if (not isinstance(s, SemanticSpan) or type(s.object_id) is not str
                        or s.object_id not in self._sources or type(s.start) is not int
                        or type(s.end) is not int or type(s.quote) is not str
                        or not s.quote.strip() or not 0 <= s.start < s.end <= len(self._sources[s.object_id])
                        or self._sources[s.object_id][s.start:s.end] != s.quote):
                    raise ValueError('INVALID_SOURCE_SPAN:'+key)
            self._entries[key] = entry

    def _support(self, entry):
        return frozenset(s.object_id for s in entry.evidence)

    def _ordered(self, support):
        return tuple(sorted(support, key=self._order.__getitem__))

    def _receipt(self, keys, scope):
        from hashlib import sha256
        data = [tuple((i,self._digests[i]) for i in self._ordered(scope)),
                [asdict(self._entries[k]) for k in sorted(keys)]]
        return sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest()

    def _close(self, seeds, rules):
        """Maintain one proof witness per inclusion-minimal object support.

        Returns a sound partial proof ledger on work exhaustion. The work limit
        counts seed admissions, rule visits and premise-support combinations.
        """
        from itertools import product
        known = {}  # literal -> {frozenset(object IDs): frozenset(entry IDs)}
        work = 0
        def charge():
            nonlocal work
            if work >= self.max_work:
                return False
            work += 1
            return True
        def admit(literal, support, proof):
            row = known.setdefault(literal,{})
            if any(old <= support for old in row):
                return False
            for old in tuple(row):
                if support < old:
                    del row[old]
            row[support] = proof
            return True
        for literal,support,proof in seeds:
            if not charge():
                return known,False,work
            admit(literal,support,proof)
        changed = True
        while changed:
            changed = False
            for rule in rules:
                if not charge():
                    return known,False,work
                choices = [tuple(known.get(p,{}).items()) for p in rule.premises]
                if not all(choices):
                    continue
                for witnesses in product(*choices):
                    if not charge():
                        return known,False,work
                    support = self._support(rule).union(*(s for s,_ in witnesses))
                    proof = frozenset((rule.rule_id,)).union(*(p for _,p in witnesses))
                    changed |= admit(rule.conclusion,support,proof)
        return known,True,work

    def _finding(self, literal, support, proof):
        ordered = self._ordered(support)
        grounds = (literal.atom, 'POSITIVE' if literal.positive else 'NEGATIVE')
        key = 'SEMANTIC:'+json.dumps([grounds,ordered],separators=(',',':'))
        # Each proof entry has its own source coordinates and snapshot digest.
        evidence = []
        for entry_id in sorted(proof):
            entry = self._entries[entry_id]
            evidence.append('entry:'+entry_id)
            evidence.extend('span:'+json.dumps([entry_id,s.object_id,s.start,s.end,
                self._digests[s.object_id]],separators=(',',':')) for s in entry.evidence)
        return RelationFinding(key,ordered,'DECLARED_SEMANTIC_LITERAL',grounds,tuple(evidence))

    @staticmethod
    def _literal(finding):
        return SemanticLiteral(finding.grounds[0],finding.grounds[1]=='POSITIVE')

    @staticmethod
    def _proof(finding):
        return frozenset(e[6:] for e in finding.evidence if e.startswith('entry:'))

    def verify_finding(self, finding):
        """Replay a proof against its named admitted entries; not a semantic truth test."""
        try:
            if not isinstance(finding, RelationFinding) or len(finding.grounds)!=2 or finding.grounds[1] not in ('POSITIVE','NEGATIVE'):
                return False
            literal=self._literal(finding)
            proof=self._proof(finding)
            if not proof or not proof<=self._entries.keys():
                return False
            entries=tuple(self._entries[k] for k in sorted(proof))
            scope=frozenset().union(*(self._support(e) for e in entries))
            if finding != self._finding(literal,scope,proof):
                return False
            known={e.literal for e in entries if isinstance(e,SemanticFact)}
            rules=tuple(e for e in entries if isinstance(e,SemanticRule))
            while True:
                derived={r.conclusion for r in rules if set(r.premises)<=known}
                if derived<=known:
                    return literal in known
                known|=derived
        except (KeyError,TypeError,ValueError,AttributeError):
            return False

    def _route(self, route_id, kind, scope, seeds, rules, receipt, *, upstream_complete=True):
        known, fixed_point, work = self._close(seeds,rules)
        findings = tuple(self._finding(literal,support,proof)
            for literal, supports in sorted(known.items(), key=lambda x:(x[0].atom,x[0].positive))
            for support,proof in sorted(supports.items(), key=lambda x:self._ordered(x[0])))
        status = 'EXECUTED' if fixed_point and upstream_complete and self.complete else 'OPEN'
        if any(SemanticLiteral(l.atom,not l.positive) in known for l in known):
            status = 'CONFLICT'
        return RouteResult(route_id,kind,tuple(scope),findings,status,
            receipt+':work='+str(work)+':fixed_point='+str(fixed_point)+':declared_complete='+str(self.complete))

    def _raw_route(self, route_id, kind, scope):
        admitted = frozenset(scope)
        facts = tuple(f for f in self.facts if self._support(f)<=admitted)
        rules = tuple(r for r in self.rules if self._support(r)<=admitted)
        seeds = ((f.literal,self._support(f),frozenset((f.fact_id,))) for f in facts)
        receipt = 'direct-admitted-ledger:'+self._receipt([f.fact_id for f in facts]+[r.rule_id for r in rules],admitted)
        return self._route(route_id,kind,scope,seeds,rules,receipt)

    def joint(self, objects, *, route_id):
        if tuple(objects) != self.objects:
            raise ValueError('FROZEN_OBJECTS_CHANGED')
        return self._raw_route(route_id,'FULL_JOINT',self.ids)

    def pair(self, left, right, *, route_id):
        if left not in self.objects or right not in self.objects or left==right:
            raise ValueError('FROZEN_PAIR_REQUIRED')
        return self._raw_route(route_id,'PAIR',(left.object_id,right.object_id))

    def synthesize_pairs(self, pair_routes):
        from hashlib import sha256
        # Consume only pair proofs, plus explicitly admitted lower-order rules.
        # No joint findings or raw joint facts enter this computation.
        scopes = tuple(frozenset(r.support) for r in pair_routes)
        rules = tuple(r for r in self.rules if any(self._support(r)<=s for s in scopes))
        seeds = ((self._literal(f),frozenset(f.support),self._proof(f))
                 for r in pair_routes for f in r.findings)
        receipt = 'pair-ledger-and-lower-order-rules:'+sha256(json.dumps(
            [[asdict(r) for r in pair_routes],[asdict(r) for r in rules]],sort_keys=True).encode()).hexdigest()
        complete = (set(scopes)=={frozenset(p) for p in combinations(self.ids,2)}
                    and len(scopes)==len(set(scopes)) and all(r.status=='EXECUTED' for r in pair_routes))
        return self._route('SEMANTIC:PAIR_CLOSURE','PAIR_SYNTHESIS',self.ids,seeds,rules,receipt,
                           upstream_complete=complete)

    def challenge_reducibility(self, joint_route, pair_routes, pair_synthesis):
        lower = pair_synthesis.findings
        universe = (*joint_route.findings,*lower,*(f for r in pair_routes for f in r.findings))
        literals = {self._literal(f) for f in universe}
        results = []
        for f in joint_route.findings:
            l = self._literal(f)
            match = next((p for p in lower if self._literal(p)==l and set(p.support)<=set(f.support)),None)
            if SemanticLiteral(l.atom,not l.positive) in literals:
                status,grounds = 'CONFLICT',('opposite signed claims retained',)
            elif match:
                status,grounds = 'PAIRWISE_RECOVERABLE',('lower-order proof:'+match.finding_id,*match.evidence)
            elif joint_route.status=='EXECUTED' and pair_synthesis.status=='EXECUTED' and len(f.support)>=3:
                status,grounds = 'HIGHER_ORDER_RESIDUAL',('not recoverable on declared pair-rule basis; minimal joint support',*f.evidence)
            else:
                status,grounds = 'OPEN_REDUCIBILITY',('incomplete or insufficient support; no irreducibility claim',)
            results.append(ResidualJudgment(f.finding_id,status,grounds))
        return tuple(results)

    def triggered_views(self, *args):
        # Exact support antichains already encode admitted member-removal tests.
        # No unlicensed semantic modifier or new source inference is supplied.
        return ()

    def analyze_view(self, *args):
        raise ValueError('NO_ADMITTED_SEMANTIC_VIEW_TRIGGER')

    def reconcile(self, pair_routes, pair_synthesis, joint_route, residuals, view_results):
        joint = {f.finding_id:f for f in joint_route.findings}
        lower = {f.finding_id:f for f in pair_synthesis.findings}
        material = {f.finding_id:f for r in pair_routes for f in r.findings}
        material.update(lower); material.update(joint)
        literals = {self._literal(f) for f in material.values()}
        residual = {r.finding_id:r for r in residuals}
        rows=[]
        for key,f in material.items():
            l=self._literal(f)
            if SemanticLiteral(l.atom,not l.positive) in literals:
                status, grounds='CONFLICT',('both polarities explicitly supported',)
            elif key in residual:
                r=residual[key]
                status={'PAIRWISE_RECOVERABLE':'CONVERGENT','HIGHER_ORDER_RESIDUAL':'JOINT_ONLY',
                        'CONFLICT':'CONFLICT','OPEN_REDUCIBILITY':'OPEN'}[r.status]
                grounds=r.grounds
            elif any(self._literal(j)==l and set(j.support)<=set(f.support) for j in joint.values()):
                status, grounds='REFINEMENT',('joint proof has equal or smaller support',)
            else:
                status,grounds='OPEN',('pair proof not recovered in joint route; inspect coverage',)
            rows.append(ReconciledFinding(key,status,grounds))
        return tuple(rows)

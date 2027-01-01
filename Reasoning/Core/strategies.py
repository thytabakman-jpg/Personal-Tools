"""Job-relative collaboration guidance, not a capability registry or a fixed workflow.

The host identifies evidenced needs after each result and binds a real application
with its admitted arguments. Core only filters/ranks opportunities and transports
actual calls. Tool-specific judgments and evidence remain with their owners.
"""
from dataclasses import dataclass, replace
from copy import deepcopy
import json
from Core.collaboration import Application, SupportRequest


@dataclass(frozen=True)
class Opportunity:
    need: str
    family: str
    operation: str
    contribution: str


# Each entry is a distinct question the owner can ask a specialist. Operations
# are documented suggestions, not inferred availability or mandatory imports.
_DATA = {
'Architect': '''purpose|Goal|recover_goal_frame|Recover the frozen job and protected scope
ownership|Requirements|recover|Distinguish actual obligations from preferences
relationships|Multi-Object|run_multiobject|Compare cross-unit references and interactions
complexity|Show Me the Math|load_bearing_closure|Analyze graph and algorithm complexity
failure|Root Cause|run_root_cause|Distinguish structural symptom from causal mechanism
successors|Raise the Ceiling|run_raise_the_ceiling|Compare preserving architectural alternatives
preservation|Verify|verify_hierarchy|Check independent structural preservation witnesses
identity|Name|select_name|Compare names for newly separated structural units''',
'Goal': '''authority|Requirements|recover|Recover attributed demands and exclusions
observations|Observe|observe|Collect evidence of the actual state
relationships|Multi-Object|run_multiobject|Compare competing goals and dependencies
structure|Architect|audit_declared_ownership|Map goal ownership and supporting jobs
progress|Verify|verify_completion|Distinguish outcome evidence from activity
ambiguity|Question|select|Identify worthwhile unresolved intent questions
alternatives|Raise the Ceiling|run_raise_the_ceiling|Compare goal-preserving improvements
terminology|Prose|audit_load_bearing_words|Expose undefined terms in the declared goal
learning|Pedagogy|review_instructional_alignment|Compare learning outcomes with declared activities''',
'Plan': '''purpose|Goal|recover_goal_frame|Recover intended outcomes and constraints
portfolio|Goal|audit_goal_portfolio|Expose unreviewed or conflicting goal pairs
structure|Architect|declared_dependency_predecessors|Identify dependency order and ownership
cost|Show Me the Math|discover_finite|Model resource and scheduling tradeoffs
availability|Currentness|assess_manifest|Check relevant route evidence freshness
alternatives|Multi-Object|run_multiobject|Compare routes and cross-plan conflicts
execution|Project Manager|frontier|Identify actionable work and blockers
coverage|Verify|verify_completion|Challenge completion criteria and residuals
improvement|Raise the Ceiling|run_raise_the_ceiling|Compare feasible preserving plans
solution_effects|Solve|solve|Compare declared solution effects and protections
transfer|Transfer|assess|Assess whether an existing work product fits a different destination job''',
'Multi-Object': '''purpose|Goal|recover_goal_frame|Clarify shared and distinct jobs
structure|Architect|static_source_relationships|Extract structural references
mathematics|Show Me the Math|discover_finite|Find higher-order mathematical relations
observations|Observe|observe|Capture independently attributed object properties
conflict|Reconcile|reconcile_revisions|Preserve incompatible coordinate assertions
coverage|Verify|verify|Challenge relation witnesses and completeness
duplicates|Consolidate|run_consolidate|Group exact duplicate representations without erasing incident relations
improvement|Raise the Ceiling|run_raise_the_ceiling|Compare informative projections''',
'Show Me the Math': '''purpose|Goal|recover_goal_frame|Identify the mathematical job and protections
structure|Architect|static_source_relationships|Locate load-bearing code and dependencies
relations|Multi-Object|analyze_projection_hierarchy|Identify irreducible higher-order relations
observations|Observe|observe|Capture benchmark and counterexample inputs
alternatives|Raise the Ceiling|run_raise_the_ceiling|Compare equivalent computational representations
repair|Repair|run_repair|Construct bounded implementation candidates
proof|Verify|verify|Check independent equivalence witnesses''',
'Raise the Ceiling': '''purpose|Goal|recover_goal_frame|Freeze the actual improvement objective
structure|Architect|audit_declared_ownership|Locate the appropriate owner for improvements
alternatives|Multi-Object|run_multiobject|Expose complementary and conflicting possibilities
mathematics|Show Me the Math|discover_finite|Quantify gains and tradeoffs
failure|Root Cause|run_root_cause|Find mechanisms that constrain the current ceiling
mechanism_interaction|Root Cause|audit_mechanism_sets|Compare declared failing configurations without assuming causality
implementation|Plan|run_plan|Translate a qualified gain into feasible work
proof|Verify|verify|Challenge gain and preservation evidence''',
'Verify': '''purpose|Goal|recover_goal_frame|Recover the claim being verified
goal_evidence|Goal|audit_goal_evidence|Classify admitted outcome witnesses against their current basis
obligations|Requirements|recover|Identify actual acceptance obligations
freshness|Currentness|assess_manifest|Check evidence basis and staleness
observations|Observe|observe|Collect independent outcome evidence
structure|Architect|audit_handoffs|Locate missing coverage and evidence ownership
conflict|Reconcile|reconcile_revisions|Compare contradictory witnesses
mathematics|Show Me the Math|assess|Test formal claims and counterexamples''',
'Repair': '''failure|Root Cause|run_root_cause|Locate causes rather than symptoms
intervention|Root Cause|audit_interventions|Separate compensation from declared removal evidence
purpose|Goal|recover_goal_frame|Freeze the behaviour to preserve
structure|Architect|audit_declared_ownership|Locate the correct repair boundary
alternatives|Solve|solve|Compare candidate fixes and protected effects
mathematics|Show Me the Math|discover_finite|Test equivalent simpler implementations
freshness|Currentness|assess_manifest|Prevent repair against stale source
proof|Verify|verify_population_change|Check repairs and regressions''',
'Root Cause': '''purpose|Goal|recover_goal_frame|Clarify the actual failure and intended outcome
observations|Observe|observe|Collect baseline and contrasting evidence
relationships|Multi-Object|run_multiobject|Compare cases, symptoms and interacting factors
structure|Architect|declared_dependency_predecessors|Locate propagation pathways
mathematics|Show Me the Math|discover_finite|Test explanatory predictions
conflict|Reconcile|reconcile_revisions|Retain competing explanations
proof|Verify|verify|Challenge causal and recurrence witnesses''',
'Pedagogy': '''purpose|Goal|recover_goal_frame|Clarify learner outcomes and context
observations|Observe|observe|Gather learner and interaction evidence
structure|Architect|audit_hierarchy|Organize concepts and prerequisite progression
relationships|Multi-Object|run_multiobject|Compare explanations and misconceptions
mathematics|Show Me the Math|assess_render_trace|Check quantitative or visual accuracy
language|Prose|assess_voice|Improve reader-facing clarity
language|Prose|audit_load_bearing_words|Examine ambiguous educational terminology
naming|Name|select_name|Compare concept names against identity and neighbouring labels
repair|Repair|run_repair|Correct evidenced defects while protecting approved design elements
improvement|Raise the Ceiling|run_raise_the_ceiling|Compare teaching alternatives
proof|Verify|verify_population_change|Check learning-oriented preservation evidence''',
'Currentness': '''observations|Observe|observe|Capture dated state and version evidence
relationships|Multi-Object|run_multiobject|Compare live, canonical and portable artifacts
structure|Architect|declared_dependency_predecessors|Find downstream staleness propagation
conflict|Reconcile|reconcile_revisions|Compare concurrent revisions
integrity|Integrity|run_integrity|Check missing or orphaned evidence
proof|Verify|verify|Confirm source identity and coverage
execution|Plan|run_plan|Choose bounded refresh and recovery work''',
'Requirements': '''purpose|Goal|recover_goal_frame|Distinguish outcomes from constraints
ambiguity|Question|select|Resolve material uncertainty
observations|Observe|observe|Collect attributed statements
conflict|Reconcile|reconcile_revisions|Retain incompatible requirements
structure|Architect|audit_declared_ownership|Assign responsibility without changing authority
relationships|Multi-Object|run_multiobject|Compare constraints across objects
proof|Verify|verify|Check inventory coverage''',
'Observe': '''purpose|Goal|recover_goal_frame|Choose the observation target
ambiguity|Question|select|Select informative observations
freshness|Currentness|assess_manifest|Check basis and provenance
relationships|Multi-Object|run_multiobject|Compare observation perspectives
conflict|Reconcile|reconcile_revisions|Preserve disagreement rather than overwrite it
mathematics|Show Me the Math|minimax_query|Choose informative quantitative probes
proof|Verify|verify|Check observation coverage and independence
qualified_inference|Local AI|consult|Obtain a bounded inference only from an admitted qualified transport''',
'Consolidate': '''purpose|Goal|recover_goal_frame|Recover the distinct jobs to preserve
relationships|Multi-Object|run_multiobject|Compare duplicates and unique content
structure|Architect|audit_declared_ownership|Choose the canonical owner
freshness|Currentness|assess_manifest|Reconcile current versions before consolidation
integrity|Integrity|run_integrity|Find orphaned content and missing links
conflict|Reconcile|reconcile_revisions|Preserve substantive disagreements
proof|Verify|verify|Check exact content and provenance retention''',
'Integrity': '''purpose|Goal|recover_goal_frame|Establish the object and integrity scope
structure|Architect|static_source_relationships|Locate reference and ownership boundaries
relationships|Multi-Object|run_multiobject|Compare cross-object link obligations
freshness|Currentness|assess_manifest|Check stale reference evidence
failure|Root Cause|run_root_cause|Identify recurring integrity mechanisms
recurrence|Root Cause|audit_recurrence|Distinguish repeated failures from missing or stale observations
repair|Repair|run_repair|Propose narrowly qualified corrections
proof|Verify|verify|Check admitted coverage and residuals''',
'Knowledge Web Explorer': '''purpose|Goal|recover_goal_frame|Define knowledge discovery scope
retrieval|Search|search|Find relevant declared corpus evidence
structure|Architect|static_source_relationships|Extract links and dependency structure
relationships|Multi-Object|run_multiobject|Compare semantic nodes and reference patterns
integrity|Integrity|run_integrity|Identify missing targets and orphaned nodes
freshness|Currentness|assess_manifest|Check stale graph inputs
proof|Verify|verify|Validate navigation evidence''',
'Local AI': '''purpose|Goal|recover_goal_frame|Recover workload and success criteria
availability|Currentness|assess_manifest|Check local model and host qualification
cost|Show Me the Math|discover_finite|Compare resource and latency measurements
structure|Architect|audit_route_complexity|Separate host, model and orchestration responsibilities
alternatives|Plan|assess_route_fit|Compare qualified execution routes
observations|Observe|observe_execution|Capture actual execution evidence
proof|Verify|verify|Check capability and output qualification''',
'Name': '''purpose|Goal|recover_goal_frame|Recover governing identity and purpose
relationships|Multi-Object|run_multiobject|Compare identities and naming collisions
structure|Architect|audit_hierarchy|Check hierarchy and placement meaning
language|Prose|assess|Check clarity and conventions
obligations|Requirements|recover|Recover user naming constraints
freshness|Currentness|assess_manifest|Check occupied-name inventory basis
proof|Verify|verify|Check collision and identity witnesses''',
'Project Manager': '''purpose|Goal|audit_goal_progress|Distinguish outcome progress from task activity
work_relevance|Goal|audit_goal_trace|Expose unlinked work and uncovered outcomes
structure|Architect|declared_dependency_predecessors|Identify dependency and ownership issues
execution|Plan|dependency_phases|Compute actionable work groups
freshness|Currentness|assess_manifest|Detect stale completion evidence
failure|Root Cause|run_root_cause|Investigate recurring blockage
conflict|Reconcile|reconcile_revisions|Compare conflicting work states
proof|Verify|verify_completion|Challenge claimed completion''',
'Prose': '''purpose|Goal|recover_goal_frame|Clarify communicative objective and audience
obligations|Requirements|recover|Recover tone and format preferences
structure|Architect|audit_hierarchy|Check organization and argument sequence
learning|Pedagogy|review_dimensions|Examine reader comprehension and cognitive load
relationships|Multi-Object|run_multiobject|Compare passages and terminology
freshness|Currentness|assess_manifest|Check cited source version
proof|Verify|verify|Challenge protected meaning and constraints''',
'Question': '''purpose|Goal|recover_goal_frame|Identify the actual decision or information need
observations|Observe|observe|Check what is already known
cost|Show Me the Math|minimax_query|Compare information gain and burden
rival_probes|Root Cause|audit_rival_discrimination|Identify observations that could distinguish rival explanations
obligations|Requirements|recover|Distinguish essential from optional information
retrieval|Search|search|Find evidence before asking the user
alternatives|Plan|audit_missing_information|Compare retrieval and test alternatives
proof|Verify|verify|Check whether uncertainty is material''',
'Reconcile': '''purpose|Goal|recover_goal_frame|Identify common reconciliation scope
goal_drift|Goal|audit_goal_change|Separate coordinate changes from declared authority
freshness|Currentness|assess_manifest|Determine currentness of competing revisions
relationships|Multi-Object|run_multiobject|Compare assertions across objects
structure|Architect|audit_declared_ownership|Identify authoritative responsibility
observations|Observe|observe|Capture independent evidence
integrity|Integrity|run_integrity|Check missing coordinates and references
proof|Verify|verify|Validate accepted reconciliation witnesses''',
'Search': '''purpose|Goal|recover_goal_frame|Clarify information need and corpus
ambiguity|Question|select|Refine uncertain query dimensions
freshness|Currentness|assess_manifest|Check corpus basis
relationships|Multi-Object|run_multiobject|Compare findings and coverage gaps
structure|Knowledge Web Explorer|closure|Follow relevant reference chains
observations|Observe|observe|Record evidence and missing sources
proof|Verify|verify|Check retrieval scope without claiming truth''',
'Solve': '''purpose|Goal|recover_goal_frame|Freeze problem and success conditions
failure|Root Cause|run_root_cause|Identify mechanisms of failure
alternatives|Plan|evaluate_frontier|Compare feasible solution routes
mathematics|Show Me the Math|discover_finite|Find simpler equivalent solutions
structure|Architect|audit_declared_ownership|Locate change responsibility
improvement|Raise the Ceiling|run_raise_the_ceiling|Compare improvements beyond baseline
proof|Verify|verify|Check actual effects and protections
implementation|Repair|run_repair|Compare concrete repair candidates against declared predicates''',
'Transfer': '''purpose|Goal|recover_goal_frame|Recover target-relative purpose
relationships|Multi-Object|run_multiobject|Compare source and target applicability
structure|Architect|audit_declared_ownership|Locate correct target owner
freshness|Currentness|assess_manifest|Verify version and provenance
integrity|Integrity|run_integrity|Check reference continuity
conflict|Reconcile|reconcile_revisions|Detect already-covered and incompatible content
proof|Verify|verify|Check transfer preservation and evidence''',
}

STRATEGIES = {family: tuple(Opportunity(*line.split('|')) for line in body.splitlines())
              for family, body in _DATA.items()}


def opportunities(owner, needs, available, *, used_families=(), additional=()):
    """Rank applicable hints by stated need order; prefer unused families only within a need.

    `available` is the session's actual application inventory. No capability is
    inferred from a hint, and no missing/irrelevant helper is forced to run.
    `additional` allows task-specific novel applications beyond the catalogue.
    """
    if owner not in STRATEGIES or isinstance(needs, str):
        raise ValueError('UNKNOWN_OWNER_OR_NEEDS')
    needs = tuple(dict.fromkeys(needs))
    if any(not isinstance(n, str) or not n.strip() for n in needs):
        raise ValueError('INVALID_NEED')
    used = {f.strip().casefold() for f in used_families}
    exposed = {row[1].strip().casefold() for row in available}
    hints = STRATEGIES[owner] + tuple(additional)
    if any(type(h) is not Opportunity or not all(isinstance(v,str) and v.strip() for v in (h.need,h.family,h.operation,h.contribution)) for h in hints):
        raise ValueError('INVALID_OPPORTUNITY')
    need_rank = {need: i for i, need in enumerate(needs)}
    owner_family = owner.strip().casefold()
    # A support hint must match a requested need and belong to the exposed
    # family set minus the owner's own family. Preserve first occurrence order.
    eligible_families = exposed - {owner_family}
    eligible = tuple(dict.fromkeys(
        h for h in hints
        if h.need in need_rank and h.family.strip().casefold() in eligible_families
    ))

    def priority(hint):
        # Lexicographic order: need rank first; within a need, unused before used.
        family_already_used = hint.family.strip().casefold() in used
        return (need_rank[hint.need], family_already_used)

    return tuple(sorted(eligible, key=priority))


def opportunity_census(owner, needs, available, *, used_families=(), additional=()):
    """Expose registered alternatives omitted by the current guidance, not their fitness.

    A matching hint is a candidate, not semantic admission. No hint means OPEN
    for host review, not irrelevant. Family aliases remain grouped.
    """
    if isinstance(needs, str):
        raise ValueError('UNKNOWN_OWNER_OR_NEEDS')
    available, needs, additional = tuple(available), tuple(needs), tuple(additional)
    hints = opportunities(owner, needs, available, used_families=used_families, additional=additional)
    rows = {}
    for app_id, family, version, purpose in available:
        key = family.strip().casefold()
        row = rows.setdefault(key, {'applications': [], 'matching_hints': [], 'status': 'OPEN_NO_MATCHING_HINT'})
        row['applications'].append(app_id)
        if key == owner.strip().casefold():
            row['status'] = 'SELF_FAMILY'
    for hint in hints:
        row = rows[hint.family.strip().casefold()]
        row['matching_hints'].append(hint)
        row['status'] = 'MATCHING_HINT'
    # Ordered requested needs minus the needs covered by matching hints.
    matched_needs = {hint.need for hint in hints}
    unmatched_needs = tuple(need for need in dict.fromkeys(needs)
                            if need not in matched_needs)
    return {'needs': needs, 'families': rows,
            'unmatched_needs': unmatched_needs,
            'limitation': 'Registered inventory and matching labels only; semantic fitness remains OPEN.'}


@dataclass(frozen=True)
class SupportChoice:
    index: int
    evidence: str


def strategy_application(application, *, identify_needs, bind, integrate, review_support, additional=(), review_catalogue=None, compare_support=None):
    """Full-analysis adapter; the host owns need discovery, binding and integration.

    identify_needs(primary, receipts) -> ordered evidenced need labels.
    bind(hint, primary, receipts, available) -> SupportRequest or None. The
    actual application family must match the hint. A host may admit novel hints.
    review_catalogue(census, primary, receipts) -> additional Opportunity hints
    may examine every registered family, including those absent from guidance.
    It is optional, does not dispatch tools and does not establish relevance.
    compare_support(primary, receipts, candidates) -> SupportChoice or None
    optionally compares all unique bound (hint, request) pairs on this round.
    None leaves the choice open; no candidate runs. Omit this callback for a
    known direct route. Only the chosen request consumes a call or retry key.
    The host's selection reason is recorded in the chosen receipt purpose.
    integrate(primary, receipts) -> owner's result, including unresolved gaps.
    review_support is used for nested full calls. The outer invoke_full owns
    admission; returned families only influence ordering, never credit.
    """
    if type(application) is not Application or application.tool_id not in STRATEGIES or not all(callable(x) for x in (identify_needs,bind,integrate,review_support)):
        raise ValueError('INVALID_STRATEGY_ADAPTER')
    if review_catalogue is not None and not callable(review_catalogue):
        raise ValueError('INVALID_CATALOGUE_REVIEW')
    if compare_support is not None and not callable(compare_support):
        raise ValueError('INVALID_SUPPORT_COMPARISON')
    extra=tuple(additional)
    def invoke(session, **arguments):
        primary=application.invoke(session, **arguments)
        receipts=[]; seen=set(); returned=set()
        while session.remaining:
            available=session.applications()
            needs=session.metrics.call('selection', identify_needs, deepcopy(primary),deepcopy(tuple(receipts)))
            dynamic=extra
            if review_catalogue is not None:
                if isinstance(needs, str):
                    raise ValueError('UNKNOWN_OWNER_OR_NEEDS')
                needs=tuple(needs)
                census=opportunity_census(application.tool_id,needs,available,used_families=returned,additional=extra)
                novel=session.metrics.call('selection', review_catalogue, deepcopy(census),deepcopy(primary),deepcopy(tuple(receipts)))
                dynamic=extra+tuple(novel)
            hints=opportunities(application.tool_id,needs,available,used_families=returned,additional=dynamic)
            selected=None
            candidates=[]; keys=[]; round_keys=set(); selection_evidence=""
            families={row[0]:row[1].strip().casefold() for row in available}
            full_ids={row[0] for row in session.applications(full_only=True)}
            for hint in hints:
                req=session.metrics.call('selection', bind, hint,deepcopy(primary),deepcopy(tuple(receipts)),available)
                if req is None: continue
                if type(req) is not SupportRequest or type(req.full) is not bool:
                    raise ValueError('UNADMITTED_STRATEGY_BINDING')
                # A binding belongs to the hinted family, and a full request
                # must also belong to the full-analysis application set.
                matching_family = families.get(req.application_id) == hint.family.strip().casefold()
                if not (matching_family and (not req.full or req.application_id in full_ids)):
                    raise ValueError('UNADMITTED_STRATEGY_BINDING')
                key=(req.application_id,req.basis,req.full,json.dumps(req.arguments,sort_keys=True,allow_nan=False))
                if key in seen or key in round_keys: continue
                round_keys.add(key)
                candidates.append((hint, deepcopy(req))); keys.append(key)
                if compare_support is None: break
            if not candidates: break
            index=0
            if compare_support is not None:
                choice=session.metrics.call('selection', compare_support, deepcopy(primary),deepcopy(tuple(receipts)),deepcopy(tuple(candidates)))
                if choice is None: break
                if (type(choice) is not SupportChoice or type(choice.index) is not int
                        or not 0 <= choice.index < len(candidates) or not isinstance(choice.evidence,str)
                        or not choice.evidence.strip()):
                    raise ValueError('INVALID_SUPPORT_COMPARISON_CHOICE')
                index=choice.index; selection_evidence=choice.evidence
            selected=candidates[index][1]
            seen.add(keys[index])
            purpose=selected.purpose + (' | Selection: '+selection_evidence if selection_evidence else '')
            kwargs=dict(basis=selected.basis,purpose=purpose,arguments=selected.arguments)
            r=(session.invoke_full(selected.application_id,review_support=review_support,**kwargs) if selected.full else session.invoke(selected.application_id,**kwargs))
            receipts.append(r)
            if r.status=='RETURNED':
                returned.add(r.tool_id)
        return session.metrics.call('integration', integrate, deepcopy(primary),deepcopy(tuple(receipts)))
    return replace(application,invoke=invoke,full_analysis=True)

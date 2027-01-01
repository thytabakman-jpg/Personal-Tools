"""Bounded ICC controller; contract: ICC/ICC Specification.md.
Responsibilities: identity (docstring), imports, records/configuration, admission
(_text/_key), state update (_advance), orchestration (run), typed receipts/results.
No specialized tool imports; callers supply trusted read-only bindings and policy.
"""
from dataclasses import dataclass, replace
from copy import deepcopy
import json
from typing import Callable


@dataclass(frozen=True)
class Capability:
    name: str
    version: str
    job: str
    invoke: Callable
    read_only: bool = True
    tool_id: str | None = None  # canonical family; aliases share this identity


@dataclass(frozen=True)
class Action:
    name: str
    arguments: dict


@dataclass(frozen=True)
class State:
    goal: str
    required: tuple
    discharged: tuple = ()  # (obligation, evidence) pairs
    findings: tuple = ()
    introduced: tuple = ()  # (new obligation, admission evidence)

    @property
    def remaining(self):
        """Required minus discharged obligations, in original required order."""
        discharged_ids = dict(self.discharged).keys()
        return tuple(obligation for obligation in self.required
                     if obligation not in discharged_ids)


@dataclass(frozen=True)
class Delta:
    proved: tuple = ()  # (obligation, evidence) pairs, host-admitted
    reopened: tuple = ()  # (obligation, evidence) pairs
    findings: tuple = ()  # distinct, grounded state information
    introduced: tuple = ()  # newly necessary obligations, host-admitted


@dataclass(frozen=True)
class CompletionReview:
    status: str
    evidence: str
    delta: Delta = Delta()


@dataclass(frozen=True)
class ActionReview:
    status: str  # ADMIT, REJECT or OPEN
    evidence: str


@dataclass(frozen=True)
class SelectionChoice:
    index: int  # zero-based index into the admitted action candidates
    evidence: str


@dataclass(frozen=True)
class SelectionRound:
    registered: tuple  # (capability name, canonical family, read-only)
    examined: tuple  # (proposed name, disposition); not semantic fitness
    admitted: tuple  # exact normalized Action candidates, in proposal order
    selected: str | None
    exhaustive: bool  # proposal stream exhausted, not proof of complete task discovery
    comparison_evidence: str = ""
    selected_index: int | None = None


@dataclass(frozen=True)
class Receipt:
    name: str
    version: str
    arguments_json: str
    executed: bool
    outcome: object = None
    error: str = ""
    admitted_change: bool = False
    evidence_basis: str = ""
    tool_id: str = ""


@dataclass(frozen=True)
class Transition:
    source: str
    index: int  # zero-based index into receipts or reviews
    before: State
    delta: Delta
    after: State


@dataclass(frozen=True)
class Result:
    status: str
    state: State
    receipts: tuple
    skipped: tuple
    reason: str
    reviews: tuple = ()
    transitions: tuple = ()
    min_distinct_tools: int = 10
    max_calls: int = 20
    budget_reason: str = ""
    scope_reason: str = ""
    selection_rounds: tuple = ()

    @property
    def qualification(self):
        return "DECLARED_OBLIGATIONS_RELATIVE"

    @property
    def successful_tools(self):
        return tuple(sorted(_successful_families(self.receipts)))

    @property
    def tool_shortfall(self):
        return max(0, self.min_distinct_tools - len(self.successful_tools))


def _successful_families(receipts):
    """Canonical family image of executed, error-free ICC receipts.

    This is participation coverage, not proof of an outcome or the separate
    review-admitted support coverage owned by Core.collaboration.
    """
    return {(r.tool_id or r.name).strip().casefold()
            for r in receipts if r.executed and not r.error}


def _text(x):
    return isinstance(x, str) and bool(x.strip())


def _key(arguments):
    if not isinstance(arguments, dict) or not all(_text(k) for k in arguments):
        raise ValueError("JSON_OBJECT_ARGUMENTS_REQUIRED")
    def validate(value):
        if value is None or type(value) in (str, bool, int, float):
            return
        if type(value) is list:
            for item in value:
                validate(item)
        elif type(value) is dict and all(type(k) is str for k in value):
            for item in value.values():
                validate(item)
        else:
            raise ValueError("NON_JSON_ARGUMENT_VALUE")
    validate(arguments)
    return json.dumps(arguments, sort_keys=True, allow_nan=False, separators=(",", ":"))


def _advance(state, delta, admit_obligation=None):
    if not isinstance(delta, Delta):
        raise ValueError("DELTA_REQUIRED")
    if any(type(items) is not tuple for items in (delta.proved, delta.reopened, delta.findings, delta.introduced)):
        raise ValueError("DELTA_TUPLES_REQUIRED")
    if any(type(pair) is not tuple or len(pair) != 2 for pair in (*delta.proved, *delta.reopened, *delta.introduced)):
        raise ValueError("DELTA_PAIRS_REQUIRED")
    proved, reopened = dict(delta.proved), dict(delta.reopened)
    if (len(proved) != len(delta.proved) or len(reopened) != len(delta.reopened)
            or proved.keys() & reopened.keys()):
        raise ValueError("AMBIGUOUS_DELTA")
    introduced = dict(delta.introduced)
    if (len(introduced) != len(delta.introduced)
            or not all(_text(k) and _text(v) for k, v in delta.introduced)
            or introduced.keys() & set(state.required)):
        raise ValueError("INVALID_NEW_OBLIGATION")
    done = dict(state.discharged)
    if (not proved.keys() <= set(state.remaining) or not reopened.keys() <= done.keys()
            or not all(_text(x) for x in (*proved.values(), *reopened.values(), *delta.findings))):
        raise ValueError("UNSUPPORTED_STATE_DELTA")
    # Preserve the governing goal; only additional goal-relative work is licensed.
    # For required IDs R and discharged IDs D, the transition is
    # R' = R union introduced; D' = (D minus reopened) union proved.
    # Proofs are restricted to R minus D, so a new obligation cannot be
    # discharged in the same transition.
    if introduced and (admit_obligation is None or any(
            admit_obligation(state, key, evidence) is not True
            for key, evidence in delta.introduced)):
        raise ValueError("NEW_OBLIGATION_NOT_ADMITTED")
    for obligation in reopened:
        del done[obligation]
    done.update(proved)
    required_after = state.required + tuple(introduced)
    discharged_after = tuple(sorted(done.items()))
    findings = tuple(sorted(set(state.findings) | set(delta.findings) | set(reopened.values())))
    return State(state.goal, required_after,
                 discharged_after, findings,
                 state.introduced + delta.introduced)


def _run(goal, required, *, discover, propose, consume, verify, max_calls=20,
        admit_obligation=None, challenge=None, review_action=None, guarded=False,
        evidence_basis=None, min_distinct_tools=10, budget_reason="", scope_reason="",
        compare_actions=None):
    """Execute host-ranked admissible actions; reselect after every actual outcome.

    discover(state) -> capabilities; propose(state, capabilities, receipts) -> actions;
    consume(state, receipt) -> evidence-admitted Delta; verify(state, receipts) -> bool.
    admit_obligation(state, obligation, evidence) -> exactly True to expand
    the required inventory without changing the goal; absent means no expansion.
    challenge(state, receipts) -> CompletionReview, independently checks
    closure and may introduce or reopen necessary work, never prove it.
    evidence_basis(state, capability, action, receipts) -> nonblank basis ID;
    optional host-admitted relevant evidence identity, not an attempt counter.
    Outcome snapshots must support independent deepcopy; callbacks receive copies.
    At least ten distinct successful tool families are required by default.
    The host declares canonical tool_id for aliases and proposes further relevant
    actions even after goal obligations are discharged. A deliberately smaller
    scoped run must explicitly configure its floor; never lower it silently.
    Ten is a completion floor, never the default call ceiling. Keep the
    independent default ceiling of twenty. Any nonnegative call ceiling and
    any positive distinct-tool floor are permitted without a justification;
    the returned BUDGET/OPEN disposition exposes what the selected bound
    prevented. Discover/propose beyond ten while useful work remains; exhausted
    proposals are OPEN, not completion.
    compare_actions(state, admitted_actions, capabilities, receipts) optionally
    compares every admitted candidate in the finite proposal stream and returns
    SelectionChoice(index, evidence) or None (OPEN). Without it the established
    first-admissible route remains lazy. The census distinguishes registered
    capabilities, examined proposals, admitted candidates and chosen action.
    Neither an exhausted proposal stream nor a host witness proves semantic fit.
    Trusted adapters are read-only in this version. No host callback is self-validating.
    """
    required = tuple(required) if not isinstance(required, str) else ()
    if (not _text(goal) or not required or not all(_text(x) for x in required)
            or len(set(required)) != len(required) or type(max_calls) is not int or max_calls < 0):
        raise ValueError("GOAL_UNIQUE_OBLIGATIONS_AND_BUDGET_REQUIRED")
    if type(min_distinct_tools) is not int or min_distinct_tools < 1:
        raise ValueError("POSITIVE_DISTINCT_TOOL_MINIMUM_REQUIRED")
    if admit_obligation is not None and not callable(admit_obligation):
        raise ValueError("INVALID_OBLIGATION_ADMISSION_CALLBACK")
    if challenge is not None and not callable(challenge):
        raise ValueError("INVALID_COMPLETION_CHALLENGE_CALLBACK")
    if (type(guarded) is not bool or (review_action is not None and not callable(review_action))
            or (guarded and (challenge is None or review_action is None))):
        raise ValueError("GUARDED_EXECUTION_REQUIRES_INDEPENDENT_REVIEWS")
    if evidence_basis is not None and not callable(evidence_basis):
        raise ValueError("INVALID_EVIDENCE_BASIS_CALLBACK")
    state, receipts, skipped, seen, reviews = State(goal, required), [], [], set(), []
    if compare_actions is not None and not callable(compare_actions):
        raise ValueError("INVALID_ACTION_COMPARISON_CALLBACK")
    transitions, selection_rounds = [], []

    def receipt_view():
        return deepcopy(tuple(receipts))

    def result(status, reason):
        return Result(status, state, tuple(receipts), tuple(skipped), reason, tuple(reviews),
                      tuple(transitions), min_distinct_tools, max_calls, budget_reason, scope_reason, tuple(selection_rounds))

    def shortfall_reason(reason):
        count = len(_successful_families(receipts))
        if count < min_distinct_tools:
            return f"{reason}; distinct successful tools {count}/{min_distinct_tools}"
        return reason

    while True:
        try:
            review = None
            changed = False
            if challenge is not None:
                review = challenge(state, receipt_view())
                if (type(review) is not CompletionReview or not _text(review.evidence)
                        or review.status not in {"PASS_RELATIVE", "OPEN", "BLOCKED", "CONFLICT", "BOUNDARY_RELATIVE"}
                        or type(review.delta) is not Delta or review.delta.proved != ()):
                    raise ValueError("INVALID_COMPLETION_REVIEW")
                new_state = _advance(state, review.delta, admit_obligation)
                changed = new_state != state
                reviews.append((state, review))
                if changed:
                    transitions.append(Transition("REVIEW", len(reviews)-1, state, review.delta, new_state))
                state = new_state
            if (not state.remaining and not changed and len(_successful_families(receipts)) >= min_distinct_tools
                    and (review is None or review.status == "PASS_RELATIVE")
                    and verify(state, receipt_view()) is True):
                return result("COMPLETE_RELATIVE", "All declared obligations and host verification satisfied")
            if len(receipts) >= max_calls:
                return result("BUDGET", shortfall_reason(f"Call limit reached ({len(receipts)}/{max_calls}); minimum distinct families={min_distinct_tools}; closure not established"))
            capabilities = tuple(discover(state))
            if any(not isinstance(c, Capability) or not all(_text(x) for x in (c.name, c.version, c.job))
                   or not callable(c.invoke) or type(c.read_only) is not bool
                   or (c.tool_id is not None and not _text(c.tool_id)) for c in capabilities):
                raise ValueError("INVALID_CAPABILITY")
            registry = {c.name: c for c in capabilities}
            if len(registry) != len(capabilities):
                raise ValueError("DUPLICATE_CAPABILITY_IDENTITY")
            selected = None
            examined, admitted, candidates = [], [], []
            exhaustive = True
            evidence = ""
            selected_index = None
            round_keys = set()
            for action in propose(state, capabilities, receipt_view()):
                if not isinstance(action, Action) or not _text(action.name):
                    raise ValueError("INVALID_ACTION")
                cap = registry.get(action.name)
                if cap is None or not cap.read_only:
                    examined.append((action.name, "UNAVAILABLE_OR_NOT_ADMITTED"))
                    skipped.append((action.name, "UNAVAILABLE_OR_NOT_ADMITTED"))
                    continue
                args = _key(action.arguments)
                basis = "" if evidence_basis is None else evidence_basis(
                    state, cap, Action(action.name, json.loads(args)), receipt_view())
                if evidence_basis is not None and not _text(basis):
                    raise ValueError("INVALID_EVIDENCE_BASIS")
                key = (state, cap.name, cap.version, args, basis)
                if key in seen:
                    examined.append((action.name, "ALREADY_ATTEMPTED_ON_BASIS"))
                    skipped.append((action.name, "ALREADY_ATTEMPTED_ON_BASIS"))
                    continue
                if compare_actions is not None and key in round_keys:
                    examined.append((action.name, "DUPLICATE_PROPOSAL"))
                    continue
                round_keys.add(key)
                if review_action is not None:
                    decision = review_action(state, cap, Action(action.name, json.loads(args)), receipt_view())
                    if (type(decision) is not ActionReview or not _text(decision.evidence)
                            or decision.status not in {"ADMIT", "REJECT", "OPEN"}):
                        raise ValueError("INVALID_ACTION_REVIEW")
                    if decision.status != "ADMIT":
                        examined.append((action.name, decision.status))
                        skipped.append((action.name, decision.status + ":" + decision.evidence))
                        continue
                examined.append((action.name, "ADMITTED"))
                admitted.append(Action(action.name, json.loads(args)))
                candidates.append((cap, args, key, basis))
                if compare_actions is None:
                    selected = candidates[0]
                    selected_index = 0
                    exhaustive = False
                    break
            if compare_actions is not None and candidates:
                choice = compare_actions(state, deepcopy(tuple(admitted)), capabilities, receipt_view())
                if choice is not None:
                    if (type(choice) is not SelectionChoice or type(choice.index) is not int
                            or not 0 <= choice.index < len(candidates) or not _text(choice.evidence)):
                        raise ValueError("INVALID_ACTION_COMPARISON_CHOICE")
                    selected = candidates[choice.index]
                    selected_index = choice.index
                    evidence = choice.evidence
            selection_rounds.append(SelectionRound(
                tuple((c.name, (c.tool_id or c.name).strip().casefold(), c.read_only) for c in capabilities),
                tuple(examined), tuple(admitted), None if selected is None else selected[0].name,
                exhaustive, evidence, selected_index))
            if selected is None:
                if compare_actions is not None and candidates:
                    return result("OPEN", shortfall_reason("Admitted alternatives remain; comparative choice unresolved"))
                if review is not None and not changed and review.status in {"BLOCKED", "CONFLICT", "BOUNDARY_RELATIVE"}:
                    return result(review.status, review.evidence)
                return result("OPEN", shortfall_reason("No new admitted action proposed; closure not established; reassess the remaining work and discover further relevant capabilities"))
            cap, args, key, basis = selected
            seen.add(key)
            tool_id = cap.tool_id or cap.name
            try:
                outcome = cap.invoke(**json.loads(args))
            except Exception as exc:
                receipt = Receipt(cap.name, cap.version, args, True, error=type(exc).__name__ + ": " + str(exc), evidence_basis=basis, tool_id=tool_id)
            else:
                try:
                    receipt = Receipt(cap.name, cap.version, args, True, deepcopy(outcome), evidence_basis=basis, tool_id=tool_id)
                except Exception as exc:
                    receipts.append(Receipt(cap.name, cap.version, args, True,
                        error="OUTCOME_SNAPSHOT_FAILED: " + type(exc).__name__ + ": " + str(exc), evidence_basis=basis, tool_id=tool_id))
                    return result("BLOCKED", "Executed outcome could not be preserved")
            receipts.append(receipt)
            if not receipt.error:
                delta = consume(state, deepcopy(receipt))
                new_state = _advance(state, delta, admit_obligation)
                receipts[-1] = replace(receipt, admitted_change=new_state != state)
                if new_state != state:
                    transitions.append(Transition("RECEIPT", len(receipts)-1, state, delta, new_state))
                state = new_state
        except Exception as exc:
            return result("BLOCKED", type(exc).__name__ + ": " + str(exc))


def run(goal, required, *, discover, propose, consume, verify, max_calls=20,
        admit_obligation=None, challenge=None, review_action=None, guarded=False,
        evidence_basis=None, min_distinct_tools=10, budget_reason="", scope_reason="",
        compare_actions=None):
    """Explicit bounded controller. No justification is required for a scope or ceiling.

    run_full is the normal nested-collaboration route. run remains directly
    available for any positive distinct-tool floor and nonnegative call bound.
    Its result reports the selected bounds and any OPEN/BUDGET shortfall; a
    raw scoped run does not certify nested full-analysis collaboration.
    """
    return _run(goal, required, discover=discover, propose=propose, consume=consume,
                verify=verify, max_calls=max_calls, admit_obligation=admit_obligation,
                challenge=challenge, review_action=review_action, guarded=guarded,
                evidence_basis=evidence_basis, min_distinct_tools=min_distinct_tools,
                budget_reason=budget_reason, scope_reason=scope_reason, compare_actions=compare_actions)


@dataclass(frozen=True)
class PhaseReview:
    status: str  # PASS, FAIL, OPEN, CONFLICT
    observation: object  # Plan.PlanningObservation, checked by Plan
    evidence: str


@dataclass(frozen=True)
class AdaptivePlanRun:
    status: str
    revisions: tuple
    receipts: tuple
    reviews: tuple
    reason: str


def run_adaptive_plan(*, plan_api, goal_bundle_id, goal_ids, authority_basis,
                      observe, request_plan, verify_goal, admit_phase,
                      execute_phase, review_phase, max_phases=12,
                      checkpoint=None, providers=None):
    """Authorized implementation loop; standalone Plan remains read-only.

    Trusted host callbacks provide semantic requests, live observation, scope
    admission, external execution and independent outcome/goal reviews. Goal
    verdict is (bool, evidence ID); phase review binds the new observation.
    A checkpoint callback may persist each dispatch intent and outcome. A
    failed or uncertain external dispatch is never automatically replayed.
    """
    if (not _text(goal_bundle_id) or not _text(authority_basis)
            or type(goal_ids) is not tuple or not goal_ids
            or not all(_text(x) for x in goal_ids) or len(set(goal_ids)) != len(goal_ids)
            or type(max_phases) is not int or max_phases < 0):
        raise ValueError("ADAPTIVE_GOAL_AUTHORITY_OR_BUDGET_INVALID")
    revisions, receipts, reviews, seen = [], [], [], set()
    def result(status, reason):
        return AdaptivePlanRun(status, tuple(revisions), tuple(receipts), tuple(reviews), reason)
    def save(event, payload):
        if checkpoint is not None:
            checkpoint(event, deepcopy(payload))
    try:
        observation = observe()
        while True:
            verdict, evidence = verify_goal(deepcopy(observation), deepcopy(tuple(receipts)))
            if type(verdict) is not bool or not _text(evidence):
                raise ValueError("GOAL_VERIFICATION_INVALID")
            request = None if verdict else request_plan(deepcopy(observation), deepcopy(tuple(revisions)), deepcopy(tuple(reviews)))
            if not verdict and (request.goal_bundle_id, request.goal_ids, request.authority_basis) != (goal_bundle_id, goal_ids, authority_basis):
                return result("BLOCKED", "Governing goal or authority changed")
            revision = plan_api.plan_phases(observation, request, goal_verified=verdict, **(providers or {}))
            revisions.append(revision)
            save("PLAN", (revision, evidence))
            if verdict:
                return result("COMPLETE_RELATIVE", evidence)
            if revision.status != "READY_RELATIVE":
                return result(revision.status, "No uniquely actionable current plan")
            if len(receipts) >= max_phases:
                return result("BUDGET", "Phase budget reached; current plan retained")
            phase = revision.phases[0]
            signature = (observation.fingerprint, phase)
            if signature in seen:
                return result("OPEN", "Same phase on unchanged observed state; no automatic replay")
            if admit_phase(deepcopy(revision), phase, authority_basis) is not True:
                return result("BLOCKED", "Phase not admitted within original authority")
            seen.add(signature)
            save("DISPATCH_INTENT", (revision, phase))
            receipt = execute_phase(deepcopy(revision), phase)
            receipts.append(deepcopy(receipt))
            save("RECEIPT", receipt)
            review = review_phase(deepcopy(revision), phase, deepcopy(receipt))
            if (type(review) is not PhaseReview or review.status not in {"PASS", "FAIL", "OPEN", "CONFLICT"}
                    or not _text(review.evidence) or type(review.observation) is not plan_api.PlanningObservation
                    or review.observation.basis == observation.basis):
                raise ValueError("FRESH_PHASE_REVIEW_REQUIRED")
            reviews.append(review)
            save("REVIEW", review)
            if review.status == "CONFLICT":
                return result("CONFLICT", "Phase evidence conflicts; reconcile before further execution")
            observation = review.observation
    except Exception as exc:
        return result("BLOCKED", type(exc).__name__ + ": " + str(exc))


def session_capabilities(session, *, basis, review_support=None):
    """Bind an admitted Core collaboration session to ICC direct capabilities.

    Each actual registered callback, direct or nested, consumes the same shared
    session budget. Semantic success still requires ICC's separate evidence.
    """
    def bind(application_id, purpose):
        def invoke(**arguments):
            receipt = (session.invoke(application_id, basis=basis, purpose=purpose, arguments=arguments)
                       if review_support is None else session.invoke_full(application_id, basis=basis, purpose=purpose,
                                                                           arguments=arguments, review_support=review_support))
            if receipt.status != 'RETURNED':
                raise RuntimeError(receipt.error)
            return receipt.result
        return invoke
    return tuple(Capability(app_id, version, purpose, bind(app_id, purpose), tool_id=tool_id)
                 for app_id, tool_id, version, purpose in session.applications(full_only=review_support is not None)
                 if review_support is None or tool_id.strip().casefold() != "icc")


def run_full(goal, required, *, session, basis, review_support, propose, consume, verify,
             max_calls=20, **options):
    """Normal collaborative ICC: ten distinct successful primary families, each
    with four independently host-admitted other-family direct support calls.

    The shared session owns the total budget (default 100). A raw run is a
    lower-level controller and is not a certificate of nested collaboration.
    """
    if not callable(review_support):
        raise ValueError("SUPPORT_REVIEW_REQUIRED")
    if any(key in options for key in ('min_distinct_tools','discover')):
        raise ValueError("FULL_ICC_POLICY_FIXED_MINIMUM_AND_SESSION")
    capabilities = session_capabilities(session, basis=basis, review_support=review_support)
    try:
        return _run(goal, required, discover=lambda state: capabilities,
                    propose=lambda *a: session.metrics.call('selection', propose, *a),
                    consume=lambda *a: session.metrics.call('integration', consume, *a),
                    verify=verify, max_calls=max_calls, min_distinct_tools=10, **options)
    finally:
        session.metrics.flush()


def run_grounded(goal_result, *, sources, session, producer, observe_outcomes, review_action,
                 review_support, propose, consume, max_calls=20, outcome_revision=None,
                 review_findings=None, inventory_findings=None, finding_policy='outcome', **options):
    """Guarded user-intent route. A returned tool is not an achieved outcome.

    observe_outcomes(state, receipts) returns artifact Sources and OutcomeWitnesses.
    The host must independently inspect real artifacts; reviewer IDs alone do not prove independence.
    """
    from Core.semantic import check_goal_binding, verify_outcomes
    admission = check_goal_binding(goal_result, sources)
    if (goal_result['status'] != 'CLOSED_RELATIVE' or admission['status'] != 'READY_RELATIVE'
            or goal_result.get('file_resolution', {}).get('status') == 'OPEN'
            or (goal_result.get('objects_required') and
                goal_result.get('object_resolution', {}).get('status') != 'RESOLVED_RELATIVE')):
        return {'status': 'OPEN', 'next_action': goal_result['next_action'], 'question': goal_result['question'],
                'goal': goal_result, 'controller': None, 'verification': None}
    if not isinstance(producer, str) or not producer.strip() or not callable(observe_outcomes):
        raise ValueError('OUTCOME_REVIEW_REQUIRED')
    if set(options) & {'challenge', 'guarded', 'verify', 'basis'}:
        raise ValueError('GROUNDED_CLOSURE_POLICY_FIXED')
    required = tuple(k for k, v in admission['claims'].items() if v[0] in {'OUTCOME', 'CONSTRAINT'})
    if not callable(review_action):
        raise ValueError("INVALID_GUARD_CALLBACKS")
    if outcome_revision is not None and not callable(outcome_revision):
        raise ValueError("INVALID_OUTCOME_REVISION")
    if review_findings is not None and not callable(review_findings):
        raise ValueError("INVALID_FINDING_REVIEW")
    if inventory_findings is not None and not callable(inventory_findings):
        raise ValueError("INVALID_FINDING_INVENTORY_REVIEW")
    if finding_policy not in ('outcome', 'audit'):
        raise ValueError('INVALID_FINDING_POLICY')
    from Core.finding_review import assess_grounded_findings
    accountability = {'status': 'NOT_REQUESTED', 'policy': 'outcome'} if finding_policy == 'outcome' else None
    prior_reviews = {}
    prior_inventories = {}
    observations = []
    cached_revision = None
    cached_result = None
    reused_reviews = 0
    def challenge(state, receipts):
        nonlocal cached_revision, cached_result, reused_reviews, accountability
        if set(state.required) != set(required):
            return CompletionReview('OPEN', 'Goal obligations changed; recover Goal on the revised evidence')
        # Only an authoritative host revision may license reuse. Always inspect
        # independently again at a possible completion boundary.
        revision = outcome_revision(state, receipts) if outcome_revision is not None else None
        final_candidate = not state.remaining and len(_successful_families(receipts)) >= 10
        if (not final_candidate and isinstance(revision, str) and revision
                and revision == cached_revision and cached_result is not None):
            result = cached_result
            reused_reviews += 1
        else:
            artifacts, witnesses = session.metrics.call('outcome_review', observe_outcomes, state, receipts)
            artifacts = tuple(artifacts)
            result = verify_outcomes(admission, artifacts, witnesses, producer=producer)
            cached_revision, cached_result = revision, result
            observations.append(result)
        missing = tuple(k for k in required if result['states'][k] != ('PASS',))
        # Reopen only previously discharged obligations whose current witness fails.
        reopening_ids = set(missing) & dict(state.discharged).keys()
        reopened = tuple((k, 'Outcome witness not established')
                         for k in missing if k in reopening_ids)
        if finding_policy == 'audit' and final_candidate and result['status'] == 'PASS_RELATIVE':
            packet = session.delivery_packet()
            packet['session_id'] = session.metrics.run_id
            # Separate source-only inventory pass before disposition review.
            inventories = () if inventory_findings is None else inventory_findings(session.delivery_packet() | {'session_id': session.metrics.run_id}, result['artifact_basis'])
            reviews = () if review_findings is None else review_findings(packet, result['artifact_basis'])
            accountability = assess_grounded_findings(session, reviews, inventories, artifacts,
                artifact_basis=result['artifact_basis'], producer=producer,
                prior=tuple(prior_reviews.values()), governing_sources=sources,
                prior_inventories=tuple(prior_inventories.values()))
            for row in accountability['inventories']:
                old = prior_inventories.get(row.call_id)
                if old is not None:
                    row = replace(row, paths=tuple(dict.fromkeys(old.paths + row.paths)))
                prior_inventories[row.call_id] = row
            for row in accountability['reviews']:
                # Preserve known findings even when a later review omits them.
                old = prior_reviews.get(row.call_id)
                if old is not None:
                    findings = {f.id: f for f in old.findings}
                    findings.update({f.id: f for f in row.findings})
                    row = replace(row, findings=tuple(findings.values()))
                prior_reviews[row.call_id] = row
            if accountability['status'] != 'ACCOUNTED_RELATIVE':
                return CompletionReview('OPEN', 'Material finding accountability not established')
        return CompletionReview(result['status'], result['artifact_basis'], Delta(reopened=reopened))
    controller = run_full(repr(admission['proposal']), required, session=session, basis=admission['basis'],
                          review_support=review_support, propose=propose, consume=consume,
                          verify=lambda state, receipts: bool(observations) and observations[-1]['status'] == 'PASS_RELATIVE',
                          challenge=challenge, review_action=lambda *args: session.metrics.call('action_review', review_action, *args),
                          guarded=True, max_calls=max_calls, **options)
    return {'status': controller.status, 'next_action': 'CONTINUE' if controller.status == 'COMPLETE_RELATIVE' else 'REVIEW',
            'question': None, 'goal': goal_result, 'controller': controller, 'verification': tuple(observations),
            'outcome_review_reuses': reused_reviews, 'finding_accountability': accountability}



def selection_profile(result):
    """Describe observed selection exposure, never a semantic bias score.

    Counts are per selection round and canonical read-only family, not per
    alias or invocation. Only an exhausted proposal stream distinguishes an
    omitted family from one not yet examined. Admission is not task fitness.
    """
    if not isinstance(result, Result):
        raise ValueError("ICC_RESULT_REQUIRED")
    fields = ("registered", "examined", "admitted", "selected",
              "omitted_from_exhausted_stream", "not_examined_in_lazy_stream")
    profile = {}
    for round_ in result.selection_rounds:
        by_name = {name: family for name, family, read_only in round_.registered if read_only}
        registered = set(by_name.values())
        examined = {by_name[name] for name, _ in round_.examined if name in by_name}
        admitted = {by_name[a.name] for a in round_.admitted if a.name in by_name}
        selected = {by_name[round_.selected]} if round_.selected in by_name else set()
        absent = registered - examined
        # The same absent set has different meanings depending on stream coverage.
        # Count one indicator per family per round, never one per alias.
        exposure_sets = {
            'registered': registered,
            'examined': examined,
            'admitted': admitted,
            'selected': selected,
            'omitted_from_exhausted_stream': absent if round_.exhaustive else set(),
            'not_examined_in_lazy_stream': absent if not round_.exhaustive else set(),
        }
        for family in registered:
            row = profile.setdefault(family, dict.fromkeys(fields, 0))
            for field, members in exposure_sets.items():
                row[field] += family in members
    return {"rounds": len(result.selection_rounds), "families": dict(sorted(profile.items())),
            "limitation": "Descriptive per-round counts only. Registration, examination, admission and choice do not establish task fit, marginal value or unjustified bias."}


def explain_result(result):
    """Project a scoped ICC Result into independent, evidence-relative progress axes.

    This presentation adapter does not run tools, adjudicate proof, change state,
    or infer remaining time. Obligation counts can grow or shrink in completion
    fraction as discoveries and reopenings occur. The call ceiling is not a target.
    """
    if not isinstance(result, Result):
        raise ValueError("ICC_RESULT_REQUIRED")
    state = result.state
    done = dict(state.discharged)
    counts = {"declared": len(state.required), "discharged": len(done),
              "remaining": len(state.remaining), "introduced": len(state.introduced)}
    successful = sum(r.executed and not r.error for r in result.receipts)
    failed = sum(r.executed and bool(r.error) for r in result.receipts)
    timeline = []
    for t in result.transitions:
        timeline.append({"source": t.source, "index": t.index,
                         "proved": tuple(k for k, _ in t.delta.proved),
                         "reopened": tuple(k for k, _ in t.delta.reopened),
                         "introduced": tuple(k for k, _ in t.delta.introduced),
                         "declared_after": len(t.after.required),
                         "remaining_after": len(t.after.remaining)})
    interpretations = {
        "COMPLETE_RELATIVE": "Declared closure accepted by the configured controller and host verifier.",
        "OPEN": "Closure not established; inspect residual obligations and available actions.",
        "BUDGET": "The selected call limit was reached without established closure.",
        "BLOCKED": "Execution or evidence admission encountered a blocking condition.",
        "CONFLICT": "The controller reports conflicting evidence.",
        "BOUNDARY_RELATIVE": "A declared stopping boundary was reached; closure is not established.",
    }
    return {
        "goal": state.goal, "status": result.status, "reason": result.reason,
        "interpretation": interpretations.get(result.status, "Unrecognized disposition; inspect the original result."),
        "qualification": result.qualification,
        "obligations": {**counts, "remaining_ids": state.remaining,
                        "discharged_ids": tuple(k for k in state.required if k in done)},
        "participation": {"successful_families": result.successful_tools,
                          "distinct_count": len(result.successful_tools),
                          "minimum": result.min_distinct_tools, "shortfall": result.tool_shortfall},
        "call_budget": {"receipts": len(result.receipts), "ceiling": result.max_calls,
                        "unused_slots": max(0, result.max_calls-len(result.receipts)),
                        "returned_without_error": successful, "executed_with_error": failed,
                        "skipped_proposals": len(result.skipped)},
        "selection_exposure": selection_profile(result),
        "evidence_history": tuple(timeline),
        "latest_challenge": None if not result.reviews else {
            "status": result.reviews[-1][1].status, "evidence": result.reviews[-1][1].evidence},
        "limitation": "Declared scoped counts only; no percentage of total project quality, effort or time."
    }


def run_research_discovery(*, basis, models, probes, observations=None, owner_claims=(),
                           baseline_probes=None, erasures=0, errors=0,
                           max_calls=6, max_universe=100000, max_work=2000000):
    """Optional scoped research-discovery composition; see AI Research Discovery v1."""
    from Core.research_discovery import run_research_discovery as compose
    return compose(basis=basis, models=models, probes=probes, observations=observations,
                   owner_claims=owner_claims, baseline_probes=baseline_probes,
                   erasures=erasures, errors=errors, max_calls=max_calls,
                   max_universe=max_universe, max_work=max_work)


# Default private entry point. Legacy callback APIs remain explicit opt-ins.
_COST_FIRST_OPERATIONS = frozenset(["architect.cycles",
    "currentness.assess",
    "integrity.reopen",
    "pedagogy.hues",
    "pedagogy.contrast",
    "project_manager.frontier",
    "prose.assess",
    "prose.voice",
    "question.decision",
    "raise_the_ceiling.dominates",
    "raise_the_ceiling.compare",
    "repair.patch",
    "transfer.assess",
    "consolidate.units",
    "goal.coverage",
    "knowledge_web_explorer.audit",
    "multiobject.hierarchy",
    "name.select",
    "observe.sample",
    "pd.partition",
    "plan.readiness",
    "reconcile.assertions",
    "requirements.recover",
    "root_cause.recurrence",
    "search.corpus",
    "show_me_the_math.closure",
    "solve.candidates",
    "verify.witnesses"])


def run_cost_first(request, output_directory):
    """One finite local pass. No provider, retry, network or model fallback."""
    import hashlib
    import subprocess
    import sys
    from pathlib import Path

    def stop(reason):
        return dict(status="STOP", reason=reason, automatic_retry=False,
                    escalation="EXPLICIT_USER_AUTHORIZATION_REQUIRED")

    if type(request) is not dict or set(request) != {"jobs"}:
        return stop("NEED_SCOPED_LOCAL_JOBS")
    jobs = request["jobs"]
    if type(jobs) is not list or not 1 <= len(jobs) <= 100:
        return stop("BUDGET_OR_EMPTY")
    unique = {}
    try:
        if len(json.dumps(jobs, allow_nan=False)) > 65536:
            return stop("INPUT_BUDGET")
        for job in jobs:
            if (type(job) is not list or len(job) != 2 or type(job[0]) is not str
                    or job[0] not in _COST_FIRST_OPERATIONS or type(job[1]) is not dict):
                return stop("UNAPPROVED_OPERATION")
            unique.setdefault(json.dumps(job, sort_keys=True, allow_nan=False), job)
    except (TypeError, ValueError, RecursionError):
        return stop("INVALID_DATA")
    root = Path(__file__).resolve().parents[2]
    worker = root / "Infrastructure" / "Execution" / "Private Batch v1.py"
    try:
        if hashlib.sha256(worker.read_bytes()).hexdigest() != "9d29ea6867dd1b7130cd3f97276be3d9e31ba52cf68cd3030fcc7582be1db673":
            return stop("WORKER_CHANGED")
        dest = Path(output_directory).resolve()
        if dest.exists() or root == dest or root in dest.parents:
            return stop("NEW_PRIVATE_DIRECTORY_REQUIRED")
        result = subprocess.run([sys.executable, "-I", "-B", str(worker), str(dest)],
            input=json.dumps({"jobs": list(unique.values())}), text=True,
            cwd=root, capture_output=True, timeout=60)
        if result.returncode:
            return stop("LOCAL_RUN_INCOMPLETE")
        summary = json.loads(result.stdout)
        raw = (dest / "Receipts v1.json").read_bytes()
        if hashlib.sha256(raw).hexdigest() != summary["sha256"]:
            return stop("EVIDENCE_MISMATCH")
        rows = json.loads(raw)["packet"]["receipts"]
        if len(rows) != len(unique) or summary["skipped"] or summary["errors_or_open"]:
            return stop("PARTIAL_EXECUTION")
        states = {}
        for row in rows:
            value = row["result"]
            state = value.get("status") if isinstance(value, dict) else None
            state = state if isinstance(state, str) else "VALUE"
            states[state] = states.get(state, 0) + 1
        answer = stop("LOCAL_PASS_FINISHED")
        answer.update(calls=len(rows), duplicates_removed=len(jobs)-len(rows),
                      states=states, semantic_review="OPEN", sha256=summary["sha256"])
        return answer
    except (OSError, KeyError, ValueError, TypeError, subprocess.TimeoutExpired):
        return stop("LOCAL_ROUTE_UNAVAILABLE")


if __name__ == "__main__":
    import sys
    try:
        outcome = run_cost_first(json.load(sys.stdin), sys.argv[1])
    except (IndexError, ValueError, RecursionError):
        outcome = {"status": "STOP", "reason": "INVALID_REQUEST"}
    print(json.dumps(outcome, separators=(",", ":")))
    sys.exit(0 if outcome["reason"] == "LOCAL_PASS_FINISHED" else 2)

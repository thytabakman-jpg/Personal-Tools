"""Bounded ICC controller; contract: ICC/ICC Specification.md.
Responsibilities: identity (docstring), imports, records/configuration, admission
(_text/_key), state update (_advance), orchestration (run), typed receipts/results.
No specialized tool imports; callers supply trusted read-only bindings and policy.
"""
from dataclasses import dataclass
import json
from typing import Callable


@dataclass(frozen=True)
class Capability:
    name: str
    version: str
    job: str
    invoke: Callable
    read_only: bool = True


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
        return tuple(x for x in self.required if x not in dict(self.discharged))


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
class Receipt:
    name: str
    version: str
    arguments_json: str
    executed: bool
    outcome: object = None
    error: str = ""
    admitted_change: bool = False


@dataclass(frozen=True)
class Result:
    status: str
    state: State
    receipts: tuple
    skipped: tuple
    reason: str
    reviews: tuple = ()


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
    # No new obligation can be discharged in the same transition.
    if introduced and (admit_obligation is None or any(
            admit_obligation(state, key, evidence) is not True
            for key, evidence in delta.introduced)):
        raise ValueError("NEW_OBLIGATION_NOT_ADMITTED")
    for obligation in reopened:
        del done[obligation]
    done.update(proved)
    findings = tuple(sorted(set(state.findings) | set(delta.findings) | set(reopened.values())))
    return State(state.goal, state.required + tuple(introduced),
                 tuple(sorted(done.items())), findings,
                 state.introduced + delta.introduced)


def run(goal, required, *, discover, propose, consume, verify, max_calls=12,
        admit_obligation=None, challenge=None, review_action=None, guarded=False):
    """Execute host-ranked admissible actions; reselect after every actual outcome.

    discover(state) -> capabilities; propose(state, capabilities, receipts) -> actions;
    consume(state, receipt) -> evidence-admitted Delta; verify(state, receipts) -> bool.
    admit_obligation(state, obligation, evidence) -> exactly True to expand
    the required inventory without changing the goal; absent means no expansion.
    challenge(state, receipts) -> CompletionReview, independently checks
    closure and may introduce or reopen necessary work, never prove it.
    Trusted adapters are read-only in this version. No host callback is self-validating.
    """
    required = tuple(required) if not isinstance(required, str) else ()
    if (not _text(goal) or not required or not all(_text(x) for x in required)
            or len(set(required)) != len(required) or type(max_calls) is not int or max_calls < 0):
        raise ValueError("GOAL_UNIQUE_OBLIGATIONS_AND_BUDGET_REQUIRED")
    if admit_obligation is not None and not callable(admit_obligation):
        raise ValueError("INVALID_OBLIGATION_ADMISSION_CALLBACK")
    if challenge is not None and not callable(challenge):
        raise ValueError("INVALID_COMPLETION_CHALLENGE_CALLBACK")
    if (type(guarded) is not bool or (review_action is not None and not callable(review_action))
            or (guarded and (challenge is None or review_action is None))):
        raise ValueError("GUARDED_EXECUTION_REQUIRES_INDEPENDENT_REVIEWS")
    state, receipts, skipped, seen, reviews = State(goal, required), [], [], set(), []

    def result(status, reason):
        return Result(status, state, tuple(receipts), tuple(skipped), reason, tuple(reviews))

    while True:
        try:
            review = None
            changed = False
            if challenge is not None:
                review = challenge(state, tuple(receipts))
                if (type(review) is not CompletionReview or not _text(review.evidence)
                        or review.status not in {"PASS_RELATIVE", "OPEN", "BLOCKED", "CONFLICT", "BOUNDARY_RELATIVE"}
                        or type(review.delta) is not Delta or review.delta.proved != ()):
                    raise ValueError("INVALID_COMPLETION_REVIEW")
                new_state = _advance(state, review.delta, admit_obligation)
                changed = new_state != state
                reviews.append((state, review))
                state = new_state
            if (not state.remaining and not changed
                    and (review is None or review.status == "PASS_RELATIVE")
                    and verify(state, tuple(receipts)) is True):
                return result("COMPLETE_RELATIVE", "All declared obligations and host verification satisfied")
            if len(receipts) >= max_calls:
                return result("BUDGET", "Call limit reached; closure not established")
            capabilities = tuple(discover(state))
            if any(not isinstance(c, Capability) or not all(_text(x) for x in (c.name, c.version, c.job))
                   or not callable(c.invoke) or type(c.read_only) is not bool for c in capabilities):
                raise ValueError("INVALID_CAPABILITY")
            registry = {c.name: c for c in capabilities}
            if len(registry) != len(capabilities):
                raise ValueError("DUPLICATE_CAPABILITY_IDENTITY")
            selected = None
            for action in propose(state, capabilities, tuple(receipts)):
                if not isinstance(action, Action) or not _text(action.name):
                    raise ValueError("INVALID_ACTION")
                cap = registry.get(action.name)
                if cap is None or not cap.read_only:
                    skipped.append((action.name, "UNAVAILABLE_OR_NOT_ADMITTED"))
                    continue
                args = _key(action.arguments)
                key = (state, cap.name, cap.version, args)
                if key in seen:
                    skipped.append((action.name, "ALREADY_ATTEMPTED_ON_BASIS"))
                    continue
                if review_action is not None:
                    decision = review_action(state, cap, Action(action.name, json.loads(args)), tuple(receipts))
                    if (type(decision) is not ActionReview or not _text(decision.evidence)
                            or decision.status not in {"ADMIT", "REJECT", "OPEN"}):
                        raise ValueError("INVALID_ACTION_REVIEW")
                    if decision.status != "ADMIT":
                        skipped.append((action.name, decision.status + ":" + decision.evidence))
                        continue
                selected = cap, args, key
                break
            if selected is None:
                if review is not None and not changed and review.status in {"BLOCKED", "CONFLICT", "BOUNDARY_RELATIVE"}:
                    return result(review.status, review.evidence)
                return result("OPEN", "No new admitted action proposed; closure not established")
            cap, args, key = selected
            seen.add(key)
            try:
                outcome = cap.invoke(**json.loads(args))
                receipt = Receipt(cap.name, cap.version, args, True, outcome)
            except Exception as exc:
                receipt = Receipt(cap.name, cap.version, args, True, error=type(exc).__name__ + ": " + str(exc))
            receipts.append(receipt)
            if not receipt.error:
                new_state = _advance(state, consume(state, receipt), admit_obligation)
                receipts[-1] = Receipt(cap.name, cap.version, args, True, outcome, admitted_change=new_state != state)
                state = new_state
        except Exception as exc:
            return result("BLOCKED", type(exc).__name__ + ": " + str(exc))

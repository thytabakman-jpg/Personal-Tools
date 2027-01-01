"""Optional shared invocation transport; semantic choice and evidence stay with callers.

A session counts actual registered callbacks, including nested callbacks. A returned
receipt establishes transport, not truth, goal satisfaction, or mutation authority.
"""
from dataclasses import dataclass, replace
from copy import deepcopy
import json
from Core.performance import Metrics, brief_receipts

PROFILES = {"Architect": (4, 100), "Plan": (4, 100), "ICC": (10, 20)}
FULL_SUPPORT_MINIMUM = 4
ICC_PRIMARY_MINIMUM = 10

@dataclass(frozen=True)
class Application:
    application_id: str
    tool_id: str
    version: str
    purpose: str
    invoke: object  # trusted callable(session, **arguments), read-only contract
    read_only: bool = True
    profile: str | None = None  # optional direct-call ceiling profile
    full_analysis: bool = False  # discoverable full-analysis binding

@dataclass(frozen=True)
class Invocation:
    call_id: int
    parent_id: int | None
    application_id: str
    tool_id: str
    version: str
    basis: str
    purpose: str
    arguments_json: str
    status: str
    result: object = None
    error: str = ""
    support_families: tuple = ()
    required_support: int = 0
    admitted_support_ids: tuple = ()

class CollaborationSession:
    """One synchronous, explicitly bound session; no global state or model access."""
    def __init__(self, applications, *, max_calls=100, max_depth=100):
        if type(max_calls) is not int or max_calls < 1 or type(max_depth) is not int or not 1 <= max_depth <= 100:
            raise ValueError("INVALID_SESSION_BUDGET")
        rows = tuple(applications)
        if any(type(a) is not Application or not all(isinstance(x, str) and x.strip() for x in (a.application_id, a.tool_id, a.version, a.purpose)) or not callable(a.invoke) or type(a.read_only) is not bool or type(a.full_analysis) is not bool or (a.profile is not None and a.profile not in PROFILES) for a in rows):
            raise ValueError("INVALID_APPLICATION")
        self._apps = {a.application_id: a for a in rows}
        if len(rows) != len(self._apps):
            raise ValueError("DUPLICATE_APPLICATION")
        self._max_calls = max_calls
        self._max_depth = max_depth
        self._stack = []
        self._receipts = {}
        self._started = 0
        self._direct_counts = {}
        self.metrics = Metrics()

    @property
    def remaining(self):
        return self._max_calls - self._started

    def applications(self, *, full_only=False):
        return tuple((a.application_id, a.tool_id, a.version, a.purpose) for a in self._apps.values() if a.read_only and (not full_only or a.full_analysis))

    def receipts(self):
        return tuple(deepcopy(self._receipts[i]) for i in sorted(self._receipts))

    def receipt(self, call_id):
        """Retrieve one exact isolated receipt without copying the entire history."""
        return deepcopy(self._receipts[call_id])

    def brief(self, *, max_signals=24, max_chars=240):
        """Compact transport index; full evidence remains available on demand."""
        return brief_receipts(self._receipts.values(), max_signals=max_signals, max_chars=max_chars)

    def delivery_packet(self, call_ids=None):
        """Return exact isolated receipts and identify every receipt not included.

        No projection of result fields, semantic filtering, or review claim.
        Omit call_ids for the complete current session; use explicit IDs for
        bounded transport. A returned packet is not proof of model inspection.
        """
        available = tuple(sorted(self._receipts))
        selected = available if call_ids is None else tuple(call_ids)
        if (any(type(i) is not int or i not in self._receipts for i in selected)
                or len(set(selected)) != len(selected)):
            raise ValueError("INVALID_DELIVERY_CALL_IDS")
        included = tuple(sorted(selected))
        # Partition the available receipt IDs into included and excluded sets.
        excluded = tuple(sorted(set(available) - set(included)))
        return {"status": "PARTIAL" if excluded else "COMPLETE_RELATIVE",
                "included_ids": included, "excluded_ids": excluded,
                "receipts": tuple(self.receipt(i) for i in included),
                "semantic_review": "NOT_ESTABLISHED"}

    def write_delivery_packet(self, path, call_ids=None):
        """Explicit private JSON export; no automatic persistence or upload.

        The JSON representation retains every receipt field, argument and
        supported result value. Dataclasses become field objects, tuples become
        arrays. Unsupported values fail before writing, never become repr strings.
        This is transport evidence, not semantic review or proof of completion.
        """
        import hashlib
        import os
        from pathlib import Path
        path = Path(path)
        if not path.is_absolute():
            raise ValueError('ABSOLUTE_PRIVATE_RECEIPT_PATH_REQUIRED')
        if self._stack:
            raise ValueError('ACTIVE_SESSION_EXPORT_NOT_COMPLETE')
        packet = self.delivery_packet(call_ids)
        document = {'schema': 'personal-tools-delivery/1', 'session_id': self.metrics.run_id,
                    'packet': _receipt_json_value(packet)}
        raw = (json.dumps(document, ensure_ascii=False, allow_nan=False,
                          separators=(',', ':')) + '\n').encode('utf-8')
        digest = hashlib.sha256(raw).hexdigest()
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        try:
            with os.fdopen(fd, 'wb') as stream:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            if read_delivery_packet(path, expected_sha256=digest) != document:
                raise ValueError('RECEIPT_READBACK_MISMATCH')
        except BaseException:
            path.unlink(missing_ok=True)
            raise
        return {'path': str(path), 'sha256': digest, 'bytes': len(raw),
                'session_id': self.metrics.run_id, 'status': packet['status'],
                'included_ids': packet['included_ids'], 'excluded_ids': packet['excluded_ids'],
                'semantic_review': 'NOT_ESTABLISHED'}

    def coverage(self, parent_id, *, minimum=4):
        if type(minimum) is not int or minimum < 0:
            raise ValueError("INVALID_COVERAGE_MINIMUM")
        # R = returned direct children of the parent; F = family(R).
        # The coverage shortfall is max(0, minimum - |F|), not a call count.
        returned_children = (r for r in self._receipts.values()
                             if r.parent_id == parent_id and r.status == 'RETURNED')
        family_image = {r.tool_id.strip().casefold() for r in returned_children}
        shortfall = max(0, minimum - len(family_image))
        return {'returned_families': tuple(sorted(family_image)),
                'shortfall': shortfall, 'semantic_status': 'OPEN'}

    def invoke_full(self, application_id, *, basis, purpose, review_support, arguments=None):
        """Run a full specialist analysis with four distinct other assisting families.

        A trusted host reviews each direct support receipt for relevance and usefulness.
        Scoped support calls use invoke; deeper full analyses use invoke_full explicitly.
        Preserve the outcome and receipts if coverage is insufficient. ICC's ten-primary
        policy belongs to ICC.run_full, not an ordinary registered specialist callback.
        """
        if not callable(review_support):
            raise ValueError("SUPPORT_REVIEW_REQUIRED")
        app = self._apps.get(application_id)
        if app is not None and app.tool_id.strip().casefold() == 'icc':
            raise ValueError("USE_ICC_RUN_FULL")
        return self._invoke(application_id, basis=basis, purpose=purpose,
                            arguments=arguments, review_support=review_support)

    def invoke(self, application_id, *, basis, purpose, arguments=None):
        """Run a scoped native operation; no recursive collaboration minimum."""
        return self._invoke(application_id, basis=basis, purpose=purpose, arguments=arguments)

    def _invoke(self, application_id, *, basis, purpose, arguments=None, review_support=None):
        if not all(isinstance(s, str) and s.strip() for s in (basis, purpose)):
            raise ValueError("BASIS_AND_PURPOSE_REQUIRED")
        app = self._apps.get(application_id)
        if app is None or not app.read_only:
            raise ValueError("UNAVAILABLE_OR_NOT_ADMITTED")
        args = {} if arguments is None else arguments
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
                raise ValueError("JSON_ARGUMENTS_REQUIRED")
        if type(args) is not dict:
            raise ValueError("JSON_OBJECT_ARGUMENTS_REQUIRED")
        validate(args)
        encoded = json.dumps(args, sort_keys=True, separators=(',', ':'), allow_nan=False)
        # Purpose is recorded, not used to bypass a repeated active operation.
        key = (app.tool_id.strip().casefold(), app.application_id, app.version, basis, encoded)
        # The active path, not the complete receipt history, excludes recurrence.
        active_operation_keys = tuple(k for _, k, _ in self._stack)
        if key in active_operation_keys:
            raise RuntimeError("ACTIVE_RECURSION")
        remaining_depth = self._max_depth - len(self._stack)
        # Admission requires positive capacity on both independent bounds.
        remaining_capacity = min(self.remaining, remaining_depth)
        if remaining_capacity <= 0:
            raise RuntimeError("COLLABORATION_BUDGET")
        parent = self._stack[-1][0] if self._stack else None
        if parent is not None:
            profile = self._stack[-1][2]
            if profile is not None and self._direct_counts.get(parent, 0) >= PROFILES[profile][1]:
                raise RuntimeError("DIRECT_COLLABORATION_BUDGET")
        self._direct_counts[parent] = self._direct_counts.get(parent, 0) + 1
        self._started += 1
        call_id = self._started
        self._stack.append((call_id, key, app.profile))
        try:
            result = deepcopy(self.metrics.call('registered_callback', app.invoke, self, **json.loads(encoded)))
            if review_support is None:
                receipt = Invocation(call_id, parent, application_id, app.tool_id, app.version, basis, purpose, encoded, 'RETURNED', result)
            else:
                # Eligible support consists of returned direct children from other families.
                returned_children = (r for r in self._receipts.values()
                                     if r.parent_id == call_id and r.status == 'RETURNED')
                supporting = tuple(r for r in returned_children
                                   if r.tool_id.strip().casefold() != app.tool_id.strip().casefold())
                admitted_support = {}  # receipt ID -> canonical tool family
                review_errors = []
                for r in supporting:
                    try:
                        if self.metrics.call('support_review', review_support, app.tool_id, deepcopy(r)) is True:
                            admitted_support[r.call_id] = r.tool_id.strip().casefold()
                    except Exception as exc:
                        review_errors.append(type(exc).__name__ + ': ' + str(exc))
                # Distinct family coverage is the image of the admitted receipt mapping.
                # Multiple admitted receipts from one family contribute only one family.
                families = set(admitted_support.values())
                enough = len(families) >= FULL_SUPPORT_MINIMUM and not review_errors
                reason = '' if enough else f'SUPPORT_COVERAGE_OPEN:{len(families)}/{FULL_SUPPORT_MINIMUM}'
                if review_errors:
                    reason += '; SUPPORT_REVIEW_ERROR:' + '; '.join(review_errors)
                receipt = Invocation(call_id, parent, application_id, app.tool_id, app.version, basis, purpose, encoded,
                                     'RETURNED' if enough else 'OPEN', result, reason,
                                     tuple(sorted(families)), FULL_SUPPORT_MINIMUM, tuple(sorted(admitted_support)))
        except Exception as exc:
            receipt = Invocation(call_id, parent, application_id, app.tool_id, app.version, basis, purpose, encoded, 'ERROR', error=type(exc).__name__+': '+str(exc))
        finally:
            self._stack.pop()
        self._receipts[call_id] = receipt
        return deepcopy(receipt)


def _receipt_json_value(value):
    """Field-preserving JSON conversion; never silently stringify opaque objects."""
    from dataclasses import fields, is_dataclass
    if value is None or type(value) in (str, bool, int, float):
        return value
    if type(value) in (tuple, list):
        return [_receipt_json_value(item) for item in value]
    if type(value) is dict and all(type(key) is str for key in value):
        return {key: _receipt_json_value(item) for key, item in value.items()}
    if is_dataclass(value) and not isinstance(value, type):
        return {field.name: _receipt_json_value(getattr(value, field.name)) for field in fields(value)}
    raise ValueError('UNSUPPORTED_RECEIPT_VALUE:' + type(value).__name__)


def read_delivery_packet(path, *, expected_sha256):
    """Read the complete exported packet and check its exact byte identity."""
    from pathlib import Path
    import hashlib
    import re
    if not isinstance(expected_sha256, str) or not re.fullmatch(r'[0-9a-f]{64}', expected_sha256):
        raise ValueError('EXACT_RECEIPT_DIGEST_REQUIRED')
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise ValueError('RECEIPT_DIGEST_MISMATCH')
    document = json.loads(raw)
    if document.get('schema') != 'personal-tools-delivery/1':
        raise ValueError('UNSUPPORTED_RECEIPT_SCHEMA')
    return document


@dataclass(frozen=True)
class SupportRequest:
    application_id: str
    basis: str
    purpose: str
    arguments: dict
    full: bool = False


def collaborative_application(application, *, choose_support, integrate, review_support=None):
    """Adapt any trusted native application to result-sensitive collaboration.

    The host's selector receives isolated (primary result, prior receipts) and
    returns a SupportRequest or None. The integrator owns the primary job and
    receives actual assistance; no predetermined specialist chain is required.
    A nested full request needs a review callback; scoped requests terminate
    naturally. An exact repeated request stops rather than consuming the budget.
    """
    if type(application) is not Application or not callable(choose_support) or not callable(integrate):
        raise ValueError("INVALID_COLLABORATIVE_ADAPTER")
    def invoke(session, **arguments):
        primary = application.invoke(session, **arguments)
        receipts, seen = [], set()
        while session.remaining:
            request = session.metrics.call('selection', choose_support, deepcopy(primary), deepcopy(tuple(receipts)))
            if request is None:
                break
            if type(request) is not SupportRequest or type(request.full) is not bool:
                raise ValueError("INVALID_SUPPORT_REQUEST")
            key = (request.application_id, request.basis, json.dumps(request.arguments, sort_keys=True, allow_nan=False))
            if key in seen:
                break
            seen.add(key)
            if request.full:
                receipt = session.invoke_full(request.application_id, basis=request.basis,
                    purpose=request.purpose, arguments=request.arguments, review_support=review_support)
            else:
                receipt = session.invoke(request.application_id, basis=request.basis,
                    purpose=request.purpose, arguments=request.arguments)
            receipts.append(receipt)
        return session.metrics.call('integration', integrate, deepcopy(primary), deepcopy(tuple(receipts)))
    return replace(application, invoke=invoke, full_analysis=True)

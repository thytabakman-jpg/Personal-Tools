"""Optional shared invocation transport; semantic choice and evidence stay with callers.

A session counts actual registered callbacks, including nested callbacks. A returned
receipt establishes transport, not truth, goal satisfaction, or mutation authority.
"""
from dataclasses import dataclass
from copy import deepcopy
import json

PROFILES = {"Architect": (4, 4), "Plan": (4, 4), "ICC": (4, 10)}

@dataclass(frozen=True)
class Application:
    application_id: str
    tool_id: str
    version: str
    purpose: str
    invoke: object  # trusted callable(session, **arguments), read-only contract
    read_only: bool = True
    profile: str | None = None  # opt-in full-analysis direct-call profile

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

class CollaborationSession:
    """One synchronous, explicitly bound session; no global state or model access."""
    def __init__(self, applications, *, max_calls=100, max_depth=100):
        if type(max_calls) is not int or max_calls < 1 or type(max_depth) is not int or not 1 <= max_depth <= 100:
            raise ValueError("INVALID_SESSION_BUDGET")
        rows = tuple(applications)
        if any(type(a) is not Application or not all(isinstance(x, str) and x.strip() for x in (a.application_id, a.tool_id, a.version, a.purpose)) or not callable(a.invoke) or type(a.read_only) is not bool or (a.profile is not None and a.profile not in PROFILES) for a in rows):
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

    @property
    def remaining(self):
        return self._max_calls - self._started

    def applications(self):
        return tuple((a.application_id, a.tool_id, a.version, a.purpose) for a in self._apps.values() if a.read_only)

    def receipts(self):
        return tuple(deepcopy(self._receipts[i]) for i in sorted(self._receipts))

    def coverage(self, parent_id, *, minimum=4):
        if type(minimum) is not int or minimum < 0:
            raise ValueError("INVALID_COVERAGE_MINIMUM")
        families = tuple(sorted({r.tool_id.casefold() for r in self._receipts.values() if r.parent_id == parent_id and r.status == 'RETURNED'}))
        return {'returned_families': families, 'shortfall': max(0, minimum-len(families)), 'semantic_status': 'OPEN'}

    def invoke(self, application_id, *, basis, purpose, arguments=None):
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
        key = (app.tool_id.casefold(), app.application_id, app.version, basis, encoded)
        if any(k == key for _, k, _ in self._stack):
            raise RuntimeError("ACTIVE_RECURSION")
        if self.remaining <= 0 or len(self._stack) >= self._max_depth:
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
            result = deepcopy(app.invoke(self, **json.loads(encoded)))
            receipt = Invocation(call_id, parent, application_id, app.tool_id, app.version, basis, purpose, encoded, 'RETURNED', result)
        except Exception as exc:
            receipt = Invocation(call_id, parent, application_id, app.tool_id, app.version, basis, purpose, encoded, 'ERROR', error=type(exc).__name__+': '+str(exc))
        finally:
            self._stack.pop()
        self._receipts[call_id] = receipt
        return deepcopy(receipt)

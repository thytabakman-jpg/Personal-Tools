# Governing specification: Documentation/Core.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring; Documentation/Core.md
# 2. Imports and dependencies: No imports
# 3. Constants and configuration: Profile, geometry, recurrence and operator constants
# 4. Types and data structures: String and tuple profile identifiers
# 5. Input admission and normalization: No separate admission logic; recurrence selector accepts tool identity
# 6. Mathematical primitives: recurrence_engine_for
# 7. Derived operations and algorithms: No separate derived algorithms currently admitted
# 8. Execution and orchestration: No recurrence engine implemented; selection only
# 9. Result construction and validation: recurrence_engine_for returns engine identifier
# 10. Public interfaces: recurrence_engine_for and profile constants

"""Shared configured execution profile identities and recurrence selection."""

DEFAULT_GEOMETRY="D36_C"
DEFAULT_MODE="OBSERVER"
DEFAULT_RECURRENCE_ENGINE="HF002"
SELF_RECURRENCE_ENGINE="SELF"
FULL_INVOCATION_PROFILE="FULL_CONFIGURED_HF2_V1"
QUESTION_FAMILIES=tuple(f"Q{i:02d}" for i in range(1,23))
COGNITIVE_OPERATORS=("DIFFERENTIATE","RELATE","RECONSTRUCT","STRENGTHEN")


def recurrence_engine_for(tool_id: str) -> str:
    """HF002 owns its own recurrence; ordinary tools use the shared engine."""
    return SELF_RECURRENCE_ENGINE if tool_id == "HF002" else DEFAULT_RECURRENCE_ENGINE

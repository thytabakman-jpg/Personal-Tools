# Governing specification: Documentation/Core.md
# Executable responsibility map (logical sections; source order may differ):
# 1. Module identity: Module docstring; Documentation/Core.md
# 2. Imports and dependencies: No imports
# 3. Constants and configuration: Profile, geometry, recurrence and operator constants
# 4. Types and data structures: String and tuple profile identifiers
# 5. Input admission and normalization: No separate admission logic; recurrence selector accepts tool identity
# 6. Mathematical primitives: recurrence_engine_for
# 7. Derived operations and algorithms: cyclic_components (declared graph diagnostics)
# 8. Execution and orchestration: No recurrence engine implemented; selection only
# 9. Result construction and validation: Engine identifier and sorted cyclic components
# 10. Public interfaces: recurrence_engine_for, cyclic_components and profile constants

"""Shared execution profile identities, recurrence selection and graph diagnostics."""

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


def cyclic_components(dependencies):
    """Return deterministic cyclic SCCs, including self-loops.

    Iterative Kosaraju traversal avoids recursion limits and computes graph
    components in O(V + E) before output sorting. Dangling targets are ignored.
    A component C is cyclic iff |C| > 1 or its sole vertex has a self-edge.
    These components describe declared links, not causal dependencies.
    """
    graph = {node: tuple(target for target in targets if target in dependencies)
             for node, targets in dependencies.items()}
    reverse = {node: [] for node in graph}
    for node, targets in graph.items():
        for target in targets:
            reverse[target].append(node)

    visited = set()
    finished = []
    for start in graph:
        if start in visited:
            continue
        visited.add(start)
        stack = [(start, iter(graph[start]))]
        while stack:
            node, targets = stack[-1]
            try:
                target = next(targets)
            except StopIteration:
                stack.pop()
                finished.append(node)
                continue
            if target not in visited:
                visited.add(target)
                stack.append((target, iter(graph[target])))

    visited.clear()
    components = []
    for start in reversed(finished):
        if start in visited:
            continue
        visited.add(start)
        pending = [start]
        component = []
        while pending:
            node = pending.pop()
            component.append(node)
            for target in reverse[node]:
                if target not in visited:
                    visited.add(target)
                    pending.append(target)
        is_cyclic = len(component) > 1 or start in graph[start]
        if is_cyclic:
            components.append(tuple(sorted(component)))
    return tuple(sorted(components))

"""Host bridge for Goal referents; no credentials, network assumptions or mutations.

Chat hosts search their authorized connectors, then send only actual observations
to this boundary. Local hosts can supply a live callback to make_discovery.
Run python -m Tools.goal_host < observations.json for the portable boundary.
"""
from dataclasses import asdict
import json
import sys
from Tools.goal import (GoalReferentNeed, GoalReferentMatch, GoalReferentInventory,
                        assess_goal_objects)


def inventory_from_observations(payload):
    """Convert a structured host search receipt into the native inventory."""
    if type(payload) is not dict or set(payload) != {
            "needs", "candidates", "searched", "scope", "coverage"}:
        raise ValueError("INVALID_HOST_REFERENT_RECEIPT")
    if any(type(payload[k]) is not list for k in ("needs", "candidates", "searched")):
        raise ValueError("INVALID_HOST_REFERENT_COLLECTION")
    return GoalReferentInventory(
        tuple(GoalReferentNeed(**row) for row in payload["needs"]),
        tuple(GoalReferentMatch(**row) for row in payload["candidates"]),
        tuple(payload["searched"]), payload["scope"], payload["coverage"])


def make_discovery(search_host):
    """Bind a host search provider to recover_goal_task's discovery callback.

    search_host receives the sources, frozen goal result and prior report.
    It searches actual authorized sources and returns a cumulative receipt.
    A connector error must remain OPEN; never claim complete coverage for errors.
    """
    if not callable(search_host):
        raise TypeError("HOST_SEARCH_CALLBACK_REQUIRED")

    def discover(sources, result, previous):
        return inventory_from_observations(search_host(sources, result, previous))
    return discover


def assess_observations(payload):
    """Run the actual native identity assessment on observed connector results."""
    return assess_goal_objects(inventory_from_observations(payload))


def main():
    report = assess_observations(json.load(sys.stdin))
    def serialize(value):
        return asdict(value)
    print(json.dumps(report, default=serialize, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "RESOLVED_RELATIVE" else 2


if __name__ == "__main__":
    raise SystemExit(main())

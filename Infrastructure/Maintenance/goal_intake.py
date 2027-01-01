"""Host-side goal intake; no scheduler, credentials, or private publication.

A trusted host reads current goals and approves narrow goal-to-operation bindings.
This adapter converts those bindings into the existing public intake format.
It does not infer authorization from card text or perform semantic planning.
"""
from dataclasses import asdict
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Reasoning"))
from Infrastructure.Maintenance.portfolio_runner import (
    PUBLIC_OPERATIONS, PROJECT_ID, COMMIT, MAX_ATTEMPTS, project_fingerprint,
)
from Infrastructure.Maintenance.portfolio_feedback import ROUTE
from Tools.plan import WorkUnit, assess_route_fit


ELIGIBLE = {"Ready", "In progress", "Verification", "Continuous"}


def target_key(row):
    return (row["repository"], row["commit"], row["operation"], row["route"])


def generate_intake(root, goals, bindings, heads, existing, state, knowledge,
                    availability, verified_runs, *, execution_python):
    """Return private dispositions and a public-only manifest, never write it.

    goals: complete live snapshot (id, revision, lane, closed, complete).
    bindings: host-reviewed exact goal revision, public adapter and authority.
    heads: independently authenticated public source identities.
    existing/state: current admitted manifest and authenticated execution state.
    verified_runs: independently authenticated successful run ID -> source commit.
    knowledge/availability: native Plan inputs, not inferred from goal status.
    """
    if not isinstance(execution_python, str) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", execution_python):
        raise ValueError("Verified execution Python version required")
    fields = {"id", "repository", "commit", "operation", "route"}
    for j in existing:
        if (type(j) is not dict or set(j) != fields
                or not all(type(v) is str for v in j.values())
                or not PROJECT_ID.fullmatch(j["id"]) or not COMMIT.fullmatch(j["commit"])
                or j["route"] != ROUTE or j["operation"] not in PUBLIC_OPERATIONS
                or PUBLIC_OPERATIONS[j["operation"]][0] != j["repository"]):
            raise ValueError("Unadmitted existing public job")
    goal_map = {g["id"]: g for g in goals}
    if len(goal_map) != len(goals):
        raise ValueError("Duplicate goal identity")
    if len({b["job_id"] for b in bindings}) != len(bindings):
        raise ValueError("Duplicate binding job identity")
    public = {j["id"]: dict(j) for j in existing}
    if len(public) != len(existing):
        raise ValueError("Duplicate existing job identity")
    if len({target_key(j) for j in existing}) != len(existing):
        raise ValueError("Duplicate existing target")
    output = []
    covered = set()
    for b in bindings:
        gid, jid = b["goal_id"], b["job_id"]
        covered.add(gid)
        result = {"goal_id": gid, "job_id": jid}
        output.append(result)

        def disposition(status, reason, **extra):
            result.update(status=status, reason=reason, **extra)

        goal = goal_map.get(gid)
        if goal is None or goal["closed"] or goal["complete"]:
            disposition("DEFERRED", "GOAL_MISSING_OR_CLOSED")
            continue
        if goal["lane"] not in ELIGIBLE:
            disposition("DEFERRED", "GOAL_NOT_IN_ELIGIBLE_LANE")
            continue
        if goal["revision"] != b["goal_revision"]:
            disposition("OPEN", "GOAL_CHANGED_REVIEW_BINDING")
            continue
        if b["authorized"] is not True:
            disposition("OPEN", "BINDING_AUTHORITY_NOT_ESTABLISHED")
            continue
        op, repo = b["operation"], b["repository"]
        if (not PROJECT_ID.fullmatch(jid) or op not in PUBLIC_OPERATIONS
                or PUBLIC_OPERATIONS[op][0] != repo):
            disposition("OPEN", "NO_REVIEWED_PUBLIC_ADAPTER")
            continue
        observed = heads.get(repo, {})
        pin = observed.get("commit", "")
        if observed.get("visibility") != "public" or not COMMIT.fullmatch(pin):
            disposition("OPEN", "CURRENT_PUBLIC_SOURCE_NOT_ESTABLISHED")
            continue
        target = {"id": jid, "repository": repo, "commit": pin,
                  "operation": op, "route": ROUTE}
        matching = next((j for j in public.values()
                         if target_key(j) == target_key(target)), None)
        if matching is not None:
            # Use existing identity, including when another goal shares the work.
            actual_id = matching["id"]
            fp = project_fingerprint(root, matching, python_version=execution_python)
            summary = state.get("jobs", {}).get(actual_id, {})
            row = state.get("route_feedback", {}).get("rows", {}).get(actual_id, {})
            same = (summary.get("fingerprint") == fp
                    and row.get("fingerprint") == fp
                    and row.get("target") == matching
                    and row.get("status") == "RECORDED"
                    and summary.get("status") == row.get("outcome")
                    and summary.get("source_commit") == row.get("source_commit")
                    and summary.get("run_id") == row.get("run_id")
                    and summary.get("attempts") == row.get("attempts")
                    and verified_runs.get(row.get("run_id")) == row.get("source_commit")
                    and bool(row.get("source_commit")))
            if same and row["outcome"] == "PASS":
                disposition("SATISFIED", "EXACT_WORK_ALREADY_VERIFIED",
                            existing_job=actual_id, run_id=row["run_id"])
            elif (summary.get("fingerprint") == fp
                  and summary.get("status") == "FAIL"
                  and summary.get("attempts", 0) >= MAX_ATTEMPTS):
                disposition("BLOCKED", "EXISTING_JOB_RETRY_EXHAUSTED",
                            existing_job=actual_id)
            else:
                disposition("ENROLLED", "EXISTING_JOB_OWNS_EXECUTION",
                            existing_job=actual_id)
            continue
        if jid in public:
            disposition("OPEN", "EXISTING_JOB_PIN_OR_SCOPE_CHANGED")
            continue
        fp = project_fingerprint(root, target, python_version=execution_python)
        work = WorkUnit("goal-intake", jid, op, repo + "@" + pin,
                        "public-linux", fp, "static preflight evidence")
        fit = assess_route_fit(work, ROUTE, knowledge, availability)
        if fit.status != "PASS":
            disposition("OPEN", "ROUTE_REQUIRES_QUALIFICATION",
                        route_fit=asdict(fit))
            continue
        if len(public) >= 20:
            disposition("OPEN", "EXISTING_ENGINE_INTAKE_CAPACITY")
            continue
        public[jid] = target
        disposition("GENERATED", "QUALIFIED_AUTHORIZED_JOB",
                    route_fit=asdict(fit))
    for g in goals:
        if g["id"] not in covered:
            status = ("DEFERRED" if g["closed"] or g["complete"]
                      or g["lane"] not in ELIGIBLE else "OPEN")
            output.append({"goal_id": g["id"], "status": status,
                           "reason": "NO_REVIEWED_BINDING"})
    return {"dispositions": output,
            "manifest": {"schema": 1, "jobs": list(public.values())}}

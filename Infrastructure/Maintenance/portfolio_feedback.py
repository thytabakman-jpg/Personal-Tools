"""Bounded host adapter: project receipts -> scoped evidence for Plan.

No schedule, network, source mutation or live-availability inference. The host
must authenticate the state revision and workflow run before using a snapshot.
"""
import hashlib
import json
import re
from pathlib import Path

HEX40 = re.compile(r"[0-9a-f]{40}\Z")
HEX64 = re.compile(r"[0-9a-f]{64}\Z")
ROUTE = "public-standard-read-only"
SCOPE = "Static preflight only; project tests not executed."


import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "Reasoning"))
def collect_feedback(state_dir, state, fingerprints, projects, operations):
    """Project only active, admitted static preflights; retain gaps explicitly."""
    rows = {}
    for job, target in sorted(projects.items()):
        row = {"job": job, "target": target, "status": "OPEN"}
        rows[job] = row
        try:
            summary = state["jobs"][job]
            receipt_path = Path(state_dir) / (job + ".json")
            if receipt_path.is_symlink():
                raise ValueError("symlink receipt")
            raw = receipt_path.read_bytes()
            receipt = json.loads(raw)
            for key in ("source_commit", "fingerprint", "status", "attempts", "run_id"):
                if summary[key] != receipt[key]:
                    raise ValueError("summary and receipt disagree: " + key)
            if receipt["job"] != job or receipt["target"] != target:
                raise ValueError("job or target mismatch")
            if (target["route"] != ROUTE or target["operation"] not in operations
                    or operations[target["operation"]][0] != target["repository"]
                    or not HEX40.fullmatch(target["commit"])
                    or not HEX40.fullmatch(receipt["source_commit"])
                    or not HEX64.fullmatch(receipt["fingerprint"])
                    or receipt["status"] not in ("PASS", "FAIL")):
                raise ValueError("invalid receipt scope or identity")
            if receipt["fingerprint"] != fingerprints[job]:
                row.update(status="STALE", reason="input fingerprint changed")
                continue
            details = receipt["details"]
            if details.get("target") != target:
                raise ValueError("detail target mismatch")
            if receipt["status"] == "PASS":
                hashes = details.get("source_sha256")
                if (details.get("scope") != SCOPE or not isinstance(hashes, dict)
                        or set(hashes) != set(operations[target["operation"]][1])
                        or any(not isinstance(h, str) or not HEX64.fullmatch(h) for h in hashes.values())):
                    raise ValueError("incomplete static preflight proof")
            row.update(status="RECORDED", outcome=receipt["status"],
                       receipt_sha256=hashlib.sha256(raw).hexdigest(),
                       fingerprint=receipt["fingerprint"], source_commit=receipt["source_commit"],
                       run_id=receipt["run_id"], attempts=receipt["attempts"],
                       elapsed_seconds=details.get("elapsed_seconds"), scope=SCOPE,
                       availability="UNKNOWN")
        except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
            row.update(status="OPEN", reason=str(exc))
    return {"schema": 1, "rows": rows}


def plan_snapshot(feedback, *, state_commit, verified_runs):
    """Build native evidence only from independently admitted public run IDs.

    verified_runs maps run ID to exact source commit after checking the trusted
    workflow result and state provenance. It does not grant dispatch permission.
    """
    from Tools.plan import CapabilityClaim, CapabilityKnowledgeSnapshot, EvidenceRecord
    if feedback.get("schema") != 1 or not HEX40.fullmatch(state_commit):
        raise ValueError("invalid persisted feedback basis")
    claims, evidence = [], []
    for job, row in sorted(feedback["rows"].items()):
        if row["status"] != "RECORDED" or row["run_id"] is None or verified_runs.get(row["run_id"]) != row["source_commit"]:
            continue
        target = row["target"]
        cid = "portfolio:" + job
        eid = "receipt:" + row["receipt_sha256"]
        workload = target["repository"] + "@" + target["commit"]
        evidence.append(EvidenceRecord(eid, cid, "DIRECT_OBSERVATION", state_commit + ":" + job,
                                       row["fingerprint"], workload, "public-linux", row["outcome"],
                                       True, (SCOPE, "Live availability is separate.")))
        claims.append(CapabilityClaim(cid, "GITHUB", ROUTE, (target["operation"],),
                                      "VERIFIED_RELATIVE" if row["outcome"] == "PASS" else "OPEN",
                                      (eid,), (workload,), ("public-linux",),
                                      limitations=(SCOPE,)))
    return CapabilityKnowledgeSnapshot("portfolio-feedback-v1", state_commit, tuple(claims), tuple(evidence))

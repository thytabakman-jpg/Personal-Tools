"""Read-only capability inventory reconciliation for the existing host queue.

This detects public source changes, not live external availability or semantic
qualification. Pending observations need an authorized canonical reconciliation.
"""
import hashlib
import re
from pathlib import Path

KB = "Reasoning/Documentation/Capability Knowledge Base.md"
CLAIM = re.compile(r"[A-Z][A-Z0-9-]+\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def inventory(root, paths):
    root = Path(root)
    def read(name):
        p = root / name
        if p.is_symlink() or not p.is_file():
            raise ValueError("Missing regular source: " + name)
        return p.read_bytes()
    raw = read(KB)
    section = raw.decode("utf-8").split("### 3.1 Stable core route-claim register\n", 1)[1].split("\n## ", 1)[0]
    claims = {}
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if not CLAIM.fullmatch(cells[0]):
            continue
        if len(cells) != 9 or cells[0] in claims:
            raise ValueError("Invalid or duplicate claim: " + cells[0])
        claims[cells[0]] = blob(line.encode("utf-8"))
    if not claims:
        raise ValueError("Empty claim register")
    files = {}
    for name in sorted(set(paths)):
        if (name.startswith(("Reasoning/Tools/", "Reasoning/ICC/", "Reasoning/Documentation/Tool Specifications/", ".github/workflows/"))
                and name.endswith((".py", ".md", ".yml", ".yaml"))):
            if Path(name).is_absolute() or ".." in Path(name).parts:
                raise ValueError("Unsafe source path")
            files[name] = blob(read(name))
    return {"document_blob": blob(raw), "claims": claims, "source_files": files}


def reconcile_inventory(root, paths, source_commit, previous=None):
    if not SHA.fullmatch(source_commit):
        raise ValueError("Source commit identity required")
    previous = previous or {}
    prior = previous.get("last_known")
    pending = dict(previous.get("pending", {}))
    reviewed = dict(previous.get("reviewed", {}))
    try:
        current = inventory(root, paths)
    except (OSError, ValueError, IndexError, UnicodeError) as exc:
        return {"schema": 1, "source_commit": source_commit, "status": "OPEN",
                "reason": str(exc), "last_known": prior, "pending": pending, "reviewed": reviewed,
                "external_availability": "UNKNOWN"}
    if prior is not None:
        for kind in ("claims", "source_files", "document"):
            if kind == "document":
                before, after = {KB: prior["document_blob"]}, {KB: current["document_blob"]}
            else:
                before, after = prior[kind], current[kind]
            for key in sorted(before.keys() | after.keys()):
                old, new = before.get(key), after.get(key)
                if old != new:
                    event = {"kind": kind, "key": key, "before": old, "after": new,
                             "source_commit": source_commit,
                             "disposition": "ADDED" if old is None else "REMOVED" if new is None else "CHANGED"}
                    event_id = blob(repr(tuple(event.values())).encode())
                    pending[event_id] = event
    return {"schema": 1, "source_commit": source_commit, "status": "OBSERVED_RELATIVE",
            "last_known": current, "pending": pending, "reviewed": reviewed,
            "external_availability": "UNKNOWN"}


def check_consumption(state, *, document_blob, claim_ids):
    """Check source identity and declared claim coverage, not live route fit."""
    current = state.get("last_known") or {}
    ids = tuple(sorted(set(claim_ids)))
    if state.get("status") != "OBSERVED_RELATIVE" or not ids:
        return "OPEN"
    if current.get("document_blob") != document_blob:
        return "STALE"
    if not set(ids) <= current.get("claims", {}).keys():
        return "OPEN"
    if any(e["kind"] in ("source_files", "document") or e["key"] in ids for e in state.get("pending", {}).values()):
        return "OPEN"
    return "PASS_RELATIVE"


def acknowledge_inventory(state, event_ids, *, document_blob, review_receipt):
    """Authorized host admits a review receipt; this function cannot authenticate it."""
    if (state.get("status") != "OBSERVED_RELATIVE"
            or state["last_known"]["document_blob"] != document_blob
            or not isinstance(review_receipt, str) or not review_receipt.strip()):
        raise ValueError("Current canonical review receipt required")
    ids = tuple(event_ids)
    pending, reviewed = dict(state["pending"]), dict(state["reviewed"])
    if not ids or len(set(ids)) != len(ids) or not set(ids) <= pending.keys():
        raise ValueError("Unknown or duplicate event")
    for event_id in ids:
        reviewed[event_id] = {"event": pending.pop(event_id), "document_blob": document_blob,
                              "review_receipt": review_receipt}
    return {**state, "pending": pending, "reviewed": reviewed}

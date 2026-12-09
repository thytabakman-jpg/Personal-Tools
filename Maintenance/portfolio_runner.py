"""Host-side bounded execution queue; no AI service or ChatGPT required.

Only the fixed public-repository jobs below are admitted. No arbitrary
commands, private inputs, network calls, or source mutation are supported.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
MAX_ATTEMPTS = 2
SCHEMA = 1
JOBS = ("source-architecture", "native-integration")
TIMEOUT = 240


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def selected_paths(root):
    names = git(root, "ls-files", "-z").decode("utf-8").split("\0")
    return sorted(p for p in names if p.endswith((".py", ".md", ".yml"))
                  and not p.startswith("Execution State/"))


def digest(root, paths):
    h = hashlib.sha256()
    for name in paths:
        path = root / name
        if path.is_symlink() or not path.is_file():
            raise ValueError("Expected regular tracked file: " + name)
        h.update(name.encode("utf-8") + b"\0")
        h.update(hashlib.sha256(path.read_bytes()).digest())
    h.update(sys.version.split()[0].encode("ascii"))
    return h.hexdigest()


def fingerprint(root, job, paths):
    relevant = [p for p in paths if p.endswith(".py") or
                (job == "source-architecture" and p.endswith(".md"))]
    return digest(root, relevant)


def atomic_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                     delete=False) as tmp:
        json.dump(value, tmp, indent=2, sort_keys=True)
        tmp.write("\n")
        name = tmp.name
    os.replace(name, path)


def load_state(path):
    if not path.exists():
        return {"schema": SCHEMA, "jobs": {}}
    state = json.loads(path.read_text(encoding="utf-8"))
    if state.get("schema") != SCHEMA or not isinstance(state.get("jobs"), dict):
        raise ValueError("Unsupported execution state")
    for job, row in state["jobs"].items():
        if (job not in JOBS or not isinstance(row, dict)
                or row.get("status") not in {"PASS", "FAIL"}
                or type(row.get("attempts")) is not int
                or not 1 <= row["attempts"] <= MAX_ATTEMPTS
                or not isinstance(row.get("fingerprint"), str)):
            raise ValueError("Invalid execution receipt")
    return state


def pending(state, fingerprints):
    return [job for job in JOBS if
            state["jobs"].get(job, {}).get("fingerprint") != fingerprints[job]
            or (state["jobs"][job]["status"] == "FAIL"
                and state["jobs"][job]["attempts"] < MAX_ATTEMPTS)]


def source_architecture(root):
    # Import the actual repository tools, not a new implementation.
    sys.path.insert(0, str(root))
    from Tools.architect import static_source_relationships, cyclic_components
    paths = [p for p in selected_paths(root) if p.endswith((".py", ".md"))]
    sources = {p: (root / p).read_text(encoding="utf-8") for p in paths}
    result = static_source_relationships(sources)
    graph = {p: set() for p in sources}
    for edge in result["references"]:
        if edge["target"] in graph:
            graph[edge["source"]].add(edge["target"])
    result["cycles"] = cyclic_components(graph)
    result["file_count"] = len(sources)
    result["interpretation"] = ("Declared static references only; outside-basis "
                                "findings and cycles are review candidates, not proven defects.")
    ok = not any(r["reason"] == "PYTHON_PARSE_FAILED" for r in result["unresolved"])
    return ok, result


def execute(root, job):
    if job == "source-architecture":
        # Isolate native import/analysis and enforce the same timeout as tests.
        cmd = [sys.executable, str(Path(__file__).resolve()), "--architecture-worker"]
    elif job == "native-integration":
        cmd = [sys.executable, "-m", "unittest", "discover", "-s", "Tests",
               "-p", "test_integration.py", "-v"]
    else:
        raise ValueError("Unknown job")
    started = time.monotonic()
    try:
        proc = subprocess.run(cmd, cwd=root, text=True, capture_output=True,
                              timeout=TIMEOUT, check=False)
        output = {"exit_code": proc.returncode, "stdout": proc.stdout,
                  "stderr": proc.stderr}
        if job == "source-architecture" and proc.returncode in (0, 1):
            try:
                output["analysis"] = json.loads(proc.stdout)
            except ValueError:
                return False, {"error": "invalid architecture output", **output}
        return proc.returncode == 0, {**output, "elapsed_seconds": round(time.monotonic()-started, 3)}
    except subprocess.TimeoutExpired:
        return False, {"error": "timeout", "elapsed_seconds": TIMEOUT}
    except OSError as exc:
        return False, {"error": str(exc)}


def run(root, state_dir, executor=execute):
    state_path = state_dir / "state.json"
    state = load_state(state_path)
    paths = selected_paths(root)
    fingerprints = {job: fingerprint(root, job, paths) for job in JOBS}
    jobs = pending(state, fingerprints)
    head = git(root, "rev-parse", "HEAD").decode().strip()
    # Parallel read-only lanes. Only this coordinator writes receipts.
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {job: pool.submit(executor, root, job) for job in jobs}
        for job in jobs:
            try:
                ok, details = futures[job].result()
            except Exception as exc:
                ok, details = False, {"error": repr(exc)}
            # Do not certify input that changed during execution.
            if fingerprint(root, job, selected_paths(root)) != fingerprints[job]:
                raise RuntimeError("Source changed during execution")
            prior = state["jobs"].get(job, {})
            attempt = prior.get("attempts", 0) + 1 if prior.get("fingerprint") == fingerprints[job] else 1
            report = {"job": job, "source_commit": head, "fingerprint": fingerprints[job],
                      "status": "PASS" if ok else "FAIL", "attempts": attempt,
                      "python": sys.version.split()[0],
                      "run_id": os.environ.get("GITHUB_RUN_ID"), "details": details}
            atomic_json(state_dir / (job + ".json"), report)
            state["jobs"][job] = {k: report[k] for k in
                                  ("source_commit", "fingerprint", "status", "attempts", "run_id")}
            atomic_json(state_path, state)
    blocked = [job for job, row in state["jobs"].items() if row["status"] == "FAIL"]
    print(json.dumps({"executed": jobs, "blocked": blocked, "state": state}, sort_keys=True))
    return 1 if blocked else 0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--state-dir", type=Path)
    parser.add_argument("--architecture-worker", action="store_true")
    args = parser.parse_args()
    if args.architecture_worker:
        ok, result = source_architecture(ROOT)
        print(json.dumps(result, sort_keys=True))
        return 0 if ok else 1
    if args.state_dir is None:
        parser.error("--state-dir required")
    if args.state_dir.resolve() == ROOT:
        parser.error("state directory must not be source root")
    return run(ROOT, args.state_dir.resolve())


if __name__ == "__main__":
    raise SystemExit(main())

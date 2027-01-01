"""Host-side bounded execution queue; no AI service or ChatGPT required.

Fixed native jobs and explicitly enrolled public static preflights share one
state reference. No arbitrary commands, private inputs, or source mutation.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
import re
import urllib.request
from pathlib import Path
import subprocess
import sys
import tempfile
import time

if __package__:
    from .portfolio_feedback import collect_feedback
    from .capability_inventory import reconcile_inventory
else:
    from portfolio_feedback import collect_feedback
    from capability_inventory import reconcile_inventory

ROOT = Path(__file__).resolve().parents[2]
MAX_ATTEMPTS = 2
SCHEMA = 1
JOBS = ("source-architecture", "native-integration")
TIMEOUT = 240
INTAKE = "Infrastructure/Maintenance/portfolio_jobs.json"
PROJECT_ID = re.compile(r"project-[a-z0-9-]{1,60}\Z")
COMMIT = re.compile(r"[0-9a-f]{40}\Z")
PUBLIC_OPERATIONS = {
    "exporter-regression-preflight": ("AI-Conversation-Exporter", (
        "tests/export.test.js", "extension/manifest.json", "extension/shared.js",
        "extension/chatgpt.js", "extension/claude.js", "extension/popup.js",
        "extension/background.js", "extension/offscreen.js", "standalone-console.js")),
    "paperforge-regression-preflight": ("PaperForge", (
        "package.json", "src/tests/document-integrity.test.ts",
        "src/tests/digital-sign-pdf.test.ts")),
}
MAX_SOURCE_BYTES = 2 * 1024 * 1024


def project_jobs(root):
    path = root / INTAKE
    if not path.exists():
        return {}
    if path.is_symlink() or not path.is_file():
        raise ValueError("Invalid intake path")
    data = json.loads(path.read_text(encoding="utf-8"))
    if type(data) is not dict or set(data) != {"schema", "jobs"} or data["schema"] != 1:
        raise ValueError("Invalid intake envelope")
    if type(data["jobs"]) is not list or len(data["jobs"]) > 20:
        raise ValueError("Invalid intake workload count")
    jobs = {}
    for row in data["jobs"]:
        if (type(row) is not dict or set(row) != {"id", "repository", "commit", "operation", "route"}
                or not all(type(v) is str for v in row.values())
                or not PROJECT_ID.fullmatch(row["id"]) or row["id"] in jobs
                or not COMMIT.fullmatch(row["commit"])
                or row["route"] != "public-standard-read-only"
                or row["operation"] not in PUBLIC_OPERATIONS
                or PUBLIC_OPERATIONS[row["operation"]][0] != row["repository"]):
            raise ValueError("Unadmitted project job")
        jobs[row["id"]] = row
    return jobs


def project_fingerprint(root, row, *, python_version=None):
    h = hashlib.sha256()
    h.update(json.dumps(row, sort_keys=True, separators=(",", ":")).encode())
    h.update((root / "Infrastructure/Maintenance/portfolio_runner.py").read_bytes())
    h.update((python_version or sys.version.split()[0]).encode())
    return h.hexdigest()


def fetch_public_source(repository, commit, path):
    # Only fixed public repositories, full commit pins and adapter-owned paths
    # arrive here. No credentials, private inputs or execution of remote code.
    url = "https://raw.githubusercontent.com/thytabakman-jpg/" + repository + "/" + commit + "/" + path
    request = urllib.request.Request(url, headers={"User-Agent": "Personal-Tools-static-preflight"})
    with urllib.request.urlopen(request, timeout=15) as response:
        data = response.read(MAX_SOURCE_BYTES + 1)
    if len(data) > MAX_SOURCE_BYTES:
        raise ValueError("Source exceeds bounded preflight size")
    return data


def execute_project(row, fetch=fetch_public_source):
    started = time.monotonic()
    repo, paths = PUBLIC_OPERATIONS[row["operation"]]
    try:
        files = {}
        for path in paths:
            if time.monotonic() - started > TIMEOUT - 20:
                raise TimeoutError("Preflight deadline")
            files[path] = fetch(repo, row["commit"], path)
        hashes = {path: hashlib.sha256(data).hexdigest() for path, data in files.items()}
        if row["operation"] == "exporter-regression-preflight":
            manifest = json.loads(files["extension/manifest.json"])
            if manifest.get("manifest_version") != 3:
                raise ValueError("Unexpected extension manifest version")
            # Parse only; never execute repository JavaScript.
            for path, data in files.items():
                if path.endswith(".js"):
                    proc = subprocess.run(["node", "--check"], input=data,
                                          capture_output=True, timeout=5, check=False)
                    if proc.returncode:
                        raise ValueError("JavaScript parse failed: " + path)
            checks = ["manifest v3", "required source retrieval", "JavaScript syntax"]
        else:
            manifest = json.loads(files["package.json"])
            if manifest.get("scripts", {}).get("test:run") != "vitest run":
                raise ValueError("Test entry point changed")
            if any(not files[path].strip() for path in paths):
                raise ValueError("Empty required test/source file")
            checks = ["test:run entry point", "required test-source retrieval"]
        return True, {"target": row, "source_sha256": hashes, "checks": checks,
                      "scope": "Static preflight only; project tests not executed.",
                      "elapsed_seconds": round(time.monotonic() - started, 3)}
    except Exception as exc:
        return False, {"target": row, "error": repr(exc),
                       "elapsed_seconds": round(time.monotonic() - started, 3)}


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def selected_paths(root):
    names = git(root, "ls-files", "-z").decode("utf-8").split("\0")
    return sorted(p for p in names if p.endswith((".py", ".md", ".yml", ".yaml"))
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
        if ((job not in JOBS and not PROJECT_ID.fullmatch(job)) or not isinstance(row, dict)
                or row.get("status") not in {"PASS", "FAIL"}
                or type(row.get("attempts")) is not int
                or not 1 <= row["attempts"] <= MAX_ATTEMPTS
                or not isinstance(row.get("fingerprint"), str)):
            raise ValueError("Invalid execution receipt")
    return state


def pending(state, fingerprints, jobs=JOBS):
    return [job for job in jobs if
            state["jobs"].get(job, {}).get("fingerprint") != fingerprints[job]
            or (state["jobs"][job]["status"] == "FAIL"
                and state["jobs"][job]["attempts"] < MAX_ATTEMPTS)]


def source_architecture(root):
    # Import the actual repository tools, not a new implementation.
    sys.path.insert(0, str(root / "Reasoning" if (root / "Reasoning").is_dir() else root))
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
        proc = subprocess.run(cmd, cwd=root / "Reasoning" if job == "native-integration" else root, text=True, capture_output=True,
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


def run(root, state_dir, executor=execute, project_executor=execute_project):
    state_path = state_dir / "state.json"
    state = load_state(state_path)
    paths = selected_paths(root)
    fingerprints = {job: fingerprint(root, job, paths) for job in JOBS}
    projects = project_jobs(root)
    fingerprints.update({job: project_fingerprint(root, row) for job, row in projects.items()})
    active = (*JOBS, *projects)
    jobs = pending(state, fingerprints, active)
    head = git(root, "rev-parse", "HEAD").decode().strip()
    # Parallel read-only lanes. Only this coordinator writes receipts.
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {job: (pool.submit(project_executor, projects[job]) if job in projects
                         else pool.submit(executor, root, job)) for job in jobs}
        for job in jobs:
            try:
                ok, details = futures[job].result()
            except Exception as exc:
                ok, details = False, {"error": repr(exc)}
            # Do not certify input that changed during execution.
            current = (project_fingerprint(root, project_jobs(root)[job]) if job in projects
                       else fingerprint(root, job, selected_paths(root)))
            if current != fingerprints[job]:
                raise RuntimeError("Source changed during execution")
            prior = state["jobs"].get(job, {})
            attempt = prior.get("attempts", 0) + 1 if prior.get("fingerprint") == fingerprints[job] else 1
            report = {"job": job, "source_commit": head, "fingerprint": fingerprints[job],
                      "status": "PASS" if ok else "FAIL", "attempts": attempt,
                      "python": sys.version.split()[0],
                      "run_id": os.environ.get("GITHUB_RUN_ID"), "details": details}
            if job in projects:
                report["target"] = projects[job]
            atomic_json(state_dir / (job + ".json"), report)
            state["jobs"][job] = {k: report[k] for k in
                                  ("source_commit", "fingerprint", "status", "attempts", "run_id")}
            atomic_json(state_path, state)
    feedback = collect_feedback(state_dir, state, fingerprints, projects, PUBLIC_OPERATIONS)
    if state.get("route_feedback") != feedback:
        state["route_feedback"] = feedback
        atomic_json(state_path, state)
    inventory = reconcile_inventory(root, selected_paths(root), head, state.get("capability_inventory"))
    if state.get("capability_inventory") != inventory:
        state["capability_inventory"] = inventory
        atomic_json(state_path, state)
    blocked = [job for job in active if state["jobs"].get(job, {}).get("status") == "FAIL"]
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

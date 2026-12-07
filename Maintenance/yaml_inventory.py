"""Read-only local inventory of YAML files and candidate consumers.

Uses Python standard library and read-only Git commands only. It does not make
network requests, execute YAML, or modify the scanned repository.
"""
from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from urllib.parse import quote

VERSION = "1.0"
DEFAULT_MAX_FILE_BYTES = 2 * 1024 * 1024
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__",
             ".mypy_cache", ".pytest_cache", ".tox"}
HISTORICAL = {"archive", "archives", "historical", "history", "legacy",
              "provenance", "snapshot", "snapshots", "retired",
              "superseded", "deprecated"}
META_KEYS = {"purpose", "description", "goal", "responsibility", "owner",
             "authority", "type", "kind", "status", "lifecycle_status",
             "schema_version", "version", "source", "repository"}
ROOT_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_.-]*):(?:[ \t]*(.*))?$")
STATUS_KEY = re.compile(
    r"^\s*([A-Za-z_][A-Za-z0-9_.-]*(?:status|state|active)[A-Za-z0-9_.-]*):"
    r"\s*(.*?)\s*(?:#.*)?$", re.I
)
DYNAMIC = (
    ("yaml_parser_call", re.compile(
        r"\b(?:yaml|ruamel\.yaml)\.(?:safe_load|load|load_all)\s*\(", re.I)),
    ("yaml_loader_helper", re.compile(
        r"\b(?:safe_load|load_yaml|read_yaml|parse_yaml)\s*\(", re.I)),
    ("yaml_glob", re.compile(
        r"(?:glob|rglob)\s*\([^)\n]*\*\.ya?ml|['\"][^'\"]*\*\.ya?ml['\"]", re.I)),
    ("yaml_extension_check", re.compile(
        r"\.suffix\s*\.lower\(\)\s*in\s*\([^)\n]*\.ya?ml|endswith\s*\([^)\n]*\.ya?ml",
        re.I)),
)
CSV_FIELDS = (
    "path", "work_item_id", "pipeline_state", "assessment_status", "conversion_status",
    "tracked", "working_tree_state", "bytes", "working_tree_blob_sha",
    "primary_category", "role_tags", "responsibility_summary",
    "responsibility_hypothesis", "disposition_hint", "owner", "authority",
    "root_status_signals", "all_status_signals", "top_level_keys",
    "metadata_fields", "historical_path_signal", "opening_excerpt",
    "dependency_reference_count", "exact_path_reference_count",
    "basename_reference_count", "candidate_consumers",
)


def _git(root, *args):
    command = ["git", "-C", str(root), *args]
    try:
        return subprocess.run(command, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, check=False)
    except OSError as exc:
        return subprocess.CompletedProcess(command, 127, b"", str(exc).encode())


def _walk(root):
    result = []
    for current, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = sorted(d for d in dirs
                         if d not in SKIP_DIRS and not (Path(current) / d).is_symlink())
        for name in names:
            path = Path(current) / name
            if not path.is_symlink():
                result.append(path.relative_to(root).as_posix())
    return sorted(set(result), key=str.casefold)


def _inventory(repo_path, tracked_only=False):
    requested = Path(repo_path).expanduser().resolve()
    if not requested.is_dir():
        raise ValueError("REPOSITORY_DIRECTORY_NOT_FOUND")
    probe = _git(requested, "rev-parse", "--show-toplevel")
    if probe.returncode:
        paths = _walk(requested)
        return requested, paths, set(), {
            "git_available": False, "branch": None, "commit": None,
            "tree": None, "working_tree_dirty": None,
            "tracked_file_count": 0, "untracked_file_count": len(paths),
            "inventory_source": "filesystem_walk_git_metadata_unavailable",
        }
    root = Path(os.fsdecode(probe.stdout.strip())).resolve()
    tracked_result = _git(root, "ls-files", "-z")
    all_result = _git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    if tracked_result.returncode or all_result.returncode:
        raise RuntimeError("GIT_FILE_INVENTORY_FAILED")
    tracked = {os.fsdecode(x) for x in tracked_result.stdout.split(b"\0") if x}
    all_paths = {os.fsdecode(x) for x in all_result.stdout.split(b"\0") if x}
    paths = tracked if tracked_only else tracked | all_paths
    def out(*args):
        r = _git(root, *args)
        return os.fsdecode(r.stdout.strip()) if r.returncode == 0 else None
    status = _git(root, "status", "--porcelain", "--untracked-files=all")
    return root, sorted(paths, key=str.casefold), tracked, {
        "git_available": True,
        "branch": out("branch", "--show-current"),
        "commit": out("rev-parse", "HEAD"),
        "tree": out("rev-parse", "HEAD^{tree}"),
        "working_tree_dirty": bool(status.stdout.strip()) if status.returncode == 0 else None,
        "tracked_file_count": len(tracked),
        "untracked_file_count": len(all_paths - tracked),
        "inventory_source": "git_ls_files",
    }


def _blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def _work_item_id(root, relative):
    # Repository-relative path keeps the ID stable across different local checkouts.
    return hashlib.sha256(relative.encode("utf-8")).hexdigest()[:16]


def _read_text(path, limit):
    try:
        size = path.stat().st_size
        if size > limit:
            return None, "SIZE_LIMIT_EXCEEDED", size
        data = path.read_bytes()
    except OSError as exc:
        return None, "READ_ERROR:" + type(exc).__name__, None
    if b"\0" in data[:8192]:
        return None, "BINARY_CONTENT", len(data)
    try:
        return data.decode("utf-8-sig"), "READ", len(data)
    except UnicodeDecodeError:
        return data.decode("utf-8-sig", errors="replace"), "UTF8_REPLACED", len(data)


def _scalar(value):
    value = value.strip()
    if value in {"|", ">", "|-", ">-", "|+", ">+"}:
        return ""
    value = re.split(r"\s+#", value, maxsplit=1)[0].strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        value = value[1:-1]
    return value[:600]


def _metadata(text):
    lines = text.splitlines()
    keys, fields, root_status, all_status = [], {}, [], []
    for i, line in enumerate(lines):
        match = ROOT_KEY.match(line)
        if match:
            key, raw = match.group(1), match.group(2) or ""
            keys.append(key)
            value = _scalar(raw)
            if key.casefold() in META_KEYS:
                if not value and raw.strip() in {"|", ">", "|-", ">-", "|+", ">+"}:
                    block = []
                    for following in lines[i + 1:]:
                        if following.strip() and not following[0].isspace():
                            break
                        if following.strip():
                            block.append(following.strip())
                    value = " ".join(block)[:600]
                if value:
                    fields[key] = value
        status = STATUS_KEY.match(line)
        if status:
            item = {"line": i + 1, "key": status.group(1),
                    "value": _scalar(status.group(2))}
            all_status.append(item)
            if not line[:1].isspace():
                root_status.append(item)
    opening = " ".join(x.strip() for x in lines[:18] if x.strip())[:420]
    return {
        "top_level_keys": list(dict.fromkeys(keys)),
        "metadata_fields": fields,
        "root_status_signals": root_status[:20],
        "all_status_signals": all_status[:40],
        "opening_excerpt": opening,
    }


def _classify(path, fields):
    lower = path.casefold()
    parts = {p.casefold() for p in Path(path).parts}
    name = Path(path).name.casefold()
    tags = []
    workflow = lower.startswith(".github/workflows/") or "/.github/workflows/" in lower
    historical = bool(parts & HISTORICAL)
    if workflow:
        tags.append("workflow_definition")
    if historical:
        tags.append("historical_path_signal")
    if any(x in name for x in ("state", "current", "status", "snapshot")):
        tags.append("state_or_currentness")
    if any(x in name for x in ("registry", "register", "catalog", "index", "manifest")):
        tags.append("registry_or_index")
    if any(x in name for x in ("schema", "contract", "policy", "protocol", "interface", "spec")):
        tags.append("schema_or_contract")
    if any(x in name for x in ("config", "setting", "profile", "environment")):
        tags.append("configuration")
    if any(x in name for x in ("goal", "workstream", "backlog", "campaign", "queue", "portfolio")):
        tags.append("operational_state_or_work_queue")
    if not tags:
        tags.append("structured_data")

    choices = [
        (workflow, "workflow_definition",
         "GitHub Actions workflow definition; enabled state and runner use need separate inspection.",
         "RETAIN_WHILE_WORKFLOW_IS_AN_ACTIVE_GITHUB_CONSUMER"),
        (historical, "historical_or_provenance_candidate",
         "Historical/archive/provenance path candidate; check consumers and preserve provenance before consolidation.",
         "ASSESS_FOR_MARKDOWN_ARCHIVE_AFTER_CONSUMER_CHECK"),
        ("state_or_currentness" in tags, "state_or_currentness",
         "Likely state/status/currentness record; identify its owner, freshness rules and readers.",
         "RETAIN_UNTIL_AUTHORITATIVE_STATE_CONSUMERS_ARE_REPLACED"),
        ("registry_or_index" in tags, "registry_or_index",
         "Likely registry/index/catalogue/manifest; identify indexed objects and readers.",
         "ASSESS_FOR_MARKDOWN_OR_CONSOLIDATION_WITH_CONSUMER_EVIDENCE"),
        ("schema_or_contract" in tags, "schema_or_contract",
         "Likely schema/contract/policy/protocol/interface; identify validators and consumers.",
         "RETAIN_UNTIL_VALIDATORS_AND_CONSUMERS_ARE_REPLACED"),
        ("configuration" in tags, "configuration",
         "Likely configuration/profile data; locate the loader and active deployment.",
         "RETAIN_UNTIL_CONFIGURATION_LOADER_IS_REPLACED"),
        ("operational_state_or_work_queue" in tags, "operational_state_or_work_queue",
         "Likely operational queue/campaign/portfolio data; verify live readers and writers.",
         "ASSESS_LIVE_READERS_AND_WRITERS_BEFORE_CONVERSION"),
    ]
    selected = next((item for item in choices if item[0]), None)
    if selected:
        _, category, hypothesis, disposition = selected
    else:
        category = "structured_data"
        hypothesis = "Structured YAML data; responsibility requires content and consumer review."
        disposition = "UNASSESSED_REVIEW_CONTENT_OWNER_AND_CONSUMERS"
    summary = " | ".join(dict.fromkeys(
        fields[k] for k in ("purpose", "description", "responsibility", "goal") if fields.get(k)
    ))[:1000] or hypothesis
    return category, tags, hypothesis, disposition, summary, historical


def _reference_pattern(records):
    aliases, exact, encoded, windows = {}, set(), set(), set()
    for record in records:
        path = record["path"]
        for alias, kind in (
            (path, exact), (quote(path, safe="/"), encoded),
            (path.replace("/", "\\"), windows), (Path(path).name, None),
        ):
            key = alias.casefold()
            aliases.setdefault(key, set()).add(path)
            if kind is not None:
                kind.add(key)
    ordered = sorted(aliases, key=lambda x: (-len(x), x))
    if not ordered:
        return None, aliases, exact, encoded, windows
    expression = r"(?<![A-Za-z0-9_-])(" + "|".join(
        re.escape(x) for x in ordered
    ) + r")(?![A-Za-z0-9_-])"
    return re.compile(expression, re.I), aliases, exact, encoded, windows


def _references(root, paths, records, limit):
    pattern, aliases, exact, encoded, windows = _reference_pattern(records)
    if not pattern:
        return [], [], {"text_files_scanned": 0, "large_files_skipped": 0,
                        "binary_files_skipped": 0, "read_errors": 0}
    deps, dynamic = {}, []
    scanned = large = binary = errors = 0
    for source in paths:
        path = root / Path(source)
        if not path.is_file() or path.is_symlink():
            continue
        text, state, _ = _read_text(path, limit)
        if state == "SIZE_LIMIT_EXCEEDED":
            large += 1
            continue
        if state == "BINARY_CONTENT":
            binary += 1
            continue
        if state.startswith("READ_ERROR"):
            errors += 1
            continue
        if text is None:
            continue
        scanned += 1
        lines = text.splitlines()
        for line_no, line in enumerate(lines, 1):
            for signal, regex in DYNAMIC:
                if regex.search(line) and len(dynamic) < 5000:
                    dynamic.append({"source_path": source, "signal": signal,
                                    "line": line_no, "snippet": line.strip()[:260]})
        starts = [0] + [m.end() for m in re.finditer("\n", text)]
        for match in pattern.finditer(text):
            alias = match.group(1).casefold()
            targets = aliases.get(alias, set())
            if not targets:
                continue
            if alias in exact:
                kind, priority = "exact_path", 4
            elif alias in encoded:
                kind, priority = "url_encoded_path", 3
            elif alias in windows:
                kind, priority = "windows_path", 3
            else:
                kind, priority = "basename_only", 1
            line_index = bisect.bisect_right(starts, match.start()) - 1
            line_no = line_index + 1
            snippet = lines[line_index].strip()[:260] if line_index < len(lines) else ""
            for target in targets:
                if target == source:
                    continue
                key = (target, source)
                item = deps.get(key)
                if item is None:
                    deps[key] = {
                        "target_path": target, "source_path": source,
                        "reference_kind": kind, "matched_alias": match.group(1),
                        "line": line_no, "snippet": snippet,
                        "ambiguous_alias": len(targets) > 1,
                        "match_count": 1, "_priority": priority,
                    }
                else:
                    item["match_count"] += 1
                    if priority > item["_priority"]:
                        item.update({
                            "reference_kind": kind, "matched_alias": match.group(1),
                            "line": line_no, "snippet": snippet,
                            "ambiguous_alias": len(targets) > 1, "_priority": priority,
                        })
    result = []
    for item in deps.values():
        item.pop("_priority", None)
        result.append(item)
    result.sort(key=lambda x: (x["target_path"].casefold(),
                               x["source_path"].casefold(), x["line"]))
    dynamic.sort(key=lambda x: (x["source_path"].casefold(), x["line"], x["signal"]))
    return result, dynamic, {
        "text_files_scanned": scanned, "large_files_skipped": large,
        "binary_files_skipped": binary, "read_errors": errors,
    }


def scan_repository(repo_path, *, max_file_bytes=DEFAULT_MAX_FILE_BYTES,
                    tracked_only=False, skip_reference_scan=False,
                    expected_count=None):
    """Return a read-only inventory; no source-repository mutations occur."""
    if type(max_file_bytes) is not int or max_file_bytes < 1:
        raise ValueError("MAX_FILE_BYTES_MUST_BE_POSITIVE")
    root, paths, tracked, basis = _inventory(repo_path, tracked_only)
    yaml_paths = [p for p in paths if p.casefold().endswith((".yaml", ".yml"))]
    records = []
    missing = too_large = binary = read_errors = 0
    for relative in yaml_paths:
        path = root / Path(relative)
        is_tracked = relative in tracked
        if not path.is_file():
            missing += 1
            records.append({
                "path": relative, "work_item_id": _work_item_id(root, relative),
                "pipeline_state": "DISCOVERED", "assessment_status": "UNASSESSED",
                "conversion_status": "NOT_STARTED", "tracked": is_tracked,
                "working_tree_state": "MISSING_FROM_WORKTREE", "bytes": None,
                "working_tree_blob_sha": None, "primary_category": "unassessed_missing_file",
                "role_tags": [], "responsibility_summary": "Tracked path is absent from the working tree.",
                "responsibility_hypothesis": "Restore or explicitly disposition the missing working-tree file.",
                "disposition_hint": "OPEN_MISSING_FROM_WORKTREE", "owner": None, "authority": None,
                "root_status_signals": [], "all_status_signals": [], "top_level_keys": [],
                "metadata_fields": {}, "historical_path_signal": False, "opening_excerpt": "",
                "dependency_reference_count": 0, "exact_path_reference_count": 0,
                "basename_reference_count": 0, "candidate_consumers": [],
            })
            continue
        try:
            size = path.stat().st_size
            if size <= max_file_bytes:
                raw = path.read_bytes()
                blob = _blob_sha(raw)
                if b"\0" in raw[:8192]:
                    text, state = None, "BINARY_CONTENT"
                else:
                    try:
                        text, state = raw.decode("utf-8-sig"), "READ"
                    except UnicodeDecodeError:
                        text, state = raw.decode("utf-8-sig", errors="replace"), "UTF8_REPLACED"
            else:
                text, state = None, "SIZE_LIMIT_EXCEEDED"
                digest = hashlib.sha1()
                digest.update(b"blob " + str(size).encode("ascii") + b"\0")
                with path.open("rb") as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        digest.update(chunk)
                blob = digest.hexdigest()
        except OSError:
            size, blob, text, state = None, None, None, "READ_ERROR"
        if state == "SIZE_LIMIT_EXCEEDED":
            too_large += 1
        elif state == "BINARY_CONTENT":
            binary += 1
        elif state.startswith("READ_ERROR"):
            read_errors += 1
        data = _metadata(text) if text is not None else {
            "top_level_keys": [], "metadata_fields": {}, "root_status_signals": [],
            "all_status_signals": [], "opening_excerpt": "",
        }
        fields = data["metadata_fields"]
        category, tags, hypothesis, disposition, summary, historical = _classify(relative, fields)
        records.append({
            "path": relative, "work_item_id": _work_item_id(root, relative),
            "pipeline_state": "DISCOVERED", "assessment_status": "UNASSESSED",
            "conversion_status": "NOT_STARTED", "tracked": is_tracked,
            "working_tree_state": state, "bytes": size,
            "working_tree_blob_sha": blob, "primary_category": category,
            "role_tags": tags, "responsibility_summary": summary,
            "responsibility_hypothesis": hypothesis, "disposition_hint": disposition,
            "owner": fields.get("owner"), "authority": fields.get("authority"),
            "root_status_signals": data["root_status_signals"],
            "all_status_signals": data["all_status_signals"],
            "top_level_keys": data["top_level_keys"], "metadata_fields": fields,
            "historical_path_signal": historical, "opening_excerpt": data["opening_excerpt"],
            "dependency_reference_count": 0, "exact_path_reference_count": 0,
            "basename_reference_count": 0, "candidate_consumers": [],
        })

    if skip_reference_scan:
        dependencies, dynamic = [], []
        ref_stats = {"text_files_scanned": 0, "large_files_skipped": 0,
                     "binary_files_skipped": 0, "read_errors": 0}
    else:
        dependencies, dynamic, ref_stats = _references(root, paths, records, max_file_bytes)
    by_path = {item["path"]: item for item in records}
    for dep in dependencies:
        target = by_path.get(dep["target_path"])
        if target is None:
            continue
        target["dependency_reference_count"] += dep["match_count"]
        if dep["reference_kind"] == "exact_path":
            target["exact_path_reference_count"] += dep["match_count"]
        elif dep["reference_kind"] == "basename_only":
            target["basename_reference_count"] += dep["match_count"]
        if dep["source_path"] not in target["candidate_consumers"]:
            target["candidate_consumers"].append(dep["source_path"])
    for item in records:
        item["candidate_consumers"].sort(key=str.casefold)

    category_counts = Counter(x["primary_category"] for x in records)
    folder_counts = Counter(x["path"].split("/", 1)[0] if "/" in x["path"] else "/"
                            for x in records)
    status_counts = Counter(
        f'{s["key"]}={s["value"]}'
        for x in records for s in x["root_status_signals"]
    )
    tracked_count = sum(1 for x in records if x["tracked"])
    summary = {
        "yaml_total_count": len(records), "yaml_tracked_count": tracked_count,
        "yaml_untracked_count": len(records) - tracked_count,
        "yaml_missing_from_worktree_count": missing,
        "yaml_size_limited_count": too_large, "yaml_binary_count": binary,
        "yaml_read_error_count": read_errors,
        "work_queue_count": len(records),
        "category_counts": dict(sorted(category_counts.items())),
        "top_level_counts": dict(sorted(folder_counts.items())),
        "root_status_signal_counts": dict(sorted(status_counts.items())),
        "dependency_candidate_count": len(dependencies),
        "dynamic_yaml_consumer_signal_count": len(dynamic),
        "expected_tracked_yaml_count": expected_count,
        "expected_count_delta": tracked_count - expected_count if expected_count is not None else None,
        "content_inspection_complete": not (missing or too_large or binary or read_errors),
        "reference_scan_enabled": not skip_reference_scan,
        "reference_scan_complete": not skip_reference_scan and not (
            ref_stats["large_files_skipped"] or ref_stats["read_errors"]
        ),
    }
    return {
        "schema_version": VERSION, "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source": {"repository_path": str(root), **basis},
        "scan": {"max_file_bytes": max_file_bytes, "tracked_only": tracked_only, **ref_stats},
        "summary": summary, "files": records,
        "work_queue": [{
            "work_item_id": item["work_item_id"],
            "path": item["path"],
            "pipeline_state": item["pipeline_state"],
            "assessment_status": item["assessment_status"],
            "conversion_status": item["conversion_status"],
        } for item in records],
        "dependency_candidates": dependencies,
        "dynamic_yaml_consumer_signals": dynamic,
        "limitations": [
            "Deterministic inventory, not semantic certification.",
            "YAML is inspected lexically; no YAML parser or third-party package is used.",
            "Status strings are evidence only and do not establish active consumption.",
            "Path and basename matches are dependency candidates, not proof of runtime use.",
            "Dynamic path construction, external consumers and runtime state may not appear in repository text.",
            "GitHub Actions enabled/disabled state and runner billing are not queried.",
            "No source file is edited, moved, deleted or executed.",
        ],
    }


def _csv_value(value):
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return "" if value is None else value


def _write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({key: _csv_value(row.get(key)) for key in fields})


def _markdown(report):
    s, source = report["summary"], report["source"]
    lines = [
        "# YAML Responsibility Inventory", "",
        f"Generated: {report['generated_at_utc']}",
        f"Repository: {source['repository_path']}",
        f"Git branch: {source.get('branch') or 'unknown'}",
        f"Git commit: {source.get('commit') or 'unavailable'}",
        f"Git tree: {source.get('tree') or 'unavailable'}",
        f"Git working tree dirty: {source.get('working_tree_dirty')}", "",
        "## Inventory totals", "",
        f"- YAML/YML paths: **{s['yaml_total_count']}**",
        f"- Tracked YAML/YML: **{s['yaml_tracked_count']}**",
        f"- Untracked YAML/YML: **{s['yaml_untracked_count']}**",
        f"- Missing from working tree: **{s['yaml_missing_from_worktree_count']}**",
        f"- YAML files beyond content-read limit: **{s['yaml_size_limited_count']}**",
        f"- Candidate dependency references: **{s['dependency_candidate_count']}**",
        f"- Dynamic YAML-loader signals: **{s['dynamic_yaml_consumer_signal_count']}**",
        f"- Content inspection complete: **{s['content_inspection_complete']}**",
        f"- Reference scan complete within limits: **{s['reference_scan_complete']}**", "",
    ]
    if s["expected_tracked_yaml_count"] is not None:
        lines.extend([
            f"- Comparison baseline: **{s['expected_tracked_yaml_count']} tracked files**",
            f"- Difference from baseline: **{s['expected_count_delta']:+d}**", "",
        ])
    lines.extend(["## Files by top-level area", "", "| Area | Count |", "|---|---:|"])
    lines.extend(f"| {area} | {count} |" for area, count in s["top_level_counts"].items())
    lines.extend(["", "## Files by responsibility hypothesis", "",
                  "| Candidate category | Count |", "|---|---:|"])
    lines.extend(f"| {name} | {count} |" for name, count in s["category_counts"].items())
    lines.extend(["", "## Root-level status signals", "",
                  "Literal YAML fields only. These values do not prove active use or authority.",
                  "", "| Field/value | Signals |", "|---|---:|"])
    lines.extend(f"| {name} | {count} |" for name, count in s["root_status_signal_counts"].items())
    lines.extend(["", "## Dynamic YAML consumer signals", "",
                  "| Source file | Line | Signal | Evidence |", "|---|---:|---|---|"])
    for item in report["dynamic_yaml_consumer_signals"][:100]:
        snippet = item["snippet"].replace("|", r"\|")
        lines.append(f"| {item['source_path']} | {item['line']} | {item['signal']} | {snippet} |")
    if not report["dynamic_yaml_consumer_signals"]:
        lines.append("| None detected | | | |")
    lines.extend([
        "", "## Disposition boundary", "",
        "This inventory provides responsibility hypotheses and dependency candidates. It does not authorize conversion or deletion. Review each file's owner, actual reader/writer, authority, freshness requirements and historical provenance before changing its format. GitHub Actions workflow definitions require a separate enabled-state and consumer check.",
        "", "## Output files", "",
        "- YAML Responsibility Inventory v1.0.json",
        "- YAML Responsibility Inventory v1.0.csv",
        "- YAML Dependency Candidates v1.0.csv",
        "- YAML Dynamic Consumer Signals v1.0.csv",
        "- YAML Responsibility Report v1.0.md",
        "- YAML Independent Work Queue v1.0.csv",
        "", "## Limitations", "",
    ])
    lines.extend(f"- {item}" for item in report["limitations"])
    return "\n".join(lines) + "\n"


def write_reports(report, output_dir):
    """Write versioned reports outside the scanned repository."""
    root = Path(report["source"]["repository_path"]).resolve()
    destination = Path(output_dir).expanduser().resolve()
    if destination == root or destination.is_relative_to(root):
        raise ValueError("OUTPUT_DIRECTORY_MUST_BE_OUTSIDE_SCANNED_REPOSITORY")
    destination.mkdir(parents=True, exist_ok=True)
    outputs = {
        "json": destination / f"YAML Responsibility Inventory v{VERSION}.json",
        "csv": destination / f"YAML Responsibility Inventory v{VERSION}.csv",
        "dependencies": destination / f"YAML Dependency Candidates v{VERSION}.csv",
        "dynamic": destination / f"YAML Dynamic Consumer Signals v{VERSION}.csv",
        "work_queue": destination / f"YAML Independent Work Queue v{VERSION}.csv",
        "markdown": destination / f"YAML Responsibility Report v{VERSION}.md",
    }
    outputs["json"].write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
    _write_csv(outputs["csv"], report["files"], CSV_FIELDS)
    _write_csv(outputs["dependencies"], report["dependency_candidates"], (
        "target_path", "source_path", "reference_kind", "matched_alias",
        "line", "snippet", "ambiguous_alias", "match_count"))
    _write_csv(outputs["dynamic"], report["dynamic_yaml_consumer_signals"], (
        "source_path", "signal", "line", "snippet"))
    _write_csv(outputs["work_queue"], report["work_queue"], (
        "work_item_id", "path", "pipeline_state", "assessment_status", "conversion_status"))
    outputs["markdown"].write_text(_markdown(report), encoding="utf-8")
    return {key: str(path) for key, path in outputs.items()}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Create a read-only YAML responsibility inventory.")
    parser.add_argument("--repo", required=True, help="Path to the local target repository.")
    parser.add_argument("--output-dir", help="Report folder outside the target repository.")
    parser.add_argument("--max-file-bytes", type=int, default=DEFAULT_MAX_FILE_BYTES)
    parser.add_argument("--tracked-only", action="store_true")
    parser.add_argument("--expected-count", type=int,
                        help="Optional comparison count for tracked YAML/YML paths.")
    parser.add_argument("--skip-reference-scan", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = scan_repository(
            args.repo, max_file_bytes=args.max_file_bytes,
            tracked_only=args.tracked_only,
            skip_reference_scan=args.skip_reference_scan,
            expected_count=args.expected_count)
        root = Path(report["source"]["repository_path"])
        output_dir = args.output_dir or str(root.parent / f"{root.name} YAML Inventory")
        outputs = write_reports(report, output_dir)
    except (ValueError, RuntimeError, OSError) as exc:
        print(f"INVENTORY_FAILED: {exc}", file=sys.stderr)
        return 2
    s = report["summary"]
    print(f"Inventory created: {s['yaml_total_count']} YAML/YML paths "
          f"({s['yaml_tracked_count']} tracked, {s['yaml_untracked_count']} untracked).")
    for label, path in outputs.items():
        print(f"{label}: {path}")
    if not s["content_inspection_complete"] or (
        s["reference_scan_enabled"] and not s["reference_scan_complete"]
    ):
        print("RESULT: REPORT_CREATED_WITH_OPEN_SCAN_LIMITATIONS")
        return 2
    print("RESULT: READ_ONLY_INVENTORY_CREATED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

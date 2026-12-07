# Local YAML Inventory

Version: 1.0 | Status: initial read-only host utility.

## Purpose

Create a locally executable inventory of YAML/YML files in a selected repository, with responsibility hypotheses, literal metadata, candidate references and dynamic-loader signals. The initial use is the legacy thytabakman-jpg/Reaserch repository, whose GitHub main branch contained 725 tracked YAML/YML paths at the captured baseline.

This utility is a discovery aid. It does not determine semantic authority, prove that a file is active, decide that YAML is unnecessary, or authorize conversion or deletion.

## Execution boundary

- Runs with Python 3.10+ and the standard library.
- Reads a local repository checkout. Git metadata is used when Git is available.
- Makes no network requests and uses no GitHub API credentials.
- Does not invoke GitHub Actions, Work Mode, Codex, external services or local AI inference.
- Does not execute, parse with third-party libraries, modify, move or delete repository content.
- Writes versioned report files only to a separate output directory outside the scanned repository.
- Uses git ls-files and read-only Git metadata commands; it does not run Git mutation commands.

## Inventory fields

Each YAML/YML path receives:
- tracked/untracked and working-tree presence;
- byte size and Git blob identity when readable;
- top-level YAML key names and selected literal metadata fields;
- root and nested status/state signals with line numbers;
- path-derived responsibility categories and a plainly labelled hypothesis;
- owner and authority fields when present;
- exact-path, URL-encoded-path and basename-only reference candidates;
- candidate consumer paths and ambiguity indicators;
- a stable repository-relative work-item ID and separate assessment/conversion states.

Every file enters the independent work queue as DISCOVERED, UNASSESSED and NOT_STARTED. The inventory does not execute workers or conversions; it gives later per-file pipelines stable work identities and separate progress records.

The utility never treats a string such as status: active as proof of current use. Nested status values are kept distinct from root-level fields.

## Responsibility categories

Categories are deterministic name/path hypotheses, not semantic verdicts:
- workflow definition;
- historical or provenance candidate;
- state or currentness;
- registry or index;
- schema or contract;
- configuration;
- operational state or work queue;
- other structured data.

The report also includes dynamic YAML-loader signals such as yaml.safe_load, helper calls and YAML file globs. These signals identify possible consumers that cannot be assigned safely to a specific file by text matching alone.

## Dependency evidence

Reference candidates are classified by strength:
1. exact repository-relative path;
2. URL-encoded path;
3. Windows-style path;
4. basename-only mention.

Basename-only matches can point to several files and are explicitly marked ambiguous. A candidate reference is not proof of a runtime dependency. Absence of a text match does not prove that no consumer exists.

## Output

The default output directory is a sibling of the scanned repository. Five versioned files are created:
- YAML Responsibility Inventory v1.0.json
- YAML Responsibility Inventory v1.0.csv
- YAML Dependency Candidates v1.0.csv
- YAML Dynamic Consumer Signals v1.0.csv
- YAML Responsibility Report v1.0.md
- YAML Independent Work Queue v1.0.csv

## Windows invocation

From PowerShell, with the Personal Tools checkout and Reaserch checkout at known paths:

~~~powershell
py -3 "C:\path\to\Personal-Tools\Maintenance\yaml_inventory.py" --repo "C:\path\to\Reaserch" --output-dir "$env:USERPROFILE\Documents\Reaserch YAML Inventory" --expected-count 725
~~~

The expected-count 725 comparison applies to tracked YAML/YML paths. It is a captured baseline, not a claim that the repository can never change. The local Git commit and tree are recorded in every report.

## Completion and limitations

A report is created even when individual files exceed the content-read limit or are missing from the working tree; those conditions are reported as OPEN. A nonzero CLI exit indicates that the report has unresolved scan limitations, not that the repository was changed.

The utility does not query GitHub Actions enabled state, inspect secrets, authenticate external consumers, infer dynamic runtime paths, determine live writers, or semantically summarize every file. Those are later review tasks. No format conversion or deletion is part of this first phase.

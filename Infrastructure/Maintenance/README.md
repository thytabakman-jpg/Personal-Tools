# Repository Maintenance

**For agents entering through this document:**

Host-side maintenance utilities, separate from the portable reasoning runtime. This index routes tasks to existing owners; it is not a second operations contract.

**AI navigation:** [Choose task owner](#choose-the-existing-maintenance-owner) · [Library publishing](#personal-tools-library-release-publishing) · [Persistent execution](#persistent-native-execution) · [YAML inventory](#local-yaml-inventory) · [GitHub maintenance](#github-maintenance) · [Verification](#verification-and-refresh). Select only the relevant existing procedure.

## Ownership and Authority

### Choose the existing maintenance owner

| Task | Existing section |
|---|---|
| Classify a portable Library upload or reconciliation | [Personal Tools Library release publishing](#personal-tools-library-release-publishing) |
| Inspect bounded persistent host execution | [Persistent native execution](#persistent-native-execution) |
| Inventory YAML responsibilities without changing files | [Local YAML Inventory](#local-yaml-inventory) |
| Plan safe GitHub branch cleanup | [GitHub Maintenance](#github-maintenance) |
| Check evidence and refresh requirements | [Verification and refresh](#verification-and-refresh) |

These utilities have different owners and safety boundaries. Selecting a section does not authorize execution, publication or destructive changes.

## Operating Instructions

### Personal Tools Library release publishing

[Decision helper](library_release.py) · [Tests](test_library_release.py)

The pure helper classifies a candidate as REUSE, UPLOAD_ONCE, RECONCILE_ONLY or BLOCKED from a complete Library inventory, exact backing IDs, verified whole-archive SHA-256 values, publisher exclusivity and the attempt state. It never calls Files or mutates the Library.

The ChatGPT host owns the actual listing, materialization, one upload call and readback. The upload action has no idempotency key. After an ambiguous result, reconcile the Library before considering another attempt; never retry merely because a response or readback was unclear. The helper cannot establish a global cross-conversation lock, so an unexcluded concurrent publisher blocks upload.

Do not attach a materialized Library ZIP as a sandbox download. Such an attachment can be indexed as another Library object, recreating the duplicate that the publisher guard is intended to prevent. Keep verification copies internal and provide the canonical Library path/IDs or GitHub artifact link instead.

Run the focused tests with `python -m unittest discover -s Infrastructure/Maintenance -p "test_library_release.py" -v`.

### Persistent native execution

[Host-side execution adapter](Persistent%20Native%20Execution.md) · [Implementation](portfolio_runner.py) · [Tests](test_portfolio_runner.py) · [Durable execution state](https://github.com/thytabakman-jpg/Personal-Tools/tree/execution-state).

This is the bounded existing persistent-host implementation, not a reasoning tool or a ChatGPT scheduler. It provides public-repository native work reconciliation and receipts; the private/Windows host, cross-repository queue and semantic-supervision handoff remain separately qualified or OPEN. Consult the [Capability Knowledge Base](../../Reasoning/Documentation/Capability%20Knowledge%20Base.md#persistent-engine-and-semantic-supervision) for actual evidence. Keep ChatGPT as designer, supervisor and exception resolver when invoked.

### Local YAML Inventory

[Specification](YAML%20Inventory%20Specification.md) · [Implementation](yaml_inventory.py) · [Tests](test_yaml_inventory.py)

Create a read-only inventory of YAML/YML files, literal responsibility metadata, path-reference candidates and dynamic YAML-loader signals. This is the first step in the legacy Reaserch YAML responsibility and consolidation project.

The scanner:
- uses Python 3.10+ standard library only;
- reads a local checkout and uses Git metadata when available;
- performs no network access and does not call GitHub Actions;
- does not parse or execute YAML, or modify the scanned repository;
- writes versioned CSV, JSON and Markdown reports plus an independent per-file work queue outside the target repository;
- gives every file a stable work-item ID and separate UNASSESSED / NOT_STARTED progress states;
- labels inferred categories and dependency matches as candidates, never verified authority or active use.

Windows command:

~~~powershell
py -3 "C:\path\to\Personal-Tools\Maintenance\yaml_inventory.py" --repo "C:\path\to\Reaserch" --output-dir "$env:USERPROFILE\Documents\Reaserch YAML Inventory" --expected-count 725
~~~

The inventory check compares tracked paths against the maintenance tool's configured reference; inspect its current implementation before treating a mismatch as a defect. Local commit and tree identity are included in the output.

### GitHub Maintenance

**Decision boundary:** Inventory and plan first. Delete a branch only when ancestry, open-PR usage, protection status and explicit authorization all permit it. Unknown or nonintegrated work stays intact. This section governs branch cleanup, not application release publishing.

[Implementation](github_maintenance.py) and [focused tests](test_github_maintenance.py).

#### Job and authority

Remove redundant branches and prevent recurrence without discarding unique work, bypassing protections, or spending private runner allowance. GitHub owns automatic merged-head deletion; the host owns live evidence, explicit authorization and choice of execution route; the adapter classifies evidence and renders a bounded workflow; the authorized executor owns mutation and verification. Personal Tools synchronization retains its existing independent authority.

#### Procedure

1. Enumerate owned repositories, following pagination. Read the full repository REST response, not the reduced repository summary: inspect delete_branch_on_merge, visibility, private, default_branch, archived and permissions. Offer settings links for false values; missing values are unknown. Enable automatic head deletion via authorized repository settings or administrative API (no runner needed). Verify by rereading REST metadata.
2. Freeze the actual default branch SHA. Enumerate branches and all relevant open PRs, including PRs targeting a candidate branch as base. Exclude the default, protected, active or unknown branches. Compare candidate SHA to frozen default SHA: require ahead_by == 0. Content equality or a closed/squashed PR alone is not ancestry evidence. Retain nonintegrated work for separate reconciliation and verification.
3. Use github_maintenance.py plan(repo, branches, public_runner_authorized=...) with full_name, default_branch, default_sha, visibility, private, delete_branch_on_merge; each branch record includes name, sha, protected, ahead_by, open_pr (true for either head or base use), default_sha. Unknown evidence blocks eligibility. A plan does not authorize deletion. Prefer direct authenticated API or local git with a lease, respecting protections. Paid or quota-consuming hosted runner execution requires separate task-specific permission. Authorized self-hosted desktop execution, including private repository work, is permitted under the canonical runner authorization rule; this particular public-runner adapter remains limited to public repositories. Ordinary ChatGPT execution cannot directly use local credentials.
4. If authorized and only free standard public runners are involved, first inspect existing push/create/delete triggers, runner labels and billing exposure in the target repository. If another trigger may launch a paid or quota-consuming hosted runner, or an unauthorized runner, do not push without explicit permission. An authorized self-hosted private-repository runner is not inherently a paid runner. Reserve a fresh maintenance/cleanup-<unique> branch from the frozen default. Check that .github/workflows/maintenance-cleanup.yml does not exist at the base. Render workflow(repo, branches, temporary_branch, public_runner_authorized=True), then commit only this file on that temporary branch, never on the default. The push trigger may be suppressed by connector or repository settings; verify actual run creation, do not claim execution from a commit. Do not overwrite existing workflows, weaken rules, or persist a general destructive automation. If a trigger is unavailable, use an existing approved manual workflow or a direct authenticated route. One Linux job, five-minute cap.
5. The generated workflow rechecks public visibility, default identity and SHA, head and base use, protection, ancestry and expected branch tips before lease-guarded deletion. The host also verifies open PR head and base use immediately before dispatch; a PR could race the checks. The temporary branch is removed only when unchanged and exactly one workflow file is its sole difference. Stop on errors; retain unique work and changed refs. Main movement blocks further deletions. Lease protects branch tip, not an atomic multi-ref/PR transaction. Recheck all refs and open PRs after execution, report per-ref outcomes, and never infer success from workflow submission.
6. On residual unique work or uncertain ancestry, integrate separately with appropriate review and tests; no automated merge, force rewrite, or delete of unique commits.

## Verification and Completion

### Verification and refresh

Run `python -m unittest discover -s Infrastructure/Maintenance -v` from the repository root. Refresh actual host capability, repository settings and branch inventory for each task; do not rely on a pinned historical receipt. The maintenance adapter and tests are outside the portable reasoning-tool distribution.

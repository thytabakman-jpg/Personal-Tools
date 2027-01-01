# Persistent native execution

Host-side execution adapter, not a new reasoning tool or portfolio goal authority.
The initial two bounded jobs are read-only static architecture inventory (actual
Architect implementation) and the existing cross-tool integration suite (actual
Goal, Architect, Multi-Object, Show Me the Math, Consolidate, Repair, Root Cause,
Integrity and Raise the Ceiling calls on admitted evidence). The two jobs run
independently in parallel, have four-minute subprocess limits, and never change
source. Findings are candidates for review; a successful run is not general
semantic qualification or authorization for autonomous edits.

The public Personal-Tools GitHub Actions workflow uses standard hosted Linux
runners only, with PR validation, source-change admission and an hourly scheduled
reconciliation on main. The private or forked repository guards disable these
jobs. No private source, user data, credentials or arbitrary commands are inputs.
The internal mutable Git tag `persistent-native-state` stores durable per-job source fingerprint,
commit, attempt, run identity and detailed receipt. Successful unchanged jobs
are skipped. Failed jobs retry once on the same input, then remain explicitly
blocked until inputs change. An exact-ref lease rejects a changed state rather than
overwriting another writer. Workflow concurrency is local to this state reference,
not a cross-project or computer-wide gate. Source main is never modified by
the scheduler. GitHub Actions schedules can be delayed or missed; a later tick
reconciles changed and retryable work, not missed-time assumptions.

The former `execution-state` branch was migrated into the tag with its commit history intact. The workflow fails closed if both state references are missing. Recover state from the tag and retain the exact commit identity when auditing; the tag moves as new receipts are recorded. Do not treat it as a release tag.\n\nLocal use on an authorized checkout:
```sh
PYTHONPATH=Reasoning:. python -m unittest Infrastructure.Maintenance.test_portfolio_runner -v
python Infrastructure/Maintenance/portfolio_runner.py --state-dir /path/to/persistent/state
```
Windows Task Scheduler can invoke the same command with an absolute Python
path and a private local state directory; unattended Windows scheduling and
cross-repository/private dispatch are separate, unqualified deployment steps.
Do not use a public runner for private data. The adapter does not generate
semantic candidates, access Trello/Library, submit private workflows, or replace
ChatGPT for unprovided judgments. Extend the fixed job registry only with
tested, authorized workload adapters. Keep goal authority in existing records.

## Explicit public project intake (pilot)

The same runner accepts a bounded JSON intake at `Infrastructure/Maintenance/portfolio_jobs.json` on the source branch, with an exact public repository, full commit, operation and route per job. Only reviewed adapters for two public repositories are admitted. The adapters retrieve pinned public source without credentials, never run remote repository code, and return narrow static test-readiness evidence with target identity and source hashes. The existing schedule and state reference retain one receipt per job and skip unchanged successes; retries remain bounded. A retired intake entry does not erase prior receipts. Interruption before durable state push can repeat a read-only operation; this is at-least-once, not exactly-once execution. No private project details enter the public intake. The two initial jobs are useful regression preflights, not execution of their full test suites. Private Windows dispatch, capacity and unattended recovery need independent qualification. Trello remains goal authority and the private Desktop register remains the planning handoff. No new scheduler or paid route is introduced.

## Receipt-to-Plan feedback

The same coordinator now derives `route_feedback` inside its existing durable `state.json` using [portfolio_feedback.py](portfolio_feedback.py). It checks receipt/summary agreement, admitted job/target, operation-specific source hash inventory and input fingerprint; missing or inconsistent records remain OPEN and changed inputs STALE. Re-entry regenerates the same projection without adding work or a scheduler. The host may use `plan_snapshot` to produce typed native Plan claims from a pinned state commit and independently authenticated run IDs. This is a bounded read-only historical capability projection, not proof of live availability, dispatch authority, full project regression, or automatic application to every future Plan invocation. No private targets are admitted to this public adapter. [Six focused regressions](test_portfolio_feedback.py) passed in ordinary Python; the existing public workflow also runs them.

## Goal intake bridge

`Infrastructure/Maintenance/goal_intake.py` converts trusted, current goal snapshots and reviewed goal-to-operation bindings into the existing public manifest. It invokes native Plan route assessment for new jobs, preserves existing job ownership and verified exact results, and reports blocked, deferred and unresolved work. It is not an autonomous semantic interpreter of arbitrary Trello prose. Goal identity, revision, authorization, current public commit, verified execution Python version and availability evidence are supplied by the trusted host. The planner's own Python version is not substituted for the worker's version. Only the five public job fields may be published; dispositions and goal data remain private. The host must authenticate execution state, run identity and source visibility, check for concurrent manifest changes before publication, and use the existing coordinator for execution. Unbound goals remain open; the adapter does not pretend that all goals have qualified workloads. No new scheduler. Independent unattended Trello retrieval and private multi-project adapters remain unqualified.

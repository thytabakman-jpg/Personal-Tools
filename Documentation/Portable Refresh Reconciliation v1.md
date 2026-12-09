# Portable refresh reconciliation v1

Status: OPEN; observed 8 December 2026 Toronto time. Source baseline: `f436905a7a2687ab3831e5f559d36a803f4ba8a9`. No paid or quota-consuming runner authorized or invoked.

## Source and distribution audit

The persistent v1.20 archive from Library was materialized; its 53 Python members and generated README match the manifest hashes. Its pinned source is `7bfb9cfdf2601c34e6ab93a654c7768e4eae8f79`. Comparing the two scoped Git trees yields 44 reused, nine replaced, five added and no removed Python files; target 58 files. Currentness, Goal, Name, Prose and Repair differ; Pedagogy and its tests, and GoalFrame tests are missing. The archive is retained until successor qualification.

## Branch dispositions

- feature/local-yaml-inventory, feature/persistent-execution-queue, goal/source-backed-domain-qualification-v1: substantive implementations already present; do not blindly merge divergent historical documentation.
- research/goal-reconceptualization-candidate-v1: Goal runtime and tests already present; older v1.5/v1.6 research documents retained on branch.
- execution-state: intentionally independent orphan state branch; never merge into source.
- plan-mathematical-model-v1: Plan specification absent from main; no matching native source or tests found in its branch tree. Preserve and reconcile before claiming production availability.
- audit/resource-monitor-review and qualification/desktop-quiet-window: explicitly experimental measurements, code and qualification record; overlapping work, not production-approved. Preserve and review separately.

An isolated public standard runner export at [run 48210701287](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/48210701287) exported 58 files from the pinned source but reported 360 tests, two errors. Pedagogy package test requires the exact specification as support; Prose failure fixture incorrectly supplied obsolete profile 1.0, rejected before the intended semantic FAIL assertion. Repair the packaging scope and valid/stale fixture separation without weakening tests or runtime validation. Test support is explicitly admitted and separately hash-bound. No release is claimed until scoped tests and independent persistent retrieval pass. Fresh-chat discovery remains OPEN.

Other conversations, Library patch artifacts and legacy research have not been exhaustively reconciled. The full tool-system architecture and improvement cycles are separate outstanding goals.

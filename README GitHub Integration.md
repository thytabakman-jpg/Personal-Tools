# GitHub-first tool integration and refresh

This is the continuity handoff for every Personal Tools runtime ZIP. GitHub main is the canonical source: https://github.com/thytabakman-jpg/Personal-Tools. A ZIP is a portable runtime, not an alternate source of truth.

## When ChatGPT improves a tool

1. Retrieve current GitHub source, the governing Markdown specification and the current runtime. Identify their exact revisions; do not assume the ZIP is current.
2. When implementation is authorized, integrate the complete improvement directly into the canonical GitHub repository, including executable source, tests, specifications, relevant indexes and a concise evidence receipt. Do not deliver a ZIP-only improvement or call it integrated merely because a local test passed.
3. Use an evidence-grounded comparison against the common source basis. Preserve concurrent repository changes; integrate nonconflicting additions, reconcile conflicts, and retain unresolved work. Use Plan, ICC, Reconcile, Currentness, Verify and other relevant native tools where useful. Do not impose a fixed additional tool sequence on unrelated tasks.
4. Test the integrated result, verify the canonical commit and read back its actual source hashes. Record the commit, tests, file dispositions and any limitations. Never replace newer canonical files with stale ZIP bytes.
5. Only then refresh the portable runtime from the canonical source. Retain this exact tracked README in every successor ZIP, together with its Git blob identity in the support-file manifest. Refresh is not a substitute for source integration.

## Before replacing or retiring a ZIP

Inventory every archive member and compare it with its admitted historical source basis and current canonical source. Classify each as identical, integrated/reconciled, generated distribution metadata, historical evidence durably preserved, or unresolved. Include any locally developed or otherwise uncommitted functionality. Preserve unique publishable source, tests, documentation and knowledge in GitHub, and preserve sensitive or nonpublishable evidence in an appropriate authorized durable location with a retrieval reference. Never publish secrets or private source data to a public repository. Do not delete or supersede a candidate containing unresolved unique work; keep it available and report the exact blocker.

Follow the live change-triggered refresh protocol in the repository README, including the existing permission and cost boundaries. Public free runners may be used only after visibility and cost qualification; no paid or quota-consuming hosted runner minutes without explicit task-specific permission. No live website deployment or unrelated deletion is authorized by this handoff.

A ZIP refresh is complete only to the extent independently verified. Canonical source integration, runtime publication, persistent retrieval and fresh-chat discovery are separate facts. If access, testing, merge or verification fails, preserve the last usable release and the pending candidate rather than claiming completion.

## Economical execution and delivery

Preserve the 100-call collaboration capacity, distinct tool jobs and complete evidence. Keep full native results inside the session and use `session.brief()` for the first model-facing view; inspect selected exact results with `session.receipt(call_id)`. The brief is a partial, exact-field index with omitted-signal counts, not semantic completion. Consult detailed receipts for relevant unresolved findings, and keep the controller's actual obligation status separate. Do not print every raw receipt by default. Small website iterations can use scoped tool operations, produce an integrated tested candidate promptly, and perform live-publication verification separately; full ICC remains available and is not a universal prerequisite for ordinary edits.

For grounded ICC, `outcome_revision` is an optional callback returning a reliable nonempty revision identity for **all** artifact and witness inputs affecting the review, or None if unknown. Reuse an intermediate outcome review only when that identity is unchanged; inspect fresh evidence at potential closure. Without a reliable revision identity retain the existing review behavior. `verification` records actual inspections and `outcome_review_reuses` counts reuse separately. Do not claim model reasoning time from native callback timing.

The existing shared collaboration layer owns timing via `Core.performance.Metrics`; a persistent execution host may set one private absolute `PERSONAL_TOOLS_STATE_DIR` and use the sole `performance.sqlite3` destination. Never put diagnostic data into project files, public repositories, user-facing artifacts, separate ad hoc logs or Library uploads. With no authorized persistent destination, no fallback file is created. Full ICC flushes quietly. Other bound phases can use the same session metrics; no new logging gate or user-facing report is required. This does not establish persistent host configuration, full ChatGPT latency instrumentation or website publication.

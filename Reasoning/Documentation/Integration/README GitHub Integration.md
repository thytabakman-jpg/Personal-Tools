# GitHub-first tool integration and refresh

**For agents entering through this document:**

This is the continuity handoff for every Personal Tools runtime ZIP. GitHub main is the canonical source: https://github.com/thytabakman-jpg/Personal-Tools. A ZIP is a portable runtime, not an alternate source of truth.

**Decision path:** (1) Find the stable Library Operations Map and its current runtime folder. (2) Enumerate candidate archives and inspect manifests. (3) Compare archive source identity with current GitHub `main`; never select by filename or version alone. (4) Reuse an equivalent verified runtime, or follow the existing refresh procedure. (5) Verify persistent readback before reporting completion. If a step cannot be verified, record it as OPEN rather than assuming success. The detailed contracts below govern each step; this paragraph adds no separate gate.

**Stable Library discovery and refresh contract.** Start at the stable ChatGPT Library Operations Map and follow its current runtime-discovery folder (use the location currently specified by the Operations Map, not a memorized folder path), then enumerate the versioned `Personal Tools vX.Y.zip` candidates. Do not assume the Library root contains the packages. Do not direct a user or agent to a fixed version, archive ID, digest or commit in a navigation guide. Resolve the current source from live GitHub main and the active archive from its manifest, independently verified Git blob inventory and persistent readback. Select the highest numeric release among verified source-equivalent candidates; a higher version, timestamp or name alone is not proof. If no candidate matches the current scoped source and runtime instructions, use the existing refresh procedure; when that cannot be completed, use the best verified prior release only with its actual basis and explicit stale/unknown status. A failed direct download or absent plugin registration is not proof of unavailable native tools. No tool-specific README or hard-coded default module is permitted. A refresh (including NO_CHANGE_VERIFIED) checks the stable Library Operations Map, launcher/consumer routing if accessible, and currentness claims in documentation; update stale references and verify readback before reporting routing complete. Release identities belong in manifests and receipts, never as fixed current navigation. Fresh-chat discovery remains independently OPEN until witnessed.


**AI navigation:** [Runtime discovery](#runtime-discovery-acceptance-test) · [Source integration](#source-integration-when-a-tool-improvement-is-requested) · [ZIP retirement](#before-replacing-or-retiring-a-zip) · [Tool discovery](#optional-reader-oriented-tool-discovery) · [Economical execution](#economical-execution-and-delivery). Select the existing contract from the decision path above.

## Ownership and Authority


### Source integration when a tool improvement is requested

1. Retrieve current GitHub source, the governing Markdown specification and the current runtime. Identify their exact revisions; do not assume the ZIP is current.
2. When implementation is authorized, integrate the complete improvement directly into the canonical GitHub repository, including executable source, tests, specifications, relevant indexes and a concise evidence receipt. Do not deliver a ZIP-only improvement or call it integrated merely because a local test passed.
3. Use an evidence-grounded comparison against the common source basis. Preserve concurrent repository changes; integrate nonconflicting additions, reconcile conflicts, and retain unresolved work. Use Plan, ICC, Reconcile, Currentness, Verify and other relevant native tools where useful. Do not impose a fixed additional tool sequence on unrelated tasks.
4. Test the integrated result, verify the canonical commit and read back its actual source hashes. Record the commit, tests, file dispositions and any limitations. Never replace newer canonical files with stale ZIP bytes.
5. Only then refresh the portable runtime from the canonical source. The checkout now places source under Reasoning/; archive paths and manifest keys remain relative to Reasoning/. Compare current Git blobs using the Reasoning/ prefix; historical release commits retain their original source paths. Retain this exact tracked README in every successor ZIP, together with its Git blob identity in the support-file manifest. Refresh is not a substitute for source integration.

## Navigation


### Optional reader-oriented tool discovery

For task-oriented tool selection, evidence interpretation, and verified runtime learning commands, use [Personal Tools operations](../Operations.md#optional-reader-oriented-tool-discovery). The [tool-selection index](../README.md#tool-selection-and-boundaries) identifies each tool's distinct governing job.


### Conversational Goal referent discovery

The host referent-discovery contract is maintained with [Goal Applications](../Goal%20Applications%20v1.md#conversational-goal-referent-discovery).

## Operating Instructions


### Portable README generation contract

Generate a short, system-wide `README.md` at the archive root, distinct from the tracked repository README. It identifies the package's own exact release and source commit for provenance only, tells ordinary ChatGPT to verify the manifest against the live canonical source/tree, and offers the generic command `python -I -B Core/activation.py --root . --expected-commit <independently-verified-commit> --verify-only --compact`. For targeted discovery use the same activation command with `--module <requested-module> --describe --learn --compact` instead of `--verify-only`; the host resolves the requested module using the Knowledge Web/specifications, for example `Tools.pedagogy` or `Tools.plan`. It explicitly says native invocation is independent of Work Mode, external plugins, and ICC unless requested or genuinely necessary. Link to the pinned specifications and exact tracked `Documentation/Integration/README GitHub Integration.md`; never replace the generic opening with the tool improved by the last commit. Retain exact manifest identity and scope limits. Before publication, inspect the generated README for this contract and exercise activation for the requested tool and an unrelated family; a task-specific default or static external navigation pin fails the routing check. Historical version/digest data belong only in manifest and release receipts.


### Economical execution and delivery

Current execution, evidence handoff, finding policy and resource-cost rules are maintained in [Personal Tools operations](../Operations.md#economical-execution-and-delivery).

## Verification and Completion


### Runtime discovery acceptance test

Given a request to execute a native tool, enter from the stable Library Operations Map, enumerate the runtime folder it currently identifies, inspect the selected ZIP manifest, compare its source identity with current GitHub `main`, and invoke the declared module through `Core/activation.py`. Record separately **archive identity**, **verified source equivalence**, **module invocation**, and **actual tool result**. A higher archive version is not sufficient evidence of equivalence; a successful activation is not evidence that the requested module completed. If a route fails, identify the failed hop and recover using the documented refresh path without substituting a prose simulation.

## Exceptions and Boundaries


### Before replacing or retiring a ZIP

Inventory every archive member and compare it with its admitted historical source basis and current canonical source. Classify each as identical, integrated/reconciled, generated distribution metadata, historical evidence durably preserved, or unresolved. Include any locally developed or otherwise uncommitted functionality. Preserve unique publishable source, tests, documentation and knowledge in GitHub, and preserve sensitive or nonpublishable evidence in an appropriate authorized durable location with a retrieval reference. Never publish secrets or private source data to a public repository. Do not delete or supersede a candidate containing unresolved unique work; keep it available and report the exact blocker.

Follow the live change-triggered refresh protocol in the repository README, including the existing permission and cost boundaries. For this **public Personal-Tools repository**, use the existing eligible free GitHub-hosted runners selected by its workflows; do not redirect public jobs to private Windows/self-hosted runners. For **private repositories** such as ICC-System, follow their own documented authorized self-hosted execution route. Before dispatch, confirm repository visibility, workflow `runs-on`, runner eligibility, triggers and trust boundary. Never use paid or quota-consuming runner minutes without explicit task-specific permission. No live website deployment or unrelated deletion is authorized by this handoff.

A ZIP refresh is complete only to the extent independently verified. Canonical source integration, runtime publication, persistent retrieval and fresh-chat discovery are separate facts. If access, testing, merge or verification fails, preserve the last usable release and the pending candidate rather than claiming completion.


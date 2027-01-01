# GitHub-first tool integration and refresh

This is the continuity handoff for every Personal Tools runtime ZIP. GitHub main is the canonical source: https://github.com/thytabakman-jpg/Personal-Tools. A ZIP is a portable runtime, not an alternate source of truth.

**Decision path:** (1) Find the stable Library Operations Map and its current runtime folder. (2) Enumerate candidate archives and inspect manifests. (3) Compare archive source identity with current GitHub `main`; never select by filename or version alone. (4) Reuse an equivalent verified runtime, or follow the existing refresh procedure. (5) Verify persistent readback before reporting completion. If a step cannot be verified, record it as OPEN rather than assuming success. The detailed contracts below govern each step; this paragraph adds no separate gate.

**Stable Library discovery and refresh contract.** Start at the stable ChatGPT Library Operations Map and follow its current runtime-discovery folder (use the location currently specified by the Operations Map, not a memorized folder path), then enumerate the versioned `Personal Tools vX.Y.zip` candidates. Do not assume the Library root contains the packages. Do not direct a user or agent to a fixed version, archive ID, digest or commit in a navigation guide. Resolve the current source from live GitHub main and the active archive from its manifest, independently verified Git blob inventory and persistent readback. Select the highest numeric release among verified source-equivalent candidates; a higher version, timestamp or name alone is not proof. If no candidate matches the current scoped source and runtime instructions, use the existing refresh procedure; when that cannot be completed, use the best verified prior release only with its actual basis and explicit stale/unknown status. A failed direct download or absent plugin registration is not proof of unavailable native tools. No tool-specific README or hard-coded default module is permitted. A refresh (including NO_CHANGE_VERIFIED) checks the stable Library Operations Map, launcher/consumer routing if accessible, and currentness claims in documentation; update stale references and verify readback before reporting routing complete. Release identities belong in manifests and receipts, never as fixed current navigation. Fresh-chat discovery remains independently OPEN until witnessed.


**AI navigation:** [Runtime discovery](#runtime-discovery-acceptance-test) · [Source integration](#source-integration-when-a-tool-improvement-is-requested) · [ZIP retirement](#before-replacing-or-retiring-a-zip) · [Tool discovery](#optional-reader-oriented-tool-discovery) · [Economical execution](#economical-execution-and-delivery). Select the existing contract from the decision path above.

## Runtime discovery acceptance test

Given a request to execute a native tool, enter from the stable Library Operations Map, enumerate the runtime folder it currently identifies, inspect the selected ZIP manifest, compare its source identity with current GitHub `main`, and invoke the declared module through `Core/activation.py`. Record separately **archive identity**, **verified source equivalence**, **module invocation**, and **actual tool result**. A higher archive version is not sufficient evidence of equivalence; a successful activation is not evidence that the requested module completed. If a route fails, identify the failed hop and recover using the documented refresh path without substituting a prose simulation.

## Portable README generation contract

Generate a short, system-wide `README.md` at the archive root, distinct from the tracked repository README. It identifies the package's own exact release and source commit for provenance only, tells ordinary ChatGPT to verify the manifest against the live canonical source/tree, and offers the generic command `python -I -B Core/activation.py --root . --expected-commit <independently-verified-commit> --verify-only --compact`. For targeted discovery use the same activation command with `--module <requested-module> --describe --learn --compact` instead of `--verify-only`; the host resolves the requested module using the Knowledge Web/specifications, for example `Tools.pedagogy` or `Tools.plan`. It explicitly says native invocation is independent of Work Mode, external plugins, and ICC unless requested or genuinely necessary. Link to the pinned specifications and exact tracked `Documentation/Integration/README GitHub Integration.md`; never replace the generic opening with the tool improved by the last commit. Retain exact manifest identity and scope limits. Before publication, inspect the generated README for this contract and exercise activation for the requested tool and an unrelated family; a task-specific default or static external navigation pin fails the routing check. Historical version/digest data belong only in manifest and release receipts.

## Source integration when a tool improvement is requested

1. Retrieve current GitHub source, the governing Markdown specification and the current runtime. Identify their exact revisions; do not assume the ZIP is current.
2. When implementation is authorized, integrate the complete improvement directly into the canonical GitHub repository, including executable source, tests, specifications, relevant indexes and a concise evidence receipt. Do not deliver a ZIP-only improvement or call it integrated merely because a local test passed.
3. Use an evidence-grounded comparison against the common source basis. Preserve concurrent repository changes; integrate nonconflicting additions, reconcile conflicts, and retain unresolved work. Use Plan, ICC, Reconcile, Currentness, Verify and other relevant native tools where useful. Do not impose a fixed additional tool sequence on unrelated tasks.
4. Test the integrated result, verify the canonical commit and read back its actual source hashes. Record the commit, tests, file dispositions and any limitations. Never replace newer canonical files with stale ZIP bytes.
5. Only then refresh the portable runtime from the canonical source. Retain this exact tracked README in every successor ZIP, together with its Git blob identity in the support-file manifest. Refresh is not a substitute for source integration.

## Before replacing or retiring a ZIP

Inventory every archive member and compare it with its admitted historical source basis and current canonical source. Classify each as identical, integrated/reconciled, generated distribution metadata, historical evidence durably preserved, or unresolved. Include any locally developed or otherwise uncommitted functionality. Preserve unique publishable source, tests, documentation and knowledge in GitHub, and preserve sensitive or nonpublishable evidence in an appropriate authorized durable location with a retrieval reference. Never publish secrets or private source data to a public repository. Do not delete or supersede a candidate containing unresolved unique work; keep it available and report the exact blocker.

Follow the live change-triggered refresh protocol in the repository README, including the existing permission and cost boundaries. Prefer a verified, authorized self-hosted runner on the user's computer for GitHub Actions, including private-repository workflows. Confirm the workflow's `runs-on` selector, runner availability, triggers and trust boundary before dispatch. Private repository visibility alone does not imply self-hosted execution. Do not use paid or quota-consuming GitHub-hosted runners without explicit task-specific permission. No live website deployment or unrelated deletion is authorized by this handoff.

A ZIP refresh is complete only to the extent independently verified. Canonical source integration, runtime publication, persistent retrieval and fresh-chat discovery are separate facts. If access, testing, merge or verification fails, preserve the last usable release and the pending candidate rather than claiming completion.


## Optional reader-oriented tool discovery

Start from the question or work you need to accomplish, rather than from a list of all callable functions. The following are orientation aids, not mandatory chains or proof that a particular tool is bound in a host.

| Job | Relevant starting points | Distinction |
|---|---|---|
| Clarify what matters and choose a route | Goal, Requirements, Question, Plan | The target, constraints, missing information and execution route are different objects. |
| Understand structure and relationships | Architect, Multi-Object, Knowledge Web Explorer, Integrity | A graph relationship is not automatically semantic correctness. |
| Understand differences and mechanisms | PD/PDAudit, Show Me the Math, Root Cause, Observe | Observations, result-changing distinctions, formal closure and causal hypotheses require different witnesses. |
| Improve the instructional experience | Pedagogy, Prose, Raise the Ceiling | Communication, wording and comparative opportunity remain distinct. |
| Repair and reconcile changes | Repair, Reconcile, Consolidate, Currentness | Repair is not publication; a stale basis is not automatically a failed design. |
| Execute, check and hand off | ICC, Verify, Project Manager, Solve, Transfer | A returned call is not a discharged obligation. |
| Retrieve or identify resources | Search, Name, Local AI | Availability, identification, retrieval and actual model quality are separate claims. |

After verifying the pinned portable archive, a fresh isolated Python process can optionally display source-relative signatures, first-line docstrings and source lines for all discovered public operations:

```bash
python -I -B Core/activation.py --root . --describe
```

The ordinary activation command remains unchanged. The extra `operation_details` report is an orientation aid: absent docstrings remain null, non-top-level declarations remain OPEN, and no callable is run merely to describe it. Its status is SOURCE_RELATIVE, not a judgment of instructional quality or semantic host dispatch. Use `Tools.pedagogy.capability_guide()` for the richer task-oriented Pedagogy-specific inventory.

### Interpreting evidence across tools

Keep the evaluated object, basis and evidence visible. For example, Currentness may report CURRENT for an admitted revision while Verify remains OPEN for a missing witness. Pedagogy may report COVERED_RELATIVE for selected dimensions while actual learner outcomes remain unknown. An ICC call returning successfully does not establish completion of the obligation. These labels are not interchangeable; preserve the original status and tool-specific meaning when presenting them together. Use colour, labels, shape or line styles to make distinctions readable without relying on colour alone. A diagram of dependencies is a different representation from a chronology, outcome interval or comparison frontier; choose the representation by the relationship being communicated.

When giving a result to a reader, consider an optional short explanation of what was checked, the evidence basis, what remains unknown and a useful next action. Preserve exact detailed receipts for retrieval; do not require a fixed presentation template for every task.

### Worked example: current source, unverified outcome

Suppose an instructional diagram has been rebuilt at revision r2. The r1 review says the diagram is legible, but nobody has inspected r2. It is tempting to label the task complete because the file is current. These claims answer different questions:

| Question | Native result in this case | What remains |
|---|---|---|
| Does the built identity match r2? | Currentness: CURRENT | Quality is not implied. |
| Is the declared review sequence acyclic? | Plan: VALID_RELATIVE | The review has not yet executed. |
| Is there a current witness for legibility? | Verify: OPEN | The r1 witness is stale. |
| Which objects depend on this diagram? | Pedagogy: declared reverse dependency closure | Check the affected objects; unseen links remain open. |
| Has the legibility obligation been discharged? | ICC: OPEN | Admit a real current witness, not the fact a tool returned. |

The following minimal example is runnable from a qualified portable checkout:

```python
from Tools.currentness import Basis, assess
from Tools.verify import Witness, verify
from Tools.plan import WorkPackage, validate_work_graph
from Tools.pedagogy import affected_learning_objects

current = Basis("diagram", "r2", "digest-r2", "readback")
assert assess(current, current)["status"] == "CURRENT"
assert validate_work_graph((
    WorkPackage("review"),
    WorkPackage("publish", ("review",)),
)).status == "VALID_RELATIVE"
assert verify("r2", ("legibility",), (
    Witness("legibility", "r1", "old review", "PASS"),
))["status"] == "OPEN"
assert affected_learning_objects(
    dependencies={"diagram": (), "lesson": ("diagram",), "unrelated": ()},
    changed=("diagram",),
)["affected"] == ("diagram", "lesson")
```

An actual independent r2 legibility witness may discharge that particular obligation. It does not establish comprehension, retention or overall learning success. To check understanding, ask the reader why both CURRENT and OPEN are simultaneously correct and what new evidence would change each label. The companion regression exercises the same case under ICC and verifies that a successful tool call without admitted proof leaves an obligation open. This is a teaching fixture, not a report of an actual diagram review or authorization to publish.

### Reading ICC progress

For a scoped `ICC.icc.Result`, call `ICC.icc.explain_result(result)` to retrieve three independent axes (declared obligations, distinct family participation, and direct call budget), residual IDs, observed transitions and the latest challenge. Display the disposition separately. Never treat the budget fraction as percent of work completed, or combine nested session and direct receipt counts. The current direct defaults are 20 attempts and 10 distinct successful families. Full collaboration and adaptive phase execution have separate contracts. The [ICC specification](../../ICC/ICC%20Specification.md) includes an orientation example.

### Reading Plan readiness

Use `Tools.plan.review_work_readiness` for declared dependency readiness on a named evidence basis. Separate the proposed work graph, current reported completion, unresolved predecessor IDs and actual host actionability. Stale completion evidence and contradictory dependency reports remain visible. See the [Plan specification](../Tool%20Specifications/Plan%20Specification.md) for a worked example.

### Learn any native tool

For routine use, verify the trusted pinned archive once per unchanged, isolated working copy and retain the successful receipt. Use the trusted commit or manifest digest obtained independently of the archive:

```bash
python -I -B Core/activation.py --root . --expected-commit <trusted-commit> --verify-only --compact
```

For targeted orientation, discover the relevant module, for example:

```bash
python -I -B Core/activation.py --root . --expected-commit <trusted-commit> --module Tools.goal --describe --learn --compact
```

Full `--describe --learn` remains available for deliberate whole-system learning or development, not routine startup. A compact receipt omits only the printed file inventories; integrity verification is unchanged. Reuse the verified copy only while its identity and isolation remain reliable; reverify after a change, uncertain state or new extraction. Do not treat a prior verification as proof of a different copy.

The optional learning index loads the practical orientation from each admitted tool specification. Each newly oriented package distinguishes the question it addresses, a worked conceptual example, native entry points, input evidence, result interpretation, an independent transfer prompt and related tools. ICC, Plan and Pedagogy retain their more detailed Start here guides. The source-relative index reports unknown or missing specifications explicitly and does not dispatch the operations it describes.

The portable support-file manifest identifies the tracked tool specifications included with the runtime; use that manifest to establish the actual package contents. This changes the portable support inventory, not the executable tool set or authority. The full specifications remain available for deeper formal review. The entry guides are optional navigation, not a mandatory structure for future documentation or a verified learner outcome.

## Economical execution and delivery

**Separate use from development.** Ordinary questions do not activate Personal Tools unless useful or requested. Ordinary tool execution uses the relevant admitted operation from the already verified package. Do not run repository-wide regression suites, benchmarks, full-tree audits, rebuilds or release qualification as part of normal tool startup or every invocation. Those remain available for explicit development, diagnostic or release work. Project-specific checks needed to establish the actual requested outcome remain in scope; they are not the Personal Tools development suite. Select the smallest relevant operation or collaboration depth; full ICC remains unchanged when requested. Do not load all tool specifications or print the complete operation-learning index merely to invoke one tool. Use targeted orientation or exact source when needed. Never claim a fresh-chat speed improvement without actual host evidence.

Preserve the 100-call collaboration capacity, distinct tool jobs and complete evidence. Keep full native results inside the session and use `session.brief()` for the first model-facing view; inspect selected exact results with `session.receipt(call_id)`. The brief is a partial, exact-field index with omitted-signal counts, not semantic completion. Its `detail_required_ids` lists all receipts that may contain unprojected information, including calls with a projected status. Use `session.delivery_packet()` for exact receipts from the whole current session, or `session.delivery_packet(call_ids)` for bounded retrieval; inspect `excluded_ids` for receipts not delivered in that packet. Keep the complete results available on the authorized host and account for relevant evidence before planning, applying findings or claiming completion. For Goal-to-Plan handoffs, read the full Goal result (including admission, outcomes, constraints, referents and unresolved items) and pass that exact result to grounded Plan; read the full Plan result (including frontier, route fits, phases and reasons) before implementing it. A receipt or packet alone does not establish actual model inspection, semantic correctness, implementation or outcome closure. Keep the controller's actual obligation status separate. Do not print every raw receipt by default. Small website iterations can use scoped tool operations, produce an integrated tested candidate promptly, and perform live-publication verification separately; full ICC remains available and is not a universal prerequisite for ordinary edits.

**Durable receipt handoff when evidence matters.** Before ending a material audit, repair, or multi-session workflow, preserve the full receipt bundle in an explicitly authorized private destination using `session.write_delivery_packet(absolute_path)` (or a scoped `call_ids` selection). It saves the complete field-preserving JSON representation of the selected receipts, including `arguments_json`, nested results, errors, source basis, parent IDs and omission inventory, and returns a path, session ID and exact SHA-256. Use `from Core.collaboration import read_delivery_packet` and `read_delivery_packet(path, expected_sha256=locator['sha256'])` to retrieve the full packet in a later session; examine the actual findings and excluded IDs, not just the locator or brief. Dataclasses are represented as field objects and tuples as arrays; unsupported values fail explicitly rather than being stringified or dropped. No automatic upload, public repository storage, extra routine report or new universal gate. When a durable private destination is unavailable, retain the full live receipts as long as possible and report the persistence gap. Do not treat successful transport as inspection, independent verification, or completion. For direct standalone native calls, retain the exact inputs and result by the existing private evidence route; use the full Goal receipt for Plan even when admission remains OPEN. Preserve the native OPEN result rather than bypassing review or inventing a selected plan.

**Outcome-first completion (default).** Grounded ICC verifies the admitted user outcomes and constraints independently. Read relevant full receipts, act on material blockers to those outcomes, and preserve all results for later inspection. Recommendations are optional unless the user adopts them or evidence establishes that an admitted outcome or constraint depends on them. Do not turn every recommendation, diagnostic, failed auxiliary call, or omitted receipt into a completion gate. Do not claim a complete finding audit from outcome verification.

**Explicit exhaustive finding audit.** Select `finding_policy='audit'` only when the user requests exhaustive finding accountability or an established governing requirement demands it. Supply `inventory_findings(packet, artifact_basis)` and `review_findings(packet, artifact_basis)` for independent inventory and disposition review. Existing `Core.finding_review.assess_grounded_findings` retains all receipt coverage, exact source-span validation, prior finding reconciliation, and OPEN semantics. Full receipts remain available in both modes. The default `finding_policy='outcome'` does not invoke either audit callback; `finding_accountability.status` is `NOT_REQUESTED` and is not an audit pass. Independent outcome verification remains mandatory in both modes.

For grounded ICC, `outcome_revision` is an optional callback returning a reliable nonempty revision identity for **all** artifact and witness inputs affecting the review, or None if unknown. Reuse an intermediate outcome review only when that identity is unchanged; inspect fresh evidence at potential closure. Without a reliable revision identity retain the existing review behavior. `verification` records actual inspections and `outcome_review_reuses` counts reuse separately. Do not claim model reasoning time from native callback timing.

The existing shared collaboration layer owns timing via `Core.performance.Metrics`; a persistent execution host may set one private absolute `PERSONAL_TOOLS_STATE_DIR` and use the sole `performance.sqlite3` destination. Never put diagnostic data into project files, public repositories, user-facing artifacts, separate ad hoc logs or Library uploads. With no authorized persistent destination, no fallback file is created. Full ICC flushes quietly. Other bound phases can use the same session metrics; no new logging gate or user-facing report is required. This does not establish persistent host configuration, full ChatGPT latency instrumentation or website publication.

## Conversational Goal referent discovery

### Host connection for referent discovery

For a conversational request, use the host's actual authorized file search, file read, repository lookup, calendar, task or other relevant connector. First identify required referents from the recovered goal; discover candidates, inspect evidence, and continue search where ambiguity matters. Pass the real observations to `Core.goal_host.make_discovery(search_host)` for an in-process provider, or run `python -m Core.goal_host < observations.json` in the portable runtime for a native assessment of a host's connector findings. The JSON keys are needs, candidates, searched, scope and coverage, with field names from GoalReferentNeed and GoalReferentMatch. Keep data local to the authorized host; never post private search receipts to the public Personal-Tools repository. A chat host lacking connector access reports OPEN and does not manufacture an observation. The bridge does not itself grant connector access or automate the host's semantic judgments.

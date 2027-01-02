# Personal Tools operations

**For agents entering through this document:**

Current execution and release procedures. [Root task router](../../README.md).

## Role and Scope


### Goal

Develop and maintain mathematically rigorous, independently usable reasoning and analysis tools that execute in ordinary ChatGPT Python for admitted tasks. Select tools according to the actual task, not a fixed workflow. Preserve each tool's governing job, evidence qualifications and protected behaviour while improving its mathematics, implementation, verification and availability.

Success is evidenced independently for each tool and for any explicitly selected composition. Full semantic qualification, source recovery and fresh-conversation availability remain separate obligations. Bounded execution is useful without implying full qualification.

## Starting Point


### Choose an operation

This document is a reference, not a mandatory sequence. Begin with the [root task router](../../README.md) and open only the relevant procedure.

| Need | Route |
|---|---|
| Compute and cost | [Cost-first execution](#cost-first-execution-default) |
| Public or private jobs | [Private batches](#private-mixed-batches), [Public batches](#public-mixed-batches) |
| Tool selection | [Native tool routes](#personal-tools-native-reasoning-tool-routes), [Select a tool](#select-a-tool) |
| Collaboration | [Current policy](#current-full-collaboration-policy-v2) |
| Portable release | [Release synchronization](#portable-release-synchronization) |
| Educational review | [Pedagogy review](#pedagogy-operational-review) |
| GitHub continuity | [Integration handoff](#github-first-continuity) |

These are task alternatives, not additional approval gates. The linked tool specifications and release authorities govern their respective work. Historical receipts do not establish current release status.

## Ownership and Authority


### Persistent execution boundary

ChatGPT is the semantic designer, planner, supervisor and exception resolver for a persistent system; it can also perform bounded compatible tasks when invoked. It is not the always-running engine. A separately qualified persistent execution host owns durable queues, scheduling, dispatch, worker monitoring, recovery and receipts. Native reasoning tools and ICC remain independently callable and bounded; they neither require an always-running service for ordinary use nor establish one by being invoked. See the [Capability Knowledge Base](Capability%20Knowledge%20Base.md) and [ICC specification](../ICC/ICC%20Specification.md) for the evidence and controller boundaries. Continuous operation requires a demonstrated host integration, not repeated prompts alone.

## Navigation


### Optional reader-oriented tool discovery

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

#### Interpreting evidence across tools

Keep the evaluated object, basis and evidence visible. For example, Currentness may report CURRENT for an admitted revision while Verify remains OPEN for a missing witness. Pedagogy may report COVERED_RELATIVE for selected dimensions while actual learner outcomes remain unknown. An ICC call returning successfully does not establish completion of the obligation. These labels are not interchangeable; preserve the original status and tool-specific meaning when presenting them together. Use colour, labels, shape or line styles to make distinctions readable without relying on colour alone. A diagram of dependencies is a different representation from a chronology, outcome interval or comparison frontier; choose the representation by the relationship being communicated.

When giving a result to a reader, consider an optional short explanation of what was checked, the evidence basis, what remains unknown and a useful next action. Preserve exact detailed receipts for retrieval; do not require a fixed presentation template for every task.

#### Worked example: current source, unverified outcome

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

#### Reading ICC progress

For a scoped `ICC.icc.Result`, call `ICC.icc.explain_result(result)` to retrieve three independent axes (declared obligations, distinct family participation, and direct call budget), residual IDs, observed transitions and the latest challenge. Display the disposition separately. Never treat the budget fraction as percent of work completed, or combine nested session and direct receipt counts. The current direct defaults are 20 attempts and 10 distinct successful families. Full collaboration and adaptive phase execution have separate contracts. The [ICC specification](../ICC/ICC%20Specification.md) includes an orientation example.

#### Reading Plan readiness

Use `Tools.plan.review_work_readiness` for declared dependency readiness on a named evidence basis. Separate the proposed work graph, current reported completion, unresolved predecessor IDs and actual host actionability. Stale completion evidence and contradictory dependency reports remain visible. See the [Plan specification](Tool%20Specifications/Plan%20Specification.md) for a worked example.

#### Learn any native tool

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

## Operating Instructions


### Cost-first execution default

Prefer the least expensive adequate result. Use existing evidence first. For scoped, independent read-only jobs use the local ICC entry point below before considering external reasoning. Stop when the requested outcome is adequate, the next step needs interpretation beyond the local tools, or execution reaches a limit. Never automatically retry, raise the budget, route to a model or use paid compute. When GitHub Actions execution is authorized, inspect the actual workflow's `runs-on` selector and current billing eligibility before choosing an eligible runner. A public repository or hosted-runner label alone is not proof of zero cost. Respect task-specific restrictions against hosted minutes. Do not launch a runner without checking the actual workflow selector, triggers, trust boundary, cost and authorization. For scoped tests without browser control, use the [independent connector validation routes](../../.github/validation-requests/README.md). Return a compact limitation and request explicit task-specific authorization before additional ChatGPT reasoning or paid work. Keep safety, evidence, privacy and accuracy constraints intact. Leave unsupported conclusions open.

From a clean Personal-Tools repository checkout with original LF bytes, run `python -I -B Reasoning/ICC/icc.py /private/NewResults < /private/Jobs.json` using a new private destination outside the checkout. Use the same jobs format as [`Private Batch v1.py`](../../Infrastructure/Execution/Private%20Batch%20v1.py). The CLI accepts at most 100 entries and 65,536 serialized job characters, collapses identical calls within the request and limits its local worker to 60 seconds. Use only for independent deterministic calls. A zero exit means the local pass ended. Inspect states for unresolved results. Detailed evidence remains in the private directory. STOP ends the pass even on success.

This entry point requires the repository worker and its pinned sources. The standalone worker, explicit callback APIs and GitHub workflows are separate routes. The default governs route selection and cannot enforce platform billing or other callers. Full grounded ICC still requires independent review and verified evidence.


**Routine execution is separate from tool development.** Answer ordinary information requests directly. For a relevant native operation, verify the pinned package once per unchanged isolated copy using compact verification; reuse that copy, and discover only the relevant module when orientation is needed. Do not run Personal Tools regression suites, benchmarks, whole-repository audits, package rebuilds or full learning-index dumps during routine use. Retain those for deliberate development, diagnosis and release qualification. Project outcome tests and explicitly requested full ICC remain available. See [economical execution and delivery](Integration/README%20GitHub%20Integration.md#economical-execution-and-delivery).

### Private mixed batches

Prefer local processing for private or already-local inputs. From a clean [verified source checkout](https://github.com/thytabakman-jpg/Personal-Tools/tree/6d0ae9f7ac8efed06a10c93502549fc1d4ccbd0d) with original LF line endings, run `python -I -B "Infrastructure/Execution/Private Batch v1.py" "/private/New Results" < "/private/Jobs v1.json"` in a shell with input redirection. Use a new directory outside the repository in a private location. This uses the same jobs format and pins as public mixed batches. Keep the compact report, receipts and input private. No service, model or network is required. The standalone script needs the checkout, including [`Batch Execution v1.1.py`](../../Infrastructure/Execution/Batch%20Execution%20v1.1.py). Never run untrusted Python from job input.

These are scoped operations. PD groups supplied cases by equality. Goal checks declared coverage. Verify aggregates supplied witnesses. They do not supply semantic reviews, full ICC, or a local AI service. Check skipped work and error counts and inspect receipts when the index omits relevant details.

### Public mixed batches

Use the same owner-only public workflow and request file described below. Choose either the document format or a single `jobs` array of 1 to 100 pairs, each containing an operation name and a JSON argument object. Limit the serialized request to 64 KiB. Example: `{"jobs":[["pedagogy.contrast",{"a":[0,0,0],"b":[1,1,1]}]]}`. Never commit private inputs. All reports, logs and receipts here are public.

Supported operations include `architect.cycles`, `currentness.assess`, `integrity.reopen`, `pedagogy.hues`, `pedagogy.contrast`, `project_manager.frontier`, `prose.assess`, `prose.voice`, `question.decision`, `raise_the_ceiling.dominates`, `raise_the_ceiling.compare`, `repair.patch`, `transfer.assess`, `consolidate.units`, `goal.coverage`, `knowledge_web_explorer.audit`, `multiobject.hierarchy`, `name.select`, `observe.sample`, `pd.partition`, `plan.readiness`, `reconcile.assertions`, `requirements.recover`, `root_cause.recurrence`, `search.corpus`, `show_me_the_math.closure`, `solve.candidates`, `verify.witnesses`. See [all 28 tested argument examples](https://github.com/thytabakman-jpg/Personal-Tools/blob/b02c874f6bbbffab13be00c7acda473ca12d4643/Public%20Batch%20v1.json). Each mixed run checks module hashes before importing. The report includes a bounded preview of up to six results without status. Use receipts for exact evidence. A successful run confirms execution only. Preserve grounded ICC review for questions of meaning, quality and completion.

### Public document execution

For an explicitly requested public repository run, [Public Batch v1.json](../../Infrastructure/Execution/Public%20Batch%20v1.json) selects an existing public document, a one-based starting paragraph and 1 to 50 paragraphs. The owner can update just that file on main or manually rerun the [workflow](../../.github/workflows/Public%20Batch%20v1.yml) on main. Only [`README.md`](../../README.md), [GitHub Integration README](Integration/README%20GitHub%20Integration.md) and [ICC Specification](../ICC/ICC%20Specification.md) are eligible. Keep all private data out of this route, including commit messages. Check public visibility and free standard runner availability before invoking.

Look up the push run by commit SHA. Read the compact JSON line in the verified batch step or the public-report artifact first. Retrieve public-receipts only for evidence and verify its JSON file against the reported SHA-256. Artifact retention is set to one day. The workflow pins four Python files by digest, executes Prose and voice diagnostics, and leaves semantic review open. Requalify changed code before updating pins. For private work use the isolated local route below.

### Private batch execution

For repeated read-only work on an already local data set, use [Batch Execution v1.1.py](../../Infrastructure/Execution/Batch%20Execution%20v1.1.py) outside the extracted Personal Tools v1.64 directory. This adapter pins that release only. Use a clean trusted extraction, without bytecode caches. From its root run once per batch, substituting actual absolute paths:

```sh
python -I -B "/adapter/Batch Execution v1.1.py" prose "/private/Receipts v1.json" < "/private/Jobs v1.json"
python -I -B "/adapter/Batch Execution v1.1.py" detail "/private/Receipts v1.json" DIGEST 3 17
```

For an authorized local prose diagnostic, prefer profile `document` with plain text on stdin (1 to 50 blank-line-separated paragraphs). It runs Prose and voice diagnostics locally. It cannot establish meaning or truth. For conditional work use `auto` with a JSON array of tasks, for example `[{"prose":{"text":"Example","forbidden":["placeholder"]}}]`. Violations route to repair review before voice analysis. Two more task forms use native argument objects:

* `decision` (Question.decision_footprint arguments) plus `questions` (candidate list). Supply relevant questions only. An invariant full model skips ranking. A material difference triggers ranking. Missing evidence, pending candidates and ties remain visible for review.
* `comparison` (Raise the Ceiling run_raise_the_ceiling arguments with string frame, explicit continuation_admission and protections) plus `checks` (map of candidate IDs to [profile, arguments]). Only a unique admissible frontier with no unresolved candidates triggers its supplied local check. A check never authorizes applying the candidate.

Inspect action counts and exact receipts by task number in the purpose field. At the 100-call ceiling an unfinished task counts as skipped. Keep the original input with the packet for traceability. The adapter runs only when invoked in a trusted local workspace. It does not establish desktop dispatch or change the full ICC contract.

Pass 1 to 100 JSON argument objects as an array on stdin. Example: `[{"text":"One example","forbidden":["unverified"]}]`. Generate these locally from the authorized source where possible. Profiles are prose (assess), voice (voice_diagnostics), contrast (normalized RGB a and b plus minimum ratio), rank (Question candidates with evidence and declared weights), and decision (decision_footprint). For mixed use `[["prose",{"text":"Example"}],["contrast",{"a":[0,0,0],"b":[1,1,1],"minimum":4.5}]]`. No commands or user-selected imports. Keep input, summary and receipts private.

Read the compact index first. Exit 2 indicates a transport exception, open transport or skipped work. Exit 0 can include FAIL or OPEN findings. Inspect the exact evidence for material decisions with detail and the printed SHA-256. The index is partial. For existing trusted hosts, execute accepts a fresh scoped session and local jobs. Use report on an existing ICC session after normal grounded execution, preserving all support, review and verification requirements. Never substitute a batch for full ICC. No runner or background service is installed.

### Source-grounded user-intent execution

**Continuing an existing project:** recover the prior decisions, verified project state, reusable resources and existing execution routes before generating a new plan. Bind Goal's `context_provider` for accessible continuation context and classify it as `STATE`, `RESOURCE` or `PREFERENCE` rather than another outcome. Grounded Plan checks source-bound outcome, constraint and context dispositions and exposes `existing_route_options`; `REPLAN` calls for reviewing an eligible alternative before escalation. Reuse does not imply availability or authorization. See [operational continuity](Tool%20Continuity.md#operational-continuity-for-existing-projects). No new controller or routine full-suite run is required.

For a user request involving natural-language interpretation, do not treat candidate admission or returned tool calls as semantic goal recovery or goal achievement. Use the verified native route advertised by [`Core/activation.py`](../Core/activation.py): [`Tools.goal.recover_goal_task`](../Tools/goal.py), then [`Tools.plan.run_plan_grounded`](../Tools/plan.py) where planning is needed, and [`Tools.verify.verify_grounded`](../Tools/verify.py) / [`ICC.icc.run_grounded`](../ICC/icc.py) for actual outcome verification. Standalone mathematical operations remain independently callable; the original candidate-only Goal and declared-obligation ICC interfaces remain available for genuinely formal scopes and identify their relative qualification.

1. Inventory the received user request, referenced attachments, conversation history and other material sources as [`Core.semantic.Source`](../Core/semantic.py). Include a missing expected source as text=None. Mark FULL versus EXCERPT according to the user's actual scope, not convenience. COMPLETE is a supported source-coverage judgment, not an inference from a successful upload. Explicit partial-coverage metadata overrides a COMPLETE flag. An excerpt may be sufficient for an explicitly narrower scope, but disclose the limitation.
2. Bind separate primary and challenger review callbacks to the same original source snapshot. Extract the actual outcome, constraints and instruments independently; retain exact source spans, alternative interpretations and missing information. Both callbacks receive only sources, not one another's proposed answer. Where the context supports candidate explanations for a missing item, include source-bound `Observation`, `Hypothesis` and yes/no `QuestionProbe` records. Tie each prediction to an explicit observation ID; unknown predictions remain unknown, and do not force a candidate when the evidence is insufficient. Reconcile differences explicitly; never silently change the proposal, declare both reviews identical or manufacture a reviewer identity. Python checks identities, spans, source hashes and agreement; it cannot prove semantic truth or cognitive independence.
3. Run primary and independent source-only reviews on the best available material, even when a transcript or attachment is incomplete. Retain a provisional goal when both reviews support the same interpretation, but keep overall status OPEN while material coverage remains missing. If a separate configured preflight or completion gate remains OPEN, preserve that provisional goal in the result rather than discarding useful recovery. Use available Search/Observe/retrieval routes before asking. If no retrieval adapter exists, retrieval makes no progress, or its finite rounds end, return ASK rather than remaining at RECOVER. Use Show Me the Math to filter source-grounded candidate explanations against admitted observations; use PD to identify which yes/no questions distinguish different goal effects; use minimax query selection and Question ranking to prioritize information gain against user burden. Preserve candidate alternatives and mark them as possibilities, never facts. On the next turn, add the answer to the original source inventory and rerun Goal. Do not silently narrow scope, invent missing content, mark completion or ask for information already available. `CONTINUE` only for reconciled scope and nonmaterial uncertainty.
4. Bind Plan's goal_bundle_id to the admitted source basis and its goal_ids to actual outcome IDs. Protect the recovered constraints and retain intermediate instruments separately. For ICC use the grounded entry point with the original sources, an actual collaboration session, relevance review, and independently inspected artifact/outcome witnesses. Do not discharge outcome obligations merely because a file was created, a tool returned or a call quota was met. Verify requires current artifact-basis and exact-span evidence for each declared outcome and constraint from a reviewer distinct from the producer; a reviewer label alone is not independent evidence. Re-enter Goal when material obligations change.
5. Preserve semantic review inputs, source digests, scope, retrieval history, actual registered arguments, outputs and limitations locally on the appropriate privacy boundary. Do not put user conversations, private transcripts or identifying evidence in the public repository. Scope-limited native execution, source identity, semantic review, actual outcome evidence and independent fresh-chat activation remain distinct.

The source-grounded routes include executable regressions for incomplete coverage, missing attachments, recover-first and ask-after-exhaustion behavior, nonmaterial uncertainty, source-only reviews, disagreement, stale spans, wrong Plan binding and false ICC completion after 50 actual registered calls. They are not proof that every ChatGPT host has bound these operations. Fresh-conversation dispatch and truly independent semantic judgment remain OPEN until witnessed.


Use normal collaborative ICC `run_full` with ten primary families, four other-family assistants per primary, and shared default 100-call ceiling.  Prose now supports `audit_sense_links` for declared cross-occurrence semantic identity; structural checks and semantic correctness remain distinct.

### Personal Tools: native reasoning tool routes

For current execution policy use [Current full collaboration policy (v2)](#current-full-collaboration-policy-v2), [tool selection](#select-a-tool), and the linked specifications. For the current distribution, resolve the [stable Library discovery contract](#portable-release-synchronization) rather than treating a version number below as current.

For economical full or scoped collaboration, use the [execution and delivery guidance](Integration/README%20GitHub%20Integration.md#economical-execution-and-delivery): a compact first view, exact receipt retrieval, evidence-revision-aware intermediate review reuse, and a single optional private timing sink. Capacity, modularity and independent final verification remain intact.

### PD and PDAudit portable restoration

The user-authorized fixed-frame native PD and PDAudit reference operations are included in portable synchronization, with their exact existing source and regression tests. Use [`Tools.pd.run_pd` and `Tools.pd.run_pd_audit`](../Tools/pd.py); Prose owns occurrence-level linguistic assessment. See [restoration and repository audit](PD%20Portable%20Restoration%20v1.md). This does not certify historical equivalence, universal semantic qualification, or autonomous activation.

### Root Cause application extension

[Root Cause Applications v1](Root%20Cause%20Applications%20v1.md) describes twelve diagnostic applications and four additive native audits for rival discrimination, recurrence, intervention evidence and mechanism sets. Consult the current Core strategy source for available opportunities; verify causal assurance and activation against current evidence.


### Startup and continuity

Use the [tool continuity and terminology protocol](Tool%20Continuity.md). The isolated portable startup check verifies the declared release inventory and discovers native operations. Fresh-chat dispatch and semantic qualification remain separate OPEN gates. Repair now exposes a source-grounded load-bearing terminology audit. Preserve the last independently verified archive until the successor is qualified.

### Goal application extension

[Goal Applications v1](Goal%20Applications%20v1.md) describes twelve native applications and four additive audits for goal drift, outcome traceability, evidence fitness and portfolio conflicts. Consult the current Core source for job-relative collaboration suggestions; semantic interpretation requires independent evidence.


### Individualized collaboration strategies

For a full specialist analysis, use the result-sensitive [`Core.strategies.strategy_application`](../Core/strategies.py) adapter with a genuine need selector, admitted application binding, integration callback and support review. [Tool Collaboration Strategies v1](Tool%20Collaboration%20Strategies%20v1.md) documents 177 job-relative opportunities across the 25 portable specialists. This is guidance, not a fixed sequence or a substitute for actual capability discovery. Use ICC's existing full ten-primary policy; four admitted other families per primary remain the minimum. All 25 families have native transport fixture coverage; real-world semantic qualification remains OPEN.


### Current full collaboration policy (v2)

Use [`ICC.icc.run_full`](../ICC/icc.py) for normal collaborative ICC. Each full specialist analysis uses at least four admitted distinct other-family assistants; ICC uses at least ten such primary specialists. The minimal registered campaign is 50 calls, with a shared default ceiling of 100 and a direct ICC attempt ceiling of 20. Scoped supporting operations terminate without mandatory further recursion. See [current collaboration contract](Tool%20Collaboration%20and%20Optimization%20v2.md). [`Core.collaboration.collaborative_application`](../Core/collaboration.py) supplies a generic result-sensitive adapter for any registered native operation. Raw `run` is explicitly scoped; a ten-family raw run needs a scope reason.  517 local regression tests passed; semantic host discovery remains OPEN.



### Architecture and operating principles

- One distinct governing job per tool family. Shared operations and overlapping applicability do not imply shared semantic authority.
- Each tool accepts its own admitted inputs; they may come from the user, host, another tool, or another valid provider. No named tool, controller, sequence or recursive cycle is a universal prerequisite.
- Select no tool, one tool or a combination as the task warrants. A combination is an invocation decision, not a permanent architecture. Respect any genuinely necessary, operation-specific mathematical prerequisites and existing configured-execution gates.
- Distinguish semantic ownership, evidence provision, review, code reuse, runtime dependence and mutation authority. A provider does not inherit the receiving tool's governing job.
- Core owns only demonstrated common contracts meeting its admission criteria; do not centralize tool-specific semantics or create speculative abstractions.
- GitHub is the source authority. Ordinary ChatGPT Python remains a first-class bounded execution environment. Every previously valid direct native invocation remains available without Work Mode, Codex, GitHub Actions, an external network or the personal computer. Qualified GitHub and desktop routes add execution options for compatible operations; they do not replace ChatGPT or become mandatory dependencies. See [additive cross-host routing](Capability%20Knowledge%20Base.md#additive-cross-host-routing).
- Preferred routine use is by tool name with native execution when available, using a verified reusable local package without repeated API requests or credentials. Distinguish pinned-version execution from verified latest-version execution; establish package integrity, supported environment, adapter coverage and applicable validity policy, and disclose stale or unknown status. Neither unlimited host execution nor automatic fresh-chat availability follows. Preserve native mathematics, semantic contracts, verified algorithms, exact identities, protected constraints, regression evidence, lineage and execution-claim integrity across packaging, routing, distribution, certification and adapter changes. Do not replace a required configured gate (including historical MT where applicable) without an approved preserving equivalent, or substitute informal reasoning for native execution. If an architectural replacement is materially needed, compare minimal repair, independent portable capsules and relevant successor designs against the same acceptance criteria; select the smallest preserving solution, not a presumed whole-system rewrite. The historical Take-5 repair / capsule / Take-6 comparison is a research candidate, not a completed benchmark or a required migration. [Recovered objective](https://github.com/thytabakman-jpg/Reaserch/blob/de66da7b1603b43a90fb3007a7082d40351e6506/Tool%20Research%20Transfer%20v1.md#execution-memo-objective) and [decision criteria](https://github.com/thytabakman-jpg/Reaserch/blob/de66da7b1603b43a90fb3007a7082d40351e6506/Tool%20Research%20Transfer%20v1.md#execution-memo-decision).

### Structure

| Location | Responsibility |
|---|---|
| [Documentation index](README.md) | Navigation, current status, outstanding development obligations and release evidence |
| [Tool Documentation Standard](Tool%20Documentation%20Standard.md) | Documentation, responsibility boundaries and verification standards |
| [Knowledge Web](Knowledge%20Web.md) | Typed relationships, file registry and change impacts |
| [Capability Knowledge Base](Capability%20Knowledge%20Base.md) | Canonical resource capabilities, workload routing, measured evidence and execution limitations |
| [Tool Specifications](Tool%20Specifications/) | Individual governing tool contracts |
| [Core specification](Core.md) and [Core](../Core/) | Admitted shared contracts and realizations |
| [Tools](../Tools/) | Independently callable implementations |
| [ICC](../ICC/) | Optional repertoire-independent controller; [specification](../ICC/ICC%20Specification.md) and [Python implementation](../ICC/icc.py) |
| [Tests](../Tests/) | Independent verification of tools and selected compositions |
| [Maintenance](../../Infrastructure/Maintenance/README.md) | Host-side local repository inventory and GitHub maintenance utilities; separate from reasoning runtime |

<a id="initial-scope"></a>
<a id="design-standard"></a>

### Select a tool

Use the [tool boundary and selection map](README.md#tool-selection-and-boundaries). The individual specification governs exact inputs, outputs, protection, limitations and authority. Use the smallest sufficient set of tools for the requested result. For consequential multi-step execution, freeze the governing goal and distinguish actual outcomes, constraints and intermediate work; challenge route complexity and user burden before selecting actions; use guarded ICC where it fits, or equivalent direct checks, and require independent actual-outcome evidence before claiming completion. A plan is not execution, and a boundary is not success. Do not invoke a second tool simply because it is listed as a potential collaborator.

### Development and use

1. Develop recursively when beneficial, using existing tools as optional aids; establish bounded contracts, implement and verify them, then extend. Full recovery is not a prerequisite for justified bounded development.
2. Preserve protected functionality or obtain authority for a changed job. Keep source provenance and unresolved mathematical distinctions explicit.
3. Apply the [documentation standard](Tool%20Documentation%20Standard.md), including unique semantic ownership, implementation correspondence and independent tests. Keep development machinery out of the runtime package.
4. Use the appropriate scoped suite in ordinary Python. Python 3.10+ is the initial target; predecessor SMTM defaults to 3.12+, and cross-version compatibility remains open. Validate representative real tasks and failure cases; do not bypass configured gates or invent evidence.
5. Distribute only verified runtime versions via the procedure below. Keep external file access in a separately authorized service. Optional external execution workflows belong to the host-side maintenance boundary, not the native runtime. The [bounded persistent execution adapter](../../Infrastructure/Maintenance/Persistent%20Native%20Execution.md) is an example; qualify further routes independently and retain direct native invocation.

Every material repository change invokes the [change-triggered system refresh](Tool%20Documentation%20Standard.md#change-triggered-system-refresh). The [source relationship map](Knowledge%20Web.md#5-explicit-local-source-relationships) is a derived architectural index, not a runtime prerequisite or fixed tool list.


### Bounded execution and integration

No installation, external package or central controller is required for the current native functions. For complex ICC tasks with material completion uncertainty, use the current optional independent completion challenge (`CompletionReview`, `challenge=...`) and Verify's `verify_completion` to check residual coverage, licensed routes and genuine boundaries. Admit or reopen necessary work before closure. Do not equate exhausted proposals or a certified boundary with successful completion. Use actual host evidence and the current verified runtime; ICC is not required for direct independent tools. ICC is optional and independently callable. Normal full ICC uses [`ICC.icc.run_full`](../ICC/icc.py), at least ten distinct primary families, at least four admitted other-family assistants for each full primary, a shared default ceiling of 100 registered calls and a direct primary attempt ceiling of 20. Scoped `run` requires a justified scope when using a narrower analysis. A returned invocation is not semantic verification. Run from the repository/package root. For the current scope including PD/PDAudit, run:

```python
import unittest
suite = unittest.TestLoader().discover('Tests')
assert unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful()
```

The [cross-tool tests](../Tests/test_integration.py) demonstrate two real execution paths on the local Python source inventory. Host-supplied semantic evidence, candidates and predicates remain explicit; direct native calls do not establish configured legacy execution. The repository is the authoritative source for specifications and research. A runtime distribution contains the scoped Python modules and tests, with provenance; it is a bounded bootstrap, not a full specification migration or qualified semantic release.


### Qualification status: verify current evidence

Historical test counts and release receipts are not current release evidence. Confirm current test results, source inventory and release evidence through [Documentation index](README.md) and the [portable synchronization contract](#portable-release-synchronization) before making a present-tense claim.

Current continuity capabilities, tool availability and portable distribution scope are determined from the canonical source inventory, runtime manifest, specifications and fresh qualification evidence. Do not treat version labels, past test counts or old Library receipts as current proof. See the [Documentation index](README.md) for tool routes and the [portable release procedure](#portable-release-synchronization) for verification.
### Portable release synchronization

Version: 1.7 | Governing source: this section on live main. The [first synchronization receipt](README.md) records the actual tested method.

This section owns repository-to-Library distribution. The ChatGPT maintenance consumer executes it under user authorization; the documentation standard governs verification, each specification owns its tool contract, and the [documentation index](README.md) owns release evidence. Core and native reasoning tools do not own retrieval, publishing or Library mutation. GitHub main is authoritative; a ZIP is a verified distribution, not a competing research repository. Nightly **Synchronize Personal Tools** (approximately 02:00 America/Toronto) and the manual command **Synchronize Personal Tools** invoke this same live section. Ordinary ChatGPT Python and Library access remain the independent verification and publication route. Source retrieval, archive preparation, and other suitable bounded work may use direct connectors or verified, authorized self-hosted runners on the user's computer as the preferred Actions route, including for private repositories. Genuinely free public-repository GitHub-hosted runners remain an optional qualified fallback. Private repository visibility does not establish which runner is selected. No paid or quota-consuming GitHub-hosted runner minutes without explicit task-specific permission. Confirm actual repository visibility, runner selector, workflow triggers, cost and trust before dispatch; never expose private inputs to public runners. No particular host is mandatory. See the [Capability Knowledge Base](Capability%20Knowledge%20Base.md) for the canonical runner authorization rule.

**Stable Library discovery and refresh contract.** Start at the stable Library Operations Map and enumerate the versioned `Personal Tools vX.Y.zip` candidates at its current discovery location (resolve the current folder from the Operations Map). Do not direct a user or agent to a fixed version, archive ID, digest or commit in a navigation guide. Resolve the current source from live GitHub main and the active archive from its manifest, independently verified Git blob inventory and persistent readback. Select the highest numeric release among verified source-equivalent candidates; a higher version, timestamp or name alone is not proof. If no candidate matches the current scoped source and runtime instructions, use the existing refresh procedure; when that cannot be completed, use the best verified prior release only with its actual basis and explicit stale/unknown status. A failed direct download or absent plugin registration is not proof of unavailable native tools. No tool-specific README or hard-coded default module is permitted. A refresh (including NO_CHANGE_VERIFIED) checks the stable Library Operations Map, launcher/consumer routing if accessible, and currentness claims in documentation; update stale references and verify readback before reporting routing complete. Historical release identities remain in receipts, never as current navigation. Fresh-chat discovery remains independently OPEN until witnessed.

#### Knowledge-web reconciliation (every synchronization)

The same nightly and manual synchronization has two independently verified outcomes: current portable tools and current knowledge-web navigation. Run this reconciliation on every invocation, even if the portable runtime is unchanged, and continue the navigation work independently when a runtime transfer is blocked.

- Begin with the existing [Personal Tools Knowledge Web](Knowledge%20Web.md), [Capability Knowledge Base](Capability%20Knowledge%20Base.md), documentation index, and the current Library Operations Map discovered at the Library root. Follow the map's live repository and project-owner routes to enumerate all registered active knowledge webs, including the Study Guide/Triangles project on its authoritative branch, Research-System governance and the Limits-of-Justification research web. Discover additional active webs from those owner indexes, not from historical archives or a hard-coded list of versions. Retired maps are redirects; validate their targets without reviving them.
- Pin each authoritative branch/tree; compare actual tracked paths and directory inventories with the web's registry, local entry points, parent redirects, links, ownership, changed source relationships and consumer routes as applicable. For repository maps check missing/stale/duplicate identities against exact sets; for generated webs follow their existing generator/validation contract. Review diffs since the last verified basis to bound work. Separate path/link evidence, source relationship evidence and semantic claims; do not manufacture a witness or infer live publication.
- Repair verified stale or missing navigation, ownership and dependency records in their existing governing files, preserving historical evidence and domain ownership. Update affected cross-web links and the Library map in place. Do not alter research conclusions, website runtime, live deployments, private access settings or unrelated source merely to refresh a map. Respect existing authorization, branch ownership, concurrent edits, confidentiality and runner-cost boundaries. In private repositories inspect workflow triggers and `runs-on` selectors before any write; prefer verified, authorized self-hosted runners on the user's computer. Private repository visibility alone does not imply self-hosted execution. Never trigger paid or quota-consuming GitHub-hosted Actions without explicit task-specific permission. If a safe write or verification route is unavailable, record the precise blocker rather than silently skipping the web.
- Integrate repairs using guarded current-head writes, then independently read back updated maps and recheck their inventory/link coverage and cross-web routes. Record each discovered web's authoritative location, inspected source basis, VERIFIED_UNCHANGED / UPDATED_VERIFIED / OPEN disposition and outstanding gaps in the existing synchronization receipt. A runtime no-change result does not excuse stale knowledge webs. Do not churn version labels, generate a new ZIP, or make commits for unchanged navigation. A documentation-only web repair outside portable scope does not require a new archive; reconcile any actual portable-scope change before publication.
- Report the portable runtime and knowledge-web outcomes separately; overall synchronization cannot be called complete if a required web remains OPEN. Avoid duplicate schedules, registries, map copies or redundant success notifications. Preserve the user's existing independent fresh-conversation qualification requirement.

#### 1. Freeze the source and discover the active distribution

- Read the live main branch head using [branch metadata](https://api.github.com/repos/thytabakman-jpg/Personal-Tools/branches/main). Freeze its full commit SHA H and enumerate its [Git tree](https://api.github.com/repos/thytabakman-jpg/Personal-Tools/git/trees/main?recursive=1) using H rather than main for the actual request. Reject a truncated inventory; enumerate subtrees if necessary. Use the connected GitHub tools, not a public web-search result or cached file list.
- Runtime scope is every tracked Python file under repository Reasoning/Benchmarks/, Reasoning/Core/, Reasoning/Tools/, Reasoning/ICC/ and Reasoning/Tests/, including the separately authorized Tools/pd.py and Tests/test_pd.py reference candidate. Archive member names and manifest keys omit the leading Reasoning/; prepend it to resolve each member against the current Git tree or fetch path. Historical archive commits before the root migration use their original tree paths. Derive the inventory dynamically; do not hard-code the first release's count. Include the generated runtime README and manifest and the exact tracked support files needed by the scoped tests. The admitted support inventory contains the exact Pedagogy specification required by [`Tests/test_pedagogy_package.py`](../Tests/test_pedagogy_package.py), Population Opportunity Extensions, Goal Applications v1, Root Cause Applications v1, Tool Collaboration Strategies v1, Tool Collaboration and Optimization v1 and v2, Tool Continuity, PD Portable Restoration v1, and the tracked Documentation/Integration/README GitHub Integration.md. Existing historical guidance remains historical. Verify each support file against the same pinned Git tree; record its blob hash separately as `support_files_git_blob_sha1` (absent in older releases means no declared support files). Exclude caches, temporary files, research archives and development-only machinery.
- Follow the Library Operations Map to the current runtime folder (follow pagination until the relevant inventory is complete). Find Personal Tools versioned ZIPs by their actual Library metadata, not just name or modification time; materialize the exact backing file ID of the best verified prior runtime. Inspect the ZIP member list and manifest. A same-name skeleton, a filename suffix such as (1), an attachment in this chat, or a generated-file notice is not proof of a usable persistent release.
- Validate all archived Python and declared support-file bytes against their manifest and the historical pinned Git tree. Reject missing, duplicate, unexpected or unsafe archive paths and malformed manifests. Preserve the last usable release if validation fails; recover verified files independently from GitHub instead. Never send stale Library bytes back to GitHub. Before discarding or replacing any candidate ZIP, follow [GitHub-first integration](Integration/README%20GitHub%20Integration.md): compare all archive members to their admitted base and current main, reconcile unique authorized tool improvements into canonical source, and preserve historical evidence durably. Unresolved unique work blocks retirement of that candidate, not unrelated work.

#### 2. Compare first, transfer only the necessary source

Let B be the verified prior release's path-to-Git-blob map and T the frozen target runtime map. Classify each path as unchanged (same hash), changed, added or removed. Reuse verified unchanged bytes directly from the prior ZIP, omit removed paths from the candidate only, and retrieve changed and added bytes from H. Unchanged tool source and tests are not downloaded or transcribed again. Compare the separately declared support inventory and blob hashes by the same method. If B and T and the support map are identical and runtime instructions/scope have not materially changed, verify the persistent release and finish without creating another ZIP; a documentation-only commit or a verification receipt does not itself invalidate the runtime. Record the verified source commit and separately the current main against which equivalence was established. Never rewrite an archive's historical source identity to pretend it originated at the newer commit.

**Source transfer routes.** The [portable source export workflow](../../.github/workflows/portable-source-export.yml) produces a commit-pinned read-only candidate automatically after scoped runtime or test-support changes on public main, or via an explicit dispatch. It does not publish to the Library; a ChatGPT consumer independently verifies exact Git blobs, tests, packages and verifies persistence. Use a matching unexpired artifact where available. The independently successful transport is documented in the [reconciliation record](Portable%20Refresh%20Reconciliation%20v1.md). Choose the lowest-burden qualified route: a commit-pinned exact source archive from a free public runner or authorized self-hosted desktop runner, verified incremental reconstruction through the connector, or another demonstrated direct source retrieval route. An Actions artifact is a transport candidate, not a verified release; check its complete scoped inventory and Git blob identities independently in ordinary ChatGPT Python before tests and publication. Direct cloning or archive downloads from ordinary Python previously failed because external network access was unavailable; do not repeatedly try a known unavailable route. The following incremental reconstruction remains an available fallback.

1. Read the [comparison endpoint](https://api.github.com/repos/thytabakman-jpg/Personal-Tools/compare/c15a1f7f9c32f9168c354f2b162d6e20fbd5b483...c36755ecd4dce3bab6b4a746c293378044b07980), replacing both example SHAs with the verified prior commit and H. The returned changed-file patches are compact transfer evidence, not an authoritative substitute for the target tree.
2. For a verified old text file and complete unified diff, reduce each consecutive change run into (zero-based old-file line offset, number of removed lines, exact inserted text). Transfer these compact edits to Python in small groups. Apply them to the original line array in descending offset order, preserving whitespace, UTF-8 bytes and final-newline semantics. Do not apply offsets to a progressively shifted array in ascending order. Check old hunk context when available; do not trust a truncated or missing patch. Compare every resulting file to the target blob hash.
3. For additions, missing patches, binary files, ambiguous line endings, missing old bytes, failed patch verification, or excessive change size, retrieve the exact file at H using the GitHub connector's fetch_file with repository_full_name, the source path (Reasoning/ + archive member for the current layout), ref=H (UTF-8 or base64 as appropriate). Transfer in manageable batches; fetch exact line ranges if necessary and verify the reconstructed whole file. Never use a guess, reconstructed approximation, or mismatching file. Avoid requesting the entire repository in one connector batch: the first architectural inventory encountered a tool-call limit.
4. Work in a disposable directory. The only admission criterion for a repository source file is exact identity with T. A compact reference implementation of the byte-level check and edit method:

```python
import hashlib

def git_blob_sha1(data: bytes) -> str:
    return hashlib.sha1(
        b"blob " + str(len(data)).encode("ascii") + b"\0" + data
    ).hexdigest()

def reconstruct(old: bytes, edits, expected_sha: str) -> bytes:
    # Edits are disjoint old-line coordinates derived from complete hunks.
    # The caller verifies the old blob and hunk context, and preserves newline semantics.
    lines = old.decode("utf-8").splitlines(keepends=True)
    limit = len(lines)
    for start, removed, inserted in sorted(edits, reverse=True):
        if not (0 <= start <= start + removed <= limit):
            raise ValueError("INVALID_OR_OVERLAPPING_EDIT")
        lines[start:start + removed] = [inserted] if inserted else []
        limit = start
    data = "".join(lines).encode("utf-8")
    if git_blob_sha1(data) != expected_sha:
        raise ValueError("TARGET_BLOB_MISMATCH")
    return data
```

Use the exact verified prior bytes and check the full final path/hash inventory, including reused files. A mismatch blocks release; recover only the mismatched file by the fallback route. Do not repeat already successful transfers.

#### 3. Verify, package and verify again

<a id="routine-native-execution-qualification"></a>

**Routine native execution qualification.** Maintain the tool inventory through the existing specification, implementation and test maps: exact entry point, input contract, dependencies, host semantic adapters, applicable gates, test evidence, and native versus prompt-only or deferred status. For a material acquisition or execution failure, reproduce the exact blocker where possible and locate the smallest failed boundary; preserve its actual receipt. Evaluate any materially different packaging candidate against the same admitted inventory, capability-preservation criteria and representative positive, negative and regression cases. Measure package size, initialization and per-invocation overhead when changing the execution architecture. Separate locally executed native results from prompt analysis, and do not claim zero metered usage merely because an execution route avoided Actions, Work Mode, Codex or paid APIs; report observable counters or their unavailability. Use the following package and persistent-retrieval tests and the independent fresh-conversation criterion in §4; qualification remains per tool and per applicable gate. Historical alternatives (minimal Take-5 repair, portable capsules, Take-6) remain comparative candidates only when material to the present system, not mandatory work or approved migrations. Obtain authority for a consequential replacement separately. The December 4 incident replay and any comparative claims not supported by actual receipts remain OPEN; no historical result is inferred from the current package. [Recovered acceptance criteria and original work plan](https://github.com/thytabakman-jpg/Reaserch/blob/e599034209cd960c976b6cacaaf24296add3a134/Tool%20Research%20Transfer%20v1.md#execution-memo-qualification).

Run the complete scoped unit and integration suite in a new ordinary ChatGPT Python process rooted in the clean candidate directory: `python -m unittest discover -s Tests -v`. The authorized PD/PDAudit reference files are included; this command discovers every included test. Record actual Python version, test count, failures/errors, exit status and source inventory. Do not count test definitions as test execution. Do not claim semantic qualification beyond the tests. If a test fails, keep the current release and report the defect; no unverified publication.

Use the stable name Personal Tools vX.Y.zip (initial v1; minor increment for compatible improvements; major increment for a breaking change). Keep only scoped source, tests, explicitly admitted test support, generated README and manifest; avoid nesting them in an extra directory. The README is a system-wide entry point following the [portable README generation contract](Integration/README%20GitHub%20Integration.md#portable-readme-generation-contract), including generic activation, request-relative discovery, links to pinned specifications and this live protocol, and scope limits. For ICC include its optional invocation interface and link to the pinned ICC specification; controller availability is not automatic host activation. Maintain the existing manifest keys artifact, source_repository, source_commit, python, scope, python_files_git_blob_sha1, generated_readme_sha256, test_methods_passed, qualification, previous_release and source_verification. Include `support_files_git_blob_sha1` for verified test support and a concise record of prior source basis and test results, not old source copies. Compute SHA-256 of the generated archive externally; a ZIP cannot contain its own final digest without self-reference. Verify the ZIP has exactly the expected member set and no unsafe paths; extract to a different clean directory, recheck hashes and rerun all tests. Validate an actual native entry point, not a narrative substitute.

#### 4. Publish once and verify persistent retrieval

**One publisher, one release identity.** A release identity is the canonical versioned filename, pinned source commit, source-map manifest and whole-archive SHA-256. The GitHub export workflow creates one commit-pinned Actions artifact; it does not write to the ChatGPT Library. The Library upload action has no idempotency key, and repeated upload calls can create separately identified duplicate-suffix objects. Do not treat upload as a retry-safe operation.

- Use the pure [Library release decision helper](../../Infrastructure/Maintenance/library_release.py) with the complete Library inventory and exact SHA-256 values. Its tests are [here](../../Infrastructure/Maintenance/test_library_release.py). The helper decides reuse, one upload, reconciliation or block; it never performs a Library action.
- Assign one publisher to the release identity. Other conversations or agents perform read-only reconciliation. The helper's `exclusive_publisher` input is a host assertion, not a global lock. If another publisher may be active, stop before upload.
- Recheck live main before publishing. If its scoped source map or runtime contract changed, reconcile against the newer snapshot and retest; if only unrelated documentation/receipt content changed, record source-equivalence without triggering a needless new release.
- List the complete current runtime discovery folder from the Library Operations Map, including suffixed names and possible export copies. Materialize every same-version candidate and any apparent same-digest candidate by exact backing file ID. Compare whole-file SHA-256, not names or sizes.
- If the exact candidate SHA already exists, reuse its exact backing file ID and do not upload. If a same-version entry has an unknown hash, materialize and hash it. If the same version is occupied by different bytes, block and resolve the version conflict. Never overwrite a prior release or silently accept a suffix copy.
- Only when the complete inventory proves the version is unoccupied, no identical archive exists, and no prior attempt is unresolved, record the upload intent and call Library upload once using the exact exported `source_file_ref.file_id` or verified container path. Do not send the same upload again as a retry.
- If the upload response is ambiguous, record `UNKNOWN_OUTCOME` and do not upload again. Re-list and materialize same-version candidates. Reuse a matching SHA if found. A new attempt is admissible only after a fresh complete inventory plus evidence that the previous request was never dispatched or that the candidate is absent. If absence cannot be established, stop OPEN.
- After success, read back the exact returned backing file ID, compare the full SHA-256, validate the manifest and every source/support blob, and record the Library file ID, backing file ID, path, source commit, archive hash and attempt state. An upload response alone is not persistence proof.
- If duplicate copies are discovered, group them only by exact whole-file SHA-256 and preserve one canonical entry per release identity. Do not delete by name, size or creation time. Retire only exact duplicate IDs after the surviving entry has been read back and verified. Preserve the prior working release for rollback.
- Do not attach or emit a `sandbox:/mnt/data/...` download for a materialized Library runtime ZIP. A sandbox-delivered verification copy was observed reappearing as a new Library object. Keep the materialized archive internal for hashing and tests; user-facing references use the canonical Library path and exact IDs in text, or the authoritative GitHub source/artifact URL.

The helper does not establish cross-conversation locking. If the host cannot exclude concurrent publishers, fail closed rather than pretending a local decision is a global lease. Keep the receipt in the existing release record; do not create another scheduler, runner, queue or registry.

- Materialize the persistent entry by its backing file ID into a different directory. Compare its full SHA-256 with the verified candidate, validate the manifest and every source and support blob, extract and rerun tests in a clean process; import and execute a real native entry point from that retrieved archive. Confirm main's source equivalence again. Reconcile and read back the stable discovery route even for no-change refreshes; do not hard-code a release in the map. This establishes persistent retrieval and bounded runtime execution, not new-conversation discovery.
- A genuinely separate conversation must discover the current Library release without relying on this chat's attachment, path or Python state and execute a requested native tool with its actual inputs and result. Record that witness separately. Until it exists, report fresh-chat qualification OPEN; do not manufacture it from clean-process tests. A manual cross-chat check may be needed if the automation cannot create and verify an independent conversation.


#### 5. Retire redundant distributions and record the outcome

Keep one active verified runtime release after the successor's persistent and fresh-chat retrieval are verified. Inventory all relevant prior Library copies, including exact duplicate names and obsolete skeletons. Inspect content and prove that unique information is preserved in GitHub history, current authoritative files or the successor. Match whole-file bytes for exact duplicates. Delete only explicitly authorized superseded distribution copies by their verified Library IDs, then relist to confirm removal. Preserve unrelated files, original research, Git history, and the last usable runtime on failure. A name or older version alone does not establish redundancy. Do not add ZIPs to GitHub main merely to distribute them.

Record source commit, current main at final check, scoped hash map, transfer counts (reused/changed/added/removed), Python version, actual tests and failures, archive name and SHA-256, persistent Library identity and retrieval evidence, native invocation result, fresh-chat witness or OPEN reason, retired IDs and remaining blockers in the documentation index or a concise run receipt. A receipt-only commit must not trigger another release. Distinguish NO_CHANGE_VERIFIED, RUNTIME_PUBLISHED_FRESH_CHAT_OPEN, SYNCHRONIZED, and BLOCKED with evidence. If the saved nightly task cannot be inspected or invoked through a particular automation action, report that action's failure separately from the release result; do not create a duplicate schedule to compensate for an unverified status lookup.

For explicit requests to run a Personal-Tools tool, retrieve the current verified release and invoke the actual Python entry point with a recorded source basis, inputs, output and limits. ChatGPT owns semantic reasoning and candidate generation; Python owns admitted formal computations; Core owns demonstrably shared operations. Repository inspection and semantic reasoning alone are not native execution receipts.


### Pedagogy operational review

For an unqualified Pedagogy request, use [`Tools.pedagogy.review_task`](../Tools/pedagogy.py) with the actual artifact and current evidence basis. Full review accounts for the atlas, requests missing evidence, runs relevant native operations, and exposes collaboration needs; use the existing collaboration session and actual artifact verification. See [operational review and preservation](Tool%20Specifications/Pedagogy%20Specification.md#18-operational-review-and-preservation). Targeted calculations retain their direct entry points. Host rendering and independent fresh-chat dispatch remain separate qualifications.


### Optional population opportunity extensions

See [Population Opportunity Extensions](Population%20Opportunity%20Extensions.md) for the six additive capabilities, their bounded interfaces and historical evidence. The source and tests are tracked without reverting concurrent ICC changes.

### GitHub-first continuity

[GitHub-first tool integration and refresh](Integration/README%20GitHub%20Integration.md) is the exact tracked handoff included in each successor runtime ZIP. Integrate authorized improvements in GitHub before refreshing or retiring their candidate. Do not allow a ZIP-only implementation to disappear on refresh.

### Economical execution and delivery

**Separate use from development.** Ordinary questions do not activate Personal Tools unless useful or requested. Ordinary tool execution uses the relevant admitted operation from the already verified package. Do not run repository-wide regression suites, benchmarks, full-tree audits, rebuilds or release qualification as part of normal tool startup or every invocation. Those remain available for explicit development, diagnostic or release work. Project-specific checks needed to establish the actual requested outcome remain in scope; they are not the Personal Tools development suite. Select the smallest relevant operation or collaboration depth; full ICC remains unchanged when requested. Do not load all tool specifications or print the complete operation-learning index merely to invoke one tool. Use targeted orientation or exact source when needed. Never claim a fresh-chat speed improvement without actual host evidence.

Preserve the 100-call collaboration capacity, distinct tool jobs and complete evidence. Keep full native results inside the session and use `session.brief()` for the first model-facing view; inspect selected exact results with `session.receipt(call_id)`. The brief is a partial, exact-field index with omitted-signal counts, not semantic completion. Its `detail_required_ids` lists all receipts that may contain unprojected information, including calls with a projected status. Use `session.delivery_packet()` for exact receipts from the whole current session, or `session.delivery_packet(call_ids)` for bounded retrieval; inspect `excluded_ids` for receipts not delivered in that packet. Keep the complete results available on the authorized host and account for relevant evidence before planning, applying findings or claiming completion. For Goal-to-Plan handoffs, read the full Goal result (including admission, outcomes, constraints, referents and unresolved items) and pass that exact result to grounded Plan; read the full Plan result (including frontier, route fits, phases and reasons) before implementing it. A receipt or packet alone does not establish actual model inspection, semantic correctness, implementation or outcome closure. Keep the controller's actual obligation status separate. Do not print every raw receipt by default. Small website iterations can use scoped tool operations, produce an integrated tested candidate promptly, and perform live-publication verification separately; full ICC remains available and is not a universal prerequisite for ordinary edits.

**Durable receipt handoff when evidence matters.** Before ending a material audit, repair, or multi-session workflow, preserve the full receipt bundle in an explicitly authorized private destination using `session.write_delivery_packet(absolute_path)` (or a scoped `call_ids` selection). It saves the complete field-preserving JSON representation of the selected receipts, including `arguments_json`, nested results, errors, source basis, parent IDs and omission inventory, and returns a path, session ID and exact SHA-256. Use `from Core.collaboration import read_delivery_packet` and `read_delivery_packet(path, expected_sha256=locator['sha256'])` to retrieve the full packet in a later session; examine the actual findings and excluded IDs, not just the locator or brief. Dataclasses are represented as field objects and tuples as arrays; unsupported values fail explicitly rather than being stringified or dropped. No automatic upload, public repository storage, extra routine report or new universal gate. When a durable private destination is unavailable, retain the full live receipts as long as possible and report the persistence gap. Do not treat successful transport as inspection, independent verification, or completion. For direct standalone native calls, retain the exact inputs and result by the existing private evidence route; use the full Goal receipt for Plan even when admission remains OPEN. Preserve the native OPEN result rather than bypassing review or inventing a selected plan.

**Outcome-first completion (default).** Grounded ICC verifies the admitted user outcomes and constraints independently. Read relevant full receipts, act on material blockers to those outcomes, and preserve all results for later inspection. Recommendations are optional unless the user adopts them or evidence establishes that an admitted outcome or constraint depends on them. Do not turn every recommendation, diagnostic, failed auxiliary call, or omitted receipt into a completion gate. Do not claim a complete finding audit from outcome verification.

**Explicit exhaustive finding audit.** Select `finding_policy='audit'` only when the user requests exhaustive finding accountability or an established governing requirement demands it. Supply `inventory_findings(packet, artifact_basis)` and `review_findings(packet, artifact_basis)` for independent inventory and disposition review. Existing `Core.finding_review.assess_grounded_findings` retains all receipt coverage, exact source-span validation, prior finding reconciliation, and OPEN semantics. Full receipts remain available in both modes. The default `finding_policy='outcome'` does not invoke either audit callback; `finding_accountability.status` is `NOT_REQUESTED` and is not an audit pass. Independent outcome verification remains mandatory in both modes.

For grounded ICC, `outcome_revision` is an optional callback returning a reliable nonempty revision identity for **all** artifact and witness inputs affecting the review, or None if unknown. Reuse an intermediate outcome review only when that identity is unchanged; inspect fresh evidence at potential closure. Without a reliable revision identity retain the existing review behavior. `verification` records actual inspections and `outcome_review_reuses` counts reuse separately. Do not claim model reasoning time from native callback timing.

The existing shared collaboration layer owns timing via `Core.performance.Metrics`; a persistent execution host may set one private absolute `PERSONAL_TOOLS_STATE_DIR` and use the sole `performance.sqlite3` destination. Never put diagnostic data into project files, public repositories, user-facing artifacts, separate ad hoc logs or Library uploads. With no authorized persistent destination, no fallback file is created. Full ICC flushes quietly. Other bound phases can use the same session metrics; no new logging gate or user-facing report is required. This does not establish persistent host configuration, full ChatGPT latency instrumentation or website publication.

### Adaptive Plan implementation

A normal Plan invocation returns dependency-ready phases. When implementation is authorized, use [`ICC.icc.run_adaptive_plan`](../ICC/icc.py) with the current `Tools.plan` module and host callbacks for observation, semantic requests, admission, execution and independent review. Reassess after every phase rather than blindly following the original route. Ask once for implementation authorization if absent; do not repeatedly ask for in-scope changes. Preserve the original goal and authority, block uncertain replay, and verify closure independently. See the [Plan contract](Tool%20Specifications/Plan%20Specification.md#adaptive-phase-planning-and-implementation-handoff) and [ICC composition](../ICC/ICC%20Specification.md#adaptive-plan-implementation). Standalone planning and general ICC invocations remain available.


### Optional population-level Pedagogy review

[`Tools.pedagogy.review_population`](../Tools/pedagogy.py) reports declared system-wide coverage and evidence freshness without certifying semantic quality or changing the existing per-unit interface. See the Pedagogy specification v1.3.


## Current JavaScript and scene intake status (2027-01-02)

Native Architect now consumes bounded lexical JavaScript references from Core/source_intake.py. Native Pedagogy review_task accepts kind rendered_scene with externally supplied frame metrics, evaluated through Show Me The Math assess_render_trace. Neither capability captures a browser scene or certifies instructional quality. Multi-Object provider auto-selection and JavaScript mathematical extraction remain pending. See [integration details](Integration/Source%20Intake%20and%20Render%20Evidence.md).

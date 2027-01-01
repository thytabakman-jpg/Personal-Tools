# Personal Tools operations

Current execution and release procedures. [Root task router](../README.md).

## Cost-first execution default

Prefer the least expensive adequate result. Use existing evidence first. For scoped, independent read-only jobs use the local ICC entry point below before considering external reasoning. Stop when the requested outcome is adequate, the next step needs interpretation beyond the local tools, or execution reaches a limit. Never automatically retry, raise the budget, route to a model or use paid compute. When GitHub Actions execution is authorized, inspect the actual workflow's `runs-on` selector and current billing eligibility before choosing an eligible runner. A public repository or hosted-runner label alone is not proof of zero cost. Respect task-specific restrictions against hosted minutes. Do not launch a runner without checking the actual workflow selector, triggers, trust boundary, cost and authorization. For scoped tests without browser control, use the [independent connector validation routes](../.github/validation-requests/README.md). Return a compact limitation and request explicit task-specific authorization before additional ChatGPT reasoning or paid work. Keep safety, evidence, privacy and accuracy constraints intact. Leave unsupported conclusions open.

From a clean Personal-Tools repository checkout with original LF bytes, run `python -I -B ICC/icc.py /private/NewResults < /private/Jobs.json` using a new private destination outside the checkout. Use the same jobs format as [`Private Batch v1.py`](../Private%20Batch%20v1.py). The CLI accepts at most 100 entries and 65,536 serialized job characters, collapses identical calls within the request and limits its local worker to 60 seconds. Use only for independent deterministic calls. A zero exit means the local pass ended. Inspect states for unresolved results. Detailed evidence remains in the private directory. STOP ends the pass even on success.

This entry point requires the repository worker and its pinned sources. The standalone worker, explicit callback APIs and GitHub workflows are separate routes. The default governs route selection and cannot enforce platform billing or other callers. Full grounded ICC still requires independent review and verified evidence.


**Routine execution is separate from tool development.** Answer ordinary information requests directly. For a relevant native operation, verify the pinned package once per unchanged isolated copy using compact verification; reuse that copy, and discover only the relevant module when orientation is needed. Do not run Personal Tools regression suites, benchmarks, whole-repository audits, package rebuilds or full learning-index dumps during routine use. Retain those for deliberate development, diagnosis and release qualification. Project outcome tests and explicitly requested full ICC remain available. See [economical execution and delivery](../Documentation/Integration/README%20GitHub%20Integration.md#economical-execution-and-delivery).

## Private mixed batches

Prefer local processing for private or already-local inputs. From a clean [verified source checkout](https://github.com/thytabakman-jpg/Personal-Tools/tree/6d0ae9f7ac8efed06a10c93502549fc1d4ccbd0d) with original LF line endings, run `python -I -B "Private Batch v1.py" "/private/New Results" < "/private/Jobs v1.json"` in a shell with input redirection. Use a new directory outside the repository in a private location. This uses the same jobs format and pins as public mixed batches. Keep the compact report, receipts and input private. No service, model or network is required. The standalone script needs the checkout, including [`Batch Execution v1.1.py`](../Batch%20Execution%20v1.1.py). Never run untrusted Python from job input.

These are scoped operations. PD groups supplied cases by equality. Goal checks declared coverage. Verify aggregates supplied witnesses. They do not supply semantic reviews, full ICC, or a local AI service. Check skipped work and error counts and inspect receipts when the index omits relevant details.

## Public mixed batches

Use the same owner-only public workflow and request file described below. Choose either the document format or a single `jobs` array of 1 to 100 pairs, each containing an operation name and a JSON argument object. Limit the serialized request to 64 KiB. Example: `{"jobs":[["pedagogy.contrast",{"a":[0,0,0],"b":[1,1,1]}]]}`. Never commit private inputs. All reports, logs and receipts here are public.

Supported operations include `architect.cycles`, `currentness.assess`, `integrity.reopen`, `pedagogy.hues`, `pedagogy.contrast`, `project_manager.frontier`, `prose.assess`, `prose.voice`, `question.decision`, `raise_the_ceiling.dominates`, `raise_the_ceiling.compare`, `repair.patch`, `transfer.assess`, `consolidate.units`, `goal.coverage`, `knowledge_web_explorer.audit`, `multiobject.hierarchy`, `name.select`, `observe.sample`, `pd.partition`, `plan.readiness`, `reconcile.assertions`, `requirements.recover`, `root_cause.recurrence`, `search.corpus`, `show_me_the_math.closure`, `solve.candidates`, `verify.witnesses`. See [all 28 tested argument examples](https://github.com/thytabakman-jpg/Personal-Tools/blob/b02c874f6bbbffab13be00c7acda473ca12d4643/Public%20Batch%20v1.json). Each mixed run checks module hashes before importing. The report includes a bounded preview of up to six results without status. Use receipts for exact evidence. A successful run confirms execution only. Preserve grounded ICC review for questions of meaning, quality and completion.

## Public document execution

For an explicitly requested public repository run, [Public Batch v1.json](../Public%20Batch%20v1.json) selects an existing public document, a one-based starting paragraph and 1 to 50 paragraphs. The owner can update just that file on main or manually rerun the [workflow](../.github/workflows/Public%20Batch%20v1.yml) on main. Only [`README.md`](../README.md), [GitHub Integration README](../Documentation/Integration/README%20GitHub%20Integration.md) and [ICC Specification](../ICC/ICC%20Specification.md) are eligible. Keep all private data out of this route, including commit messages. Check public visibility and free standard runner availability before invoking.

Look up the push run by commit SHA. Read the compact JSON line in the verified batch step or the public-report artifact first. Retrieve public-receipts only for evidence and verify its JSON file against the reported SHA-256. Artifact retention is set to one day. The workflow pins four Python files by digest, executes Prose and voice diagnostics, and leaves semantic review open. Requalify changed code before updating pins. For private work use the isolated local route below.

## Private batch execution

For repeated read-only work on an already local data set, use [Batch Execution v1.1.py](../Batch%20Execution%20v1.1.py) outside the extracted Personal Tools v1.64 directory. This adapter pins that release only. Use a clean trusted extraction, without bytecode caches. From its root run once per batch, substituting actual absolute paths:

```sh
python -I -B "/adapter/Batch Execution v1.1.py" prose "/private/Receipts v1.json" < "/private/Jobs v1.json"
python -I -B "/adapter/Batch Execution v1.1.py" detail "/private/Receipts v1.json" DIGEST 3 17
```

For an authorized local prose diagnostic, prefer profile `document` with plain text on stdin (1 to 50 blank-line-separated paragraphs). It runs Prose and voice diagnostics locally. It cannot establish meaning or truth. For conditional work use `auto` with a JSON array of tasks, for example `[{"prose":{"text":"Example","forbidden":["placeholder"]}}]`. Violations route to repair review before voice analysis. Two more task forms use native argument objects:

* `decision` (Question.decision_footprint arguments) plus `questions` (candidate list). Supply relevant questions only. An invariant full model skips ranking. A material difference triggers ranking. Missing evidence, pending candidates and ties remain visible for review.
* `comparison` (Raise the Ceiling run_raise_the_ceiling arguments with string frame, explicit continuation_admission and protections) plus `checks` (map of candidate IDs to [profile, arguments]). Only a unique admissible frontier with no unresolved candidates triggers its supplied local check. A check never authorizes applying the candidate.

Inspect action counts and exact receipts by task number in the purpose field. At the 100-call ceiling an unfinished task counts as skipped. Keep the origina
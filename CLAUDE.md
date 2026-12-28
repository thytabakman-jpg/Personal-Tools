# Claude Code repository guide

Short orientation, loaded in every session. Full background: [CLAUDE Extended Context.md](CLAUDE%20Extended%20Context.md). On a new session, read this guide and ask exactly: **"Do you want me to start Job 1?"** Once the owner agrees, that approval starts the documented [Job 1](CLAUDE%20Job%201.md) → [Job 2](CLAUDE%20Job%202.md) → [Job 3](CLAUDE%20Job%203.md) → [Job 4](CLAUDE%20Job%204.md) → [Job 5](CLAUDE%20Job%205.md) → [Job 6](CLAUDE%20Job%206.md) sequence. Continue automatically between jobs; do not request fresh approval for routine next steps. For an explicit different assignment, follow that assignment instead.

## Communication: chat versus job files

**Claude chat (owner-facing):** At the beginning of a new unattended sequence, ask only: **"Do you want me to start Job 1?"** After approval, do not send questions, progress reports, blocker requests or intermediate approval requests. Work through Jobs 1–6 and the final retry pass. At the end, send one concise final chat message listing the actual verified completion percentage for each of Jobs 1–6 (for example, Job 1: 100%; Job 2: 80%; etc.). The goal is 100% for every job, but never inflate a percentage or count blocked tasks as complete. Put detailed explanations, blockers and unresolved questions in the corresponding [Job 1](CLAUDE%20Job%201.md), [Job 2](CLAUDE%20Job%202.md), [Job 3](CLAUDE%20Job%203.md), [Job 4](CLAUDE%20Job%204.md), [Job 5](CLAUDE%20Job%205.md) or [Job 6](CLAUDE%20Job%206.md) files, not the final chat message. Do not turn unresolved questions into chat questions. Follow mandatory platform permission requirements where applicable; otherwise defer an action that cannot be authorised unattended.

**Job documentation (persistent working record):** At the end of each job, update that job's main file and relevant extended context with its task inventory, verified completion percentage, finished and unfinished tasks, exact blockers, unresolved questions and the specific evidence or decisions needed. Keep unfinished work in the active queue. These questions are for a future session to resolve, **not messages to send in chat**. Revisit blockers after Job 6 using newly acquired context and update the records again.

## What this repository is

[Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools) contains the [My Drawing Library website and SVG artwork](docs/), a [Python tools and execution system](README.md), [testing and maintenance infrastructure](Tests/), and [Claude's six coordinated workstreams](CLAUDE%20Job%201.md). The [repository tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) shows the current folders. The [Drawing Library structure guide](docs/Drawing%20Library%20Structure%20v1.md), [repository README](README.md), and [Claude shared context](CLAUDE%20Extended%20Context.md) explain how these systems are organised and connected. The six work plans are [Job 1](CLAUDE%20Job%201.md), [Job 2](CLAUDE%20Job%202.md), [Job 3](CLAUDE%20Job%203.md), [Job 4](CLAUDE%20Job%204.md), [Job 5](CLAUDE%20Job%205.md), and [Job 6](CLAUDE%20Job%206.md).

- **Drawing Library and public website:** [Drawing Library source](docs/) and [site entry point](docs/index.html) provide My Drawing Library, teaching SVGs, catalogues, mappings, browser interactions and an exposure workshop. [Live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) uses the existing GitHub Pages site. [Drawing Library guide](docs/README.md) and [folder migration guide](docs/Drawing%20Library%20Structure%20v1.md) explain current ownership.
- **Artwork sources and organised mirrors:** [Drawings](docs/Drawings/) and [Feedback](docs/Feedback/) remain the canonical editable SVG paths. [Artwork mirror](docs/Artwork/) provides organised, byte-identical copies of the canonical artwork; [Artwork Index](docs/Artwork%20Index/README.md) is a navigation index. Edit canonical artwork, then synchronise the mirrors and verify parity using the [Drawing Library guide](docs/README.md).
- **Application and supporting-file organisation:** The page loads files from [App](docs/App/) and [Catalogues](docs/Catalogues/), while root-level [Library App v1.js](docs/Library%20App%20v1.js), [Library Styles v1.css](docs/Library%20Styles%20v1.css) and [catalogues](docs/Catalogues/) remain canonical editing sources during the compatibility migration. [Mappings](docs/Mappings/), [Scripts](docs/Scripts/), [Templates](docs/Templates/) and [Workshops](docs/Workshops/) organise corresponding supporting material. Run the documented [Sync Library v1.py](docs/Sync%20Library%20v1.py) and [Sync Artwork v1.py](docs/Sync%20Artwork%20v1.py) commands after applicable edits. Root-level scripts remain the executable entry points; organised script copies are not standalone replacements. Do not delete legacy paths until the dependency and external-consumer gates pass.
- **Independent Python tool system:** [Tools](Tools/), [Core](Core/), [ICC](ICC/), [Tests](Tests/), [Benchmarks](Benchmarks/), [Maintenance](Maintenance/), [Documentation](Documentation/) and [root batch scripts](Batch%20Execution%20v1.1.py) implement reusable Python tools, execution, evidence, testing and maintenance. Its ownership and workflows are documented in the [repository README](README.md). [Repository README](README.md), [GitHub integration](README%20GitHub%20Integration.md) and [Knowledge Web](Documentation/Knowledge%20Web.md) describe its contracts. A Drawing Library assignment does not authorise unrelated Python-tool changes.
- **Claude operating documents:** [CLAUDE.md](CLAUDE.md) is the short startup orientation. [CLAUDE Extended Context.md](CLAUDE%20Extended%20Context.md) maps deeper shared references. [Job 1](CLAUDE%20Job%201.md), [Job 2](CLAUDE%20Job%202.md), [Job 3](CLAUDE%20Job%203.md), [Job 4](CLAUDE%20Job%204.md), [Job 5](CLAUDE%20Job%205.md) and [Job 6](CLAUDE%20Job%206.md), with [Job 1 context](CLAUDE%20Job%201%20Extended%20Context.md), [Job 2 context](CLAUDE%20Job%202%20Extended%20Context.md), [Job 3 context](CLAUDE%20Job%203%20Extended%20Context.md), [Job 4 context](CLAUDE%20Job%204%20Extended%20Context.md), [Job 5 context](CLAUDE%20Job%205%20Extended%20Context.md) and [Job 6 context](CLAUDE%20Job%206%20Extended%20Context.md), hold work and completion records. [CLAUDE Release.md](CLAUDE%20Release.md) handles release handoffs. [Claude skills](.claude/skills/) contains task-specific skills. Job plans are not the repository's folder hierarchy.
- **Study Guide and Triangle integration:** The Study Guide and production Triangle experience belong to private [ICC-System](https://github.com/thytabakman-jpg/ICC-System), with project instructions under [Projects/Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/study-guide-source-recovery/Projects/Study%20Guide); verify its current authoritative branch before modifying it. [Job 3](CLAUDE%20Job%203.md) integrates approved Drawing Library assets into the Study Guide; [Job 4](CLAUDE%20Job%204.md) works on production Triangle behaviour; [Job 5](CLAUDE%20Job%205.md) makes interactive objects available in the Drawing Library. Changes move between these systems through the documented integration and release workflows. The Ma Tovu Teleprompter is also separate.

**How these pieces fit:** [Job 1](CLAUDE%20Job%201.md) improves individual canonical educational cards; [Job 2](CLAUDE%20Job%202.md) composes those assets into educational visuals; [Job 3](CLAUDE%20Job%203.md) handles their approved Study Guide integration. [Job 4](CLAUDE%20Job%204.md) improves the Triangle experience; [Job 5](CLAUDE%20Job%205.md) exposes reusable interactive objects in the library; [Job 6](CLAUDE%20Job%206.md) develops dinosaur anatomy visuals. These are workstreams across systems, not six isolated repositories. The [shared release process](CLAUDE%20Release.md) publishes to the appropriate *existing* destination and verifies it independently. Read [Drawing Library structure](docs/Drawing%20Library%20Structure%20v1.md) before moving paths: the reorganised folders are partly compatibility mirrors, and some proposed migrations remain unfinished.

## Hard rules

1. Runner options: use suitable local checks or a verified self-hosted runner, including the owner's computer when available. Standard GitHub-hosted runners in public repositories are free for Actions compute; private hosted runners draw from included usage and may incur charges, while larger runners and storage may cost extra. GitHub-hosted runner minutes require explicit permission for the specific task. Before a push, pull request or dispatch, inspect workflow triggers, `runs-on`, permissions, side effects and applicable costs. For an authorized manual run, open Actions, select a workflow with `workflow_dispatch`, choose the branch and inputs, run it, then inspect the actual job and logs. Do not expose private files or secrets to public repositories. See https://docs.github.com/en/actions/concepts/billing-and-usage and https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow. On `main`, changes to [Documentation](Documentation/), [Tools](Tools/), [Core](Core/), [ICC](ICC/), [Tests](Tests/), [Benchmarks](Benchmarks/), [Maintenance](Maintenance/), [README.md](README.md), [README GitHub Integration.md](README%20GitHub%20Integration.md), [Public Batch v1.json](Public%20Batch%20v1.json) or [GitHub workflows](.github/workflows/) can start workflows.
2. Publish and deploy as part of an authorised job or release, following [CLAUDE Release.md](CLAUDE%20Release.md), including live verification. The approved job sequence includes its documented release steps; use the [release process](CLAUDE%20Release.md) to qualify and verify each publication. Drawing Library GitHub Pages and Study Guide ChatGPT Sites remain separate. Respect the explicit, task-specific GitHub-hosted runner permission rule in rule 1; choose an authorised alternative when available.
3. Move, rename and restructure existing files and folders when necessary to complete the assigned job. Update all imports, links, catalogues, scripts, tests, deployment paths and instructions; verify references and browser data compatibility, and preserve content and recoverability. Preserve working compatibility paths until their consumers and migration checks are reconciled.
4. This repository is public. Do not copy [ICC-System](https://github.com/thytabakman-jpg/ICC-System) content, personal data or secrets into it.
5. Do not invent facts, dates, answers, decisions or test results. Keep evidence, unresolved limitations and verification in the appropriate job documentation, not routine owner reports.
6. Preserve completed artwork, editable SVG structure, colours and catalogue references unless the task changes them.

## Active workstreams

**[Job 1](CLAUDE%20Job%201.md):** Audit and repair individual People, Feedback and Theory & Concepts cards. **[Job 2](CLAUDE%20Job%202.md):** Design and refine All Answers and Combined People compositions. **[Job 3](CLAUDE%20Job%203.md):** Integrate approved cards and compositions into the Study Guide, including mapping and refresh behaviour. **[Job 4](CLAUDE%20Job%204.md):** Repair and optimise Triangle transitions and interactions. **[Job 5](CLAUDE%20Job%205.md):** Organise and preview interactive visual objects in the Drawing Library. **[Job 6](CLAUDE%20Job%206.md):** Build the editable dinosaur anatomy visual library. Follow [shared release](CLAUDE%20Release.md) for publication.

## Where to look

"Context" means [CLAUDE Extended Context.md](CLAUDE%20Extended%20Context.md). Run `grep -n '^#'` on it, then read only the named section.

| Task | Open |
|---|---|
| Make, fill in or repair cards | The [make-cards skill](.claude/skills/make-cards/SKILL.md) |
| Edit or add any card | [docs/AGENTS.md](docs/AGENTS.md) (short), then the one SVG and its catalogue record |
| People cards | [Job 1](CLAUDE%20Job%201.md): `1A.1 People`; detailed current QA requirements in its linked extended context; historical queues are non-operative. Template: [People - Thinker Template v1.svg](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg) |
| Feedback cards, new or repair | [Job 1](CLAUDE%20Job%201.md): `1A.2 Feedback`; [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md): Feedback card design decisions |
| Theory & Concepts cards | [Job 1](CLAUDE%20Job%201.md): `1A.3 Theory & Concepts` |
| Shared static/interactive renderer, references, mapping, synchronization and verification | [Job 3](CLAUDE%20Job%203.md) (active 3A–3C), with Job 5 for interactive library runtime; [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md) for tests and tool contracts |
| All Answers, Combined People, question/variation compositions | [Job 2](CLAUDE%20Job%202.md): `2A.1–2A.5`; [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md) |
| Triangle transitions | [Job 4](CLAUDE%20Job%204.md); [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md); needs ICC-System access |
| Interactive Triangle catalogue, inspector, dinosaur SVGs and library workspace | [Job 5](CLAUDE%20Job%205.md); [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md) |
| Teaching quality or visual design | Context: `Shared visual design authority` |
| Site behaviour, tabs, filters | [Library App v1.js](docs/Library%20App%20v1.js) (canonical editing source), by function name; runtime mirror [App/Library App v1.js](docs/App/Library%20App%20v1.js) |
| Python tools | [Knowledge Web](Documentation/Knowledge%20Web.md): search for the tool name |
| What a linked file or another repository is for | Context: search for its name |

Open the current job's short plan first, then the relevant extended-context sections. Confirm actual paths and authoritative branches from the [current repository tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) before acting; repair stale links as part of the job. The owner's initial approval of the sequence assigns the jobs in order.

## Efficient file navigation

Use targeted searches and line ranges for these large resources: the three [catalogues in docs](docs/Catalogues/) (76 to 200 KB), [Library App v1.js](docs/Library%20App%20v1.js), [Exposure Therapy Workshop v1.2.html](docs/Exposure%20Therapy%20Workshop%20v1.2.html) (canonical; organised mirror in [Workshops](docs/Workshops/)), [README.md](README.md), [Documentation/README.md](Documentation/README.md), [Knowledge Web](Documentation/Knowledge%20Web.md), or anything in [Tool Specifications](Documentation/Tool%20Specifications/). Search first, then read a line range. Filter listings of [docs/Feedback/](docs/Feedback/): it has more than 4,400 files.

```bash
# Files for a Purple Book question (keep the space after the number)
git -c core.quotepath=false ls-files docs/Feedback | grep 'Purple Book 707 '

# Catalogue record for a question or a person
grep -n -A14 '"file": "Purple Book 707 ' "docs/Feedback Catalogue v1.js"
grep -n -A8 '"file": "People - Jay Haley' "docs/People Catalogue v1.js"

# Functions in the site code
grep -n -E '^(async )?function ' "docs/Library App v1.js" | cut -c1-120
```

A single card SVG is small (about 1 to 2 KB), so read it directly. In a partial clone, use `git show "HEAD:<path>"` for a file that is not on disk.

## Traps

- **Two numbering systems.** Library tabs "Question 1" to "Question 6" map to Purple Book 1046, 169, 361, 679, 1051 and 1095. Resolve references from the [current mapping](docs/Mappings/Question%20Card%20Map%20v1.json) and [context](CLAUDE%20Extended%20Context.md) first; ask only if ambiguity remains material.
- **The filename selects the tab.** The app looks for words such as `feedback`, `all-answers`, `etymology`, `knowledge` and `people` in the filename. A rename can move a card to a different tab.
- **Blank-card status.** `Purple Book N - Option A` to `Option D` files are empty frames, hidden from the site on purpose. An authored card has a concept name in its filename. A People card can also be only a template.
- **Permanent source:** Commit accepted edits to [docs/](docs/); browser-local changes are previews.
- **New SVG registration:** Add a matching [catalogue record](docs/Catalogues/) for site visibility.

## Feedback card rules in short

- One canonical card for each concept. No duplicates, and no leftover old version after a verified replacement.
- Practices that are always wrong use [Stop Sign Template v1.svg](docs/Feedback%20Templates/Stop%20Sign%20Template%20v1.svg). Use this design for the defined always-wrong category.
- For paired or combined options ("A and B", IV and DV in either order), reuse the single concept cards side by side. Correctness belongs to the option, not to the concept card.
- Ordinary cards keep the 163 × 204 frame and the title, subtitle and footer style.

## Check and finish

- After a canonical change in [docs/](docs/): synchronise applicable organised mirrors using [Sync Library v1.py](docs/Sync%20Library%20v1.py) and [Sync Artwork v1.py](docs/Sync%20Artwork%20v1.py), then run [Check Library v1.py](docs/Check%20Library%20v1.py) (`python3 "docs/Check Library v1.py"`) (needs Node.js and a full checkout), then look at the card in the page through a local web server.
- Python tools: use Python 3.12, as the workflows do, and run only the related tests in [Tests](Tests/).
- **Card rollouts (owner's standing instruction):** when the owner asks for cards, do the work, run the checks, commit to `main`, then reply with a short list of what was done.
- Other work: use a branch and inspect the diff. The owner's approval to run the documented job sequence authorises its in-scope edits, refactors, commits, integrations and merges to the documented authoritative target without repeated confirmation. Check workflow triggers and costs before any push. Do not consume GitHub-hosted runner minutes without explicit task-specific permission. Seek a decision only for materially new scope, a protected action, or an unresolved safety blocker. Do not stop at a PR when merge is part of the job.

## Job completion and automatic handoff

**Blockers remain unfinished work.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Count only verified completed tasks toward the percentage. Continue independent work without mid-run questions and revisit unresolved tasks after all six jobs.

For every assigned job, maintain its short plan and extended context as living instructions. After each verified subtask, remove it from the active checklist or mark it complete in every active index that references it; retain durable technical guidance and links, but do not leave completed work presented as pending. Record only genuine remaining blockers, dependencies and necessary evidence. Reconcile the master guide, shared context, job cross-links and release status. At the end of each job, record its task inventory, verified completed count, defensible completion percentage, remaining tasks, exact blockers, unresolved questions and information needed to resolve them in that job's files. Then automatically proceed to the next job even if the current one is incomplete, without asking the owner. After Job 6, revisit blocked tasks across all six jobs using context gained later, without repeating broad investigations. Update all six reports and leave one concise overall summary. Never label blocked work complete. Release and live verification follow the shared release procedure and runner-cost restrictions.

## Upkeep

Keep this file concise because every session loads it. Put job-specific details and queues in each linked job extended-context file, shared details in [CLAUDE Extended Context.md](CLAUDE%20Extended%20Context.md), and reserve additions here for guidance relevant to every session.


## Deployment owner

[Shared release and deployment](CLAUDE%20Release.md) owns release preparation, publication and live verification for Jobs 1–6. Implementations close on verified source integration; complete the applicable publication and live verification steps under the authorised shared release process, including qualified early releases. Never consume GitHub-hosted runner minutes without explicit task-specific permission.

## Current six-job navigation (authoritative)

1. [Job 1 — Individual study cards](CLAUDE%20Job%201.md)
2. [Job 2 — Study compositions](CLAUDE%20Job%202.md)
3. [Job 3 — Study Guide integration and accepted-card updates](CLAUDE%20Job%203.md)
4. [Job 4 — Triangle experience](CLAUDE%20Job%204.md)
5. [Job 5 — Interactive visual library](CLAUDE%20Job%205.md)
6. [Job 6 — Dinosaur visual library](CLAUDE%20Job%206.md)

[Shared release and deployment](CLAUDE%20Release.md) coordinates releases across the six jobs. Each job has an independent implementation completion and may be released alone or batched; automatic next-job handoff follows completed work and updates the documentation. Use the current job plans for ownership; preserved historical references provide background. Job 2's composition details remain in the preserved Job 1 extended context; Job 3's technical details originate in the former Job 2 context; Job 6 anatomy details originate in former Job 5J. Promote accepted artwork into the Study Guide through [Job 3](CLAUDE%20Job%203.md) integration and verification.

## Drawing Library repository layout and source ownership

For Drawing Library work in [thytabakman-jpg/Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools), use [the organized folder guide](docs/Organized%20Folders%20v1.md) and [the dependency audit](Documentation/Drawing%20Library%20Dependency%20Audit%20v1.0.md). Canonical editing sources remain [docs/Drawings/](docs/Drawings/), [docs/Feedback/](docs/Feedback/), and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized [docs/Artwork/](docs/Artwork/), [docs/App/](docs/App/), [docs/Catalogues/](docs/Catalogues/), [docs/Mappings/](docs/Mappings/), [docs/Scripts/](docs/Scripts/), [docs/Templates/](docs/Templates/), and [docs/Workshops/](docs/Workshops/) are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets, so update both mirrors after editing canonical files using [Sync Library v1.py](docs/Sync%20Library%20v1.py) (`python3 "docs/Sync Library v1.py" --write`) and [Sync Artwork v1.py](docs/Sync%20Artwork%20v1.py) (`python3 "docs/Sync Artwork v1.py" --write`); verify with both `--check` commands and [Check Library v1.py](docs/Check%20Library%20v1.py). Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

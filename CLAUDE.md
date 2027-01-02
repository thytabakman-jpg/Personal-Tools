# Claude Code repository guide

**For agents entering through this document:**

## Role and Scope


### What this repository is

[Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools) owns [My Drawing Library](docs/), its educational artwork, [standalone Triangles](Applications/Triangles/README.md), [Triangle Gallery](Applications/Triangle%20Gallery/README.md), and the [Python tools system](README.md). The [Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) and [Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) publish through GitHub Pages. ICC-System owns the separate [Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide), including private compatibility inputs and deployment; reviewed public-safe Study Guide modules have their own [source boundary](Applications/Study%20Guide/README.md).

### Claude's overall assignment

Claude's primary work is to **develop, improve and maintain My Drawing Library and its integration with the Study Guide**. That includes creating and repairing educational cards, composing visuals, maintaining interactive displays and Triangle behaviour, keeping source files and catalogues consistent, integrating approved work across the two repositories, and verifying releases to the existing websites. The six [job plans](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md) divide this work into specific assignments; [CLAUDE Release.md](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) coordinates publication. Other repository systems are available for their documented purposes and are worked on when the assignment calls for them.

## Starting Point


### Fast task router (read this first)

| Request | Direct authority | Implementation and evidence |
| --- | --- | --- |
| Public 3D terminal glyph, camera, animation | [Triangles README](Applications/Triangles/README.md), [terminal semantics](Applications/Triangles/Documentation/Terminal%20Object%20Audit.md) | [native camera and projection](Applications/Triangles/src/components/runtime/geometry.js), [terminal artwork and dispatch](Applications/Triangles/src/components/runtime/terminal-objects.js) |
| Public Gallery rendering or controls | [Gallery README](Applications/Triangle%20Gallery/README.md) | [shared native transport](Applications/Triangles/src/component-gallery-adapter.js), [Gallery build](Applications/Triangle%20Gallery/Build%20Triangle%20Gallery.py) |
| Drawing Library artwork and site | [Library Knowledge Web](docs/Drawing%20Library%20Knowledge%20Web%20v1.md) | [Library README](docs/README.md) |
| Private Study Guide or its live deployment | [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [private deployment guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) |
| Cross-application migration or authority | [Visual Sites Living Plan](Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md) | [repository Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md) |

The sections below contain detailed job-specific and historical guidance. Select the task route above before interpreting older job plans as current source ownership. Follow linked implementation rather than treating this document as a second technical specification.

**Current publishing contract:** GitHub Pages uses the `Publish Drawing Library` GitHub Actions workflow. Git tracks only canonical SVGs, support originals, navigation indexes and entry-point guides. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` compatibility files are generated into an isolated site directory by `python3 "docs/Build Library Site.py" --output <new-directory>`. The public Pages URLs are preserved; generated copies are no longer Git editing locations. Run [Prepare Library v1.py](docs/Prepare%20Library%20v1.py) `--write` and `--check` on canonical source; commit only canonical edits and updated browse indexes.

**Runner routing for the public Triangles/Gallery release:** The [release recovery owner](Applications/Triangles/Documentation/Release%20and%20Verification.md#execution-recovery-when-a-release-stalls) and [active qualification workflow](.github/workflows/build-triangles-on-change.yml) govern this specific job. Standard hosted Windows on this public repository is an authorised free route; a self-hosted label is not a universal cost-control rule and must not be substituted without confirming a matching online runner and equivalent qualification. Never apply private-repository runner restrictions to this public release.\n\n**Computing authorization:** For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. References: [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners), [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners). Complete assigned source edits, integration into `main`, deployment and verification without repeated merge permission requests.

**Related system entry points:** [ICC-System Claude guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/CLAUDE.md) · [ICC-System Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/main/Knowledge%20Web.md) · [Study Guide source guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) · [Study Guide deployment guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). These are navigation links only: ICC-System owns private Study Guide source and deployment; Personal-Tools owns canonical Drawing Library artwork and public standalone Triangles. Only approved Library artwork is integrated into the Study Guide, not the entire Library.

**Public Triangles function route:** [cameraVector() → project()](Applications/Triangles/src/components/runtime/geometry.js) → [reviewedTerminalGlyph()](Applications/Triangles/src/components/runtime/terminal-objects.js) · [terminal dispatch](Applications/Triangles/src/components/runtime/terminal-objects.js) · [Gallery camera forwarding](Applications/Triangles/src/component-gallery-adapter.js) · [terminal semantics](Applications/Triangles/Documentation/Terminal%20Object%20Audit.md). These links are the current source path, not a separate renderer.

**Standalone Triangles direct route:** [Terminal object semantics and 3D projection](Applications/Triangles/Documentation/Terminal%20Object%20Audit.md) · [native geometry and camera implementation](Applications/Triangles/src/components/runtime/geometry.js) · [Gallery presentation owner](Applications/Triangle%20Gallery/README.md). Use the [canonical Personal-Tools source and release procedure](Applications/Triangles/README.md#start-here-change--live-website). Publish reviewed generated artifacts under `docs/Triangles/` through the existing Pages workflow. Keep the private Study Guide and its compatibility sources unchanged.

For remaining migration work follow the [Visual Sites Architecture Living Plan](Infrastructure/Visual%20Operations/Visual%20Sites%20Architecture%20Living%20Plan.md).

**Drawing Library Knowledge Web:** [Task, authority and dependency index](docs/Drawing%20Library%20Knowledge%20Web%20v1.md) routes work from any starting location to its canonical source and verification evidence.

**Wrong entry point?** If you arrived from a deep Drawing Library folder, mirror, old job document or live page, first follow [Drawing Library wrong-entry recovery](docs/AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing). Identify repository, current job, canonical source, revision and verification surface before editing. Do not assume the current folder is authoritative.

Short orientation, loaded in every session. Full background: [CLAUDE Extended Context.md](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md). On a new session, follow the owner’s explicit assignment first. Only when the owner requests the full unattended six-job sequence without specifying a starting point, ask: **"Do you want me to start Job 1?"** Once the owner agrees, that approval starts the documented [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md) → [Job 2](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md) → [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) → [Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md) → [Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md) → [Job 6](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md) sequence. Continue automatically between jobs; do not request fresh approval for routine next steps. For an explicit different assignment, follow that assignment instead.

**Job 4 execution:** [29-task Triangle checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md#start-here) · [transition/element/performance evidence](docs/Job%204%20Evidence%20v1.md) · [extended choreography](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%204%20Extended%20Context.md). Historical sampled transitions and transferred tasks require current verification; original 4F remains performance. Release publication is separate.

**Job 5 execution:** [eleven-task Library/inspector checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md#active-checklist) · [source-linked evidence](docs/Job%205%20Evidence%20v1.md) · [technical context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md). Job 4 owns production Triangle choreography; Job 5 owns Library adapter/previews/inspector; shared release owns publication.

**Job 6 execution:** [eight-task dinosaur anatomy checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md#active-checklist) · [scientific/editability evidence](docs/Job%206%20Evidence%20v1.md) · [extended anatomy context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%206%20Extended%20Context.md). Historical 5J and original 6A details remain references; shared release owns publication.

## Ownership and Authority


### Instruction priority and document roles

**Task-first path:** identify the task in the table below; follow the linked canonical README and exact source symbols; inspect real imports, manifest, tests and consumers; then use the owning release procedure. The [repository root README](README.md) routes ownership, the [Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md) maps dependencies, and [Triangles](Applications/Triangles/README.md), [Gallery](Applications/Triangle%20Gallery/README.md) and [Drawing Library](docs/README.md) own their respective implementation-specific instructions. The remaining sections provide operating conventions and task context; current source evidence and owning release instructions take precedence.


### Deployment owner

[Shared release and deployment](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) owns release preparation, publication and live verification for Jobs 1–6. Implementations close on verified source integration; complete the applicable publication and live verification steps under the authorised shared release process, including qualified early releases. Use an authorized free runner, including a standard GitHub-hosted runner for a public repository or the owner's computer.


### Instruction authority and conflict resolution

For current job scope, use the [job plans](Infrastructure/Visual%20Operations/Claude%20Jobs/README.md) and their [extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/README.md). [Drawing Library instructions](docs/AGENTS.md) and its [README](docs/README.md) own Library editing; the [release guide](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) routes cross-job release work, with the [Triangles release procedure](Applications/Triangles/README.md#start-here-change--live-website) governing the standalone application. The [Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md) provides navigation and the [Reasoning documentation](Reasoning/Documentation/README.md) governs the separate tools. Use the current owner when older passages differ. Inspect workflow triggers and runner costs before writes; follow the user's task-specific computing restrictions.

## Navigation


### Contextual navigation and complete-repair rule

Begin at the [root task router](README.md#start-here-choose-the-canonical-owner). Determine the task's **canonical editing owner** before selecting files: [Drawing Library SVGs and interface](docs/README.md), [Personal-Tools interactive Triangle source](Applications/Triangles/), or [Personal Tools Python implementation](Reasoning/Documentation/README.md). Do not infer ownership from the current folder, a generated public mirror, a gallery, or a similarly named file. For a deep or wrong entry point, use [Drawing Library recovery](docs/AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing).

For every actionable reference to a source file, procedure, test, owner, or evidence register, link directly to its canonical file or exact section. Repeated verified links are welcome; duplicated governing rules are not. Validate links and anchors before declaring navigation complete.

**A structural repair is a complete unit of work, not a preparation-only stage.** In the same phase, identify affected consumers, implement the source repair, update imports and generated references, verify relevant behaviour, integrate the work into `main`, publish affected surfaces and check the actual live release. Rewrite affected existing README/AGENTS instructions in place. Do not count an audit, new map, pending PR, source qualification or unverified Pages build as a finished phase. If an actual permission, qualification or publication blocker remains, report it precisely and mark the phase incomplete. Avoid paid or limited computing without task-specific permission.

**Future-proof navigation:** Route by task and source authority first; maintain specific file paths only at the point where they are operationally needed. When later phases consolidate directories, update the affected links and ownership descriptions within those phases. Do not add another master index or permanent compatibility wrapper to compensate for an obsolete layout.


### Claude's navigation guide

**Find the owner, then the instructions, then the verification route.** Begin with the [current repository tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) to locate files. For Drawing Library edits, consult [docs/AGENTS.md](docs/AGENTS.md), [docs/README.md](docs/README.md) and the [folder guide](docs/Organized%20Folders%20v1.md). For shared project relationships, use [CLAUDE Extended Context.md](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md). For assigned work, open the relevant plan and its extended context: [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md) ([context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md)), [Job 2](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md) ([context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md)), [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) ([context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%203%20Extended%20Context.md)), [Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md) ([context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%204%20Extended%20Context.md)), [Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md) ([context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md)) and [Job 6](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md) ([context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%206%20Extended%20Context.md)). Use [Claude skills](.claude/skills/) for task-specific methods and [CLAUDE Release.md](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) for release handoffs and verification.

### Communication: chat versus job files

**Claude chat (owner-facing):** For an owner-requested full unattended sequence without an assigned starting point, ask **"Do you want me to start Job 1?"**; for a specific assignment, begin that assignment without substituting the six-job sequence. After approval, avoid unnecessary intermediate approval requests; preserve mandatory platform permissions and report genuine blockers accurately. Work through Jobs 1–6 and the final retry pass. At the end, send one concise final chat message listing the actual verified completion percentage for each of Jobs 1–6 (for example, Job 1: 100%; Job 2: 80%; etc.). The goal is 100% for every job, but never inflate a percentage or count blocked tasks as complete. Put detailed explanations, blockers and unresolved questions in the corresponding [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md), [Job 2](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md), [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md), [Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md), [Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md) or [Job 6](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md) files, not the final chat message. Do not turn unresolved questions into chat questions. Follow mandatory platform permission requirements where applicable; otherwise defer an action that cannot be authorised unattended.

**Job documentation (persistent working record):** At the end of each job, update that job's main file and relevant extended context with its task inventory, verified completion percentage, finished and unfinished tasks, exact blockers, unresolved questions and the specific evidence or decisions needed. Keep unfinished work in the active queue. These questions are for a future session to resolve, **not messages to send in chat**. Revisit blockers after Job 6 using newly acquired context and update the records again.


### Where to look

**Choose the resource by task, then open the owning file.** For Job 1, [the 19-item checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md#assignment-and-checklist) and [evidence register](docs/Job%201%20Evidence%20v1.md) are the only task/status authorities; old `1A.x` headings in extended context are preserved solely as links to procedures. "Context" means [CLAUDE Extended Context.md](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md). Run `grep -n '^#'` on it, then read only the named section.

| Task | Open |
|---|---|
| Make, fill in or repair cards | The [make-cards skill](.claude/skills/make-cards/SKILL.md) |
| Edit or add any card | [docs/AGENTS.md](docs/AGENTS.md) (short), then the one SVG and its catalogue record |
| People cards | [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md): **1B People (1B.1–1B.5)**; detailed QA in [extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#1a1-people-card-review); the older `1A.1 People` heading is a legacy reference only. Template: [People - Thinker Template v1.svg](docs/Drawings/People%20-%20Thinker%20Template%20v1.svg) |
| Feedback cards, new or repair | [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md): **1C Feedback (1C.1–1C.5)**; [Feedback design decisions](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#feedback-card-design-decisions) |
| Theory & Concepts cards | [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md): **1A Theory & Concepts (1A.1–1A.7)**; [detailed concept QA](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#1a3-theory--concepts-card-review) |
| Shared static/interactive renderer, references, mapping, synchronization and verification | [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) (active 3A–3C), with Job 5 for interactive library runtime; [Job 2 extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md) for tests and tool contracts |
| All Answers, Combined People, question/variation compositions | [Job 2](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md): [Job 2 checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md#assignment-and-checklist) and [evidence](docs/Job%202%20Evidence%20v1.md); [Job 1 extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md) |
| Triangle transitions | [Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md); [Job 4 extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%204%20Extended%20Context.md); needs ICC-System access |
| Interactive Triangle catalogue, inspector and library workspace | [Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md); [Job 5 extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md) |
| Editable dinosaur skeletons, skulls and catalogue | [Job 6](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md); [Job 6 extended context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%206%20Extended%20Context.md); [Job 6 evidence](docs/Job%206%20Evidence%20v1.md) |
| Teaching quality or visual design | Context: `Shared visual design authority` |
| Site behaviour, tabs, filters | [Library App v1.js](docs/Library%20App%20v1.js) (canonical editing source), by function name; generated runtime URL `App/Library App v1.js` |
| Python tools | [Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md): search for the tool name |
| What a linked file or another repository is for | Context: search for its name |

Open the current job's short plan first, then the relevant extended-context sections. Confirm actual paths and authoritative branches from the [current repository tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) before acting; repair stale links as part of the job. The owner's initial approval of the sequence assigns the jobs in order.

### Efficient file navigation

Use targeted searches and line ranges for these large resources: the canonical catalogues directly under [docs](docs/) (76 to 200 KB), [Library App v1.js](docs/Library%20App%20v1.js), [Exposure Therapy Workshop v1.2.html](Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html) (canonical application source; generated public compatibility route under [Workshops](docs/Workshops/)), [README.md](README.md), [Documentation/README.md](Reasoning/Documentation/README.md), [Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md), or anything in [Tool Specifications](Reasoning/Documentation/Tool%20Specifications/). Search first, then read a line range. Filter listings of [docs/Feedback/](docs/Feedback/): it has more than 4,400 files.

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


### Current six-job navigation (authoritative)

1. [Job 1 — Individual study cards](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md)
2. [Job 2 — Study compositions](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md)
3. [Job 3 — Study Guide integration and accepted-card updates](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md)
4. [Job 4 — Triangle experience](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md)
5. [Job 5 — Interactive visual library](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md)
6. [Job 6 — Dinosaur visual library](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md)

[Shared release and deployment](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) coordinates releases across the six jobs. Each job has an independent implementation completion and may be released alone or batched; automatic next-job handoff follows completed work and updates the documentation. Use the current job plans for ownership; preserved historical references provide background. Job 2's composition details remain in the preserved Job 1 extended context; Job 3's technical details originate in the former Job 2 context; Job 6 anatomy details originate in former Job 5J. Promote accepted artwork into the Study Guide through [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) integration and verification.

### Drawing Library repository layout and source ownership

For Drawing Library work in [thytabakman-jpg/Personal-Tools](https://github.com/thytabakman-jpg/Personal-Tools), use [the organized folder guide](docs/Organized%20Folders%20v1.md) and [the current dependency checks](docs/README.md). Canonical editing sources remain [docs/Drawings/](docs/Drawings/), [docs/Feedback/](docs/Feedback/), and original application, catalogue, script, mapping, template and workshop files directly under `docs/`. Organized [docs/Artwork/](docs/Artwork/), [docs/App/](docs/App/), [docs/Catalogues/](docs/Catalogues/), [docs/Mappings/](docs/Mappings/), [docs/Scripts/](docs/Scripts/), [docs/Templates/](docs/Templates/), and [docs/Workshops/](docs/Workshops/) are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets. For the normal edit path, run [Prepare Library v1.py](docs/Prepare%20Library%20v1.py) (`python3 "docs/Prepare Library v1.py" --write` followed by `--check`) to update and verify both mirror families; the separate `docs/Sync Library v1.py`, `docs/Sync Artwork v1.py` and `docs/Check Library v1.py` scripts remain available for targeted diagnosis. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.


### Current navigation quick routes

- **Assigned job:** [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md), [Job 2](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md), [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md), [Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md), [Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md), [Job 6](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md). Each job plan owns its active tasks; extended contexts supply technical reference.
- **Individual cards:** [Card Standards](docs/Card%20Standards%20v1.md), [Job 1 Evidence](docs/Job%201%20Evidence%20v1.md), [make-cards skill](.claude/skills/make-cards/SKILL.md).
- **Compositions:** [Job 2 Evidence](docs/Job%202%20Evidence%20v1.md). **Study Guide integration:** [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) and ICC-System's authoritative branch.
- **Library editing:** [AGENTS](docs/AGENTS.md), [README](docs/README.md), [folder map](docs/Organized%20Folders%20v1.md), [Prepare Library](docs/Prepare%20Library%20v1.py). Edit canonical files, not generated mirrors.
- **Release:** [CLAUDE Release](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) and destination-specific publication instructions. Source integration and live verification are separate.

This section provides navigation only; retain the detailed technical and educational contracts in their owning documents.


### Library dependency reference

See [dependency audit procedure](Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md) and [organized folders](docs/Organized%20Folders%20v1.md). Canonical artwork: `docs/Drawings/` and `docs/Feedback/`; generated public artwork: `docs/Artwork/`. Targeted staging diagnostics: `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py`. Standalone Triangles and Drawing Library use GitHub Pages; Study Guide publication is separate.

## Operating Instructions


### Systems and their relationships

- **Drawing Library:** [docs/](docs/) contains the [website entry point](docs/index.html), [live website](https://thytabakman-jpg.github.io/Personal-Tools/), [SVG drawings](docs/Drawings/), [Feedback cards](docs/Feedback/), [catalogues](docs/Catalogues/), [question mappings](docs/Mappings/), [templates](docs/Templates/) and [workshops](docs/Workshops/). The [Drawing Library README](docs/README.md) explains editing and publishing.
- **Artwork and application organisation:** [Drawings](docs/Drawings/) and [Feedback](docs/Feedback/) are canonical SVG editing locations; [Artwork](docs/Artwork/) is the navigation guide to generated public mirrors, and [Artwork Index](docs/Artwork%20Index/README.md) provides navigation. Canonical root-level [Library App v1.js](docs/Library%20App%20v1.js), [Library Styles v1.css](docs/Library%20Styles%20v1.css) and catalogue sources are the editing authorities. Organised [App](docs/App/) and [Catalogues](docs/Catalogues/) compatibility paths are generated for the published site by the documented build; do not edit generated mirrors as sources. [Scripts](docs/Scripts/), [Mappings](docs/Mappings/), [Templates](docs/Templates/) and [Workshops](docs/Workshops/) provide supporting organisation. Follow [Organized Folders v1](docs/Organized%20Folders%20v1.md) and [Drawing Library Structure v1](docs/Drawing%20Library%20Structure%20v1.md). For current preparation use [Prepare Library v1.py](docs/Prepare%20Library%20v1.py) (`--write` before commit, `--check` for verification); [Sync Library v1.py](docs/Sync%20Library%20v1.py) and [Sync Artwork v1.py](docs/Sync%20Artwork%20v1.py) remain underlying synchronisation utilities.
- **Study Guide and Triangles:** [ICC-System](https://github.com/thytabakman-jpg/ICC-System) owns the [Study Guide project](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide) and its private compatibility Triangle source; Personal-Tools owns the public standalone Triangle experience. [Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) coordinates accepted-card integration, [Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md) covers Triangle behaviour, and [Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md) develops interactive library capabilities. Use the Study Guide project's instructions to confirm its current source branch and release process.
- **Python tools and supporting infrastructure:** [Tools](Reasoning/Tools/), [Core](Reasoning/Core/), [ICC](Reasoning/ICC/), [Tests](Reasoning/Tests/), [Benchmarks](Reasoning/Benchmarks/), [Maintenance](Infrastructure/Maintenance/) and [Documentation](Reasoning/Documentation/) support tool execution, testing and maintenance. See the [repository README](README.md), [GitHub integration guide](Reasoning/Documentation/Integration/README%20GitHub%20Integration.md) and [Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md).

### Execution capability check after navigation

Before changing Drawing Library files, establish whether this session has a complete executable repository checkout or only GitHub connector access. Follow [Drawing Library execution-route recovery](docs/Drawing%20Library%20Knowledge%20Web%20v1.md#execution-route-recovery-after-navigation). Do not stop at a failed local clone without checking independent connected repository access and permitted execution alternatives. Do not substitute connector-only source writes for canonical-to-mirror preparation, rendered checks or live verification. Existing workflows can verify a prepared checkout but do not automatically prepare or repair arbitrary artwork. Preserve the exact computing authorization above.


### Active workstreams

**Use these plans to turn the overall assignment into concrete work.** **[Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md):** Produce and verify individual Theory & Concepts, People and Feedback cards, followed by cross-family Pedagogy and source/Study Guide alignment. **[Job 2](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md):** Build and verify Combined People and All Answers compositions using the [20-task checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md#assignment-and-checklist) and [evidence register](docs/Job%202%20Evidence%20v1.md). **[Job 3](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md):** Integrate approved cards and compositions into the Study Guide, including mapping and refresh behaviour. **[Job 4](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md):** Repair and optimise Triangle transitions and interactions. **[Job 5](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md):** Organise and preview interactive visual objects in the Drawing Library. **[Job 6](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md):** Build the editable dinosaur anatomy visual library. Follow [shared release](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) for publication. Job 3 uses its [3-task acceptance checklist](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md#active-checklist) and [evidence register](docs/Job%203%20Evidence%20v1.md).


### Traps

- **Two numbering systems.** Library tabs "Question 1" to "Question 6" map to Purple Book 1046, 169, 361, 679, 1051 and 1095. Resolve references from the [current mapping](docs/Question%20Card%20Map%20v1.json) and [context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md) first; ask only if ambiguity remains material.
- **The filename selects the tab.** The app looks for words such as `feedback`, `all-answers`, `etymology`, `knowledge` and `people` in the filename. A rename can move a card to a different tab.
- **Blank-card status.** `Purple Book N - Option A` to `Option D` files are empty frames, hidden from the site on purpose. An authored card has a concept name in its filename. A People card can also be only a template.
- **Permanent source:** Commit accepted edits to [docs/](docs/); browser-local changes are previews.
- **New SVG registration:** Edit the matching **canonical root-level catalogue** under `docs/` ([Library Catalogue](docs/Library%20Catalogue%20v1.js), [People Catalogue](docs/People%20Catalogue%20v1.js) or [Feedback Catalogue](docs/Feedback%20Catalogue%20v1.js)); then verify the source and the generated Pages catalogue in the build output.

### Feedback card rules in short

- One canonical card for each concept. No duplicates, and no leftover old version after a verified replacement.
- Practices that are always wrong use [Stop Sign Template v1.svg](docs/Feedback%20Templates/Stop%20Sign%20Template%20v1.svg). Use this design for the defined always-wrong category.
- For paired or combined options ("A and B", IV and DV in either order), reuse the single concept cards side by side. Correctness belongs to the option, not to the concept card.
- Ordinary cards keep the 163 × 204 frame and the title, subtitle and footer style.


### Upkeep

Keep this file concise because every session loads it. Put job-specific details and queues in each linked job extended-context file, shared details in [CLAUDE Extended Context.md](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Extended%20Context.md), and reserve additions here for guidance relevant to every session.

### Continuous documentation maintenance

Keep documentation accurate **as part of the work**, not only at the end of a job. Whenever you discover, diagnose or resolve a problem, or change a source path, workflow, ownership boundary, dependency, test, deployment method or accepted standard, update the relevant authoritative instructions, job checklist, extended context, evidence register and affected cross-links in the same task. Preserve useful existing details and links; correct outdated or contradictory guidance rather than adding a competing set of instructions. Record the actual fix, source revision and verification evidence, and remove obsolete directions only after confirming they are no longer used. A repaired issue is not fully closed until the instructions that would cause it to recur are repaired too. Do not delay independent work for documentation-only blockers; record them and continue under the documented recovery rules.

## Verification and Completion


### Check and finish

**Completion requires source verification and the applicable release evidence.** - After a canonical change in [docs/](docs/): run [Prepare Library v1.py](docs/Prepare%20Library%20v1.py) with `--write` to refresh source indexes and validate, then `--check` before committing; [Sync Library v1.py](docs/Sync%20Library%20v1.py), [Sync Artwork v1.py](docs/Sync%20Artwork%20v1.py) and [Check Library v1.py](docs/Check%20Library%20v1.py) remain available for targeted diagnosis (`python3 "docs/Check Library v1.py"`) (needs Node.js and a full checkout), then look at the card in the page through a local web server.
- Python tools: use Python 3.12, as the workflows do, and run from Reasoning/ and select only related tests in [Tests](Reasoning/Tests/).
- **Card rollouts (owner's standing instruction):** when the owner asks for cards, do the work, run the checks, commit to `main`, then reply with a short list of what was done.
- Other work: use a branch and inspect the diff. The owner's approval to run the documented job sequence authorises its in-scope edits, refactors, commits, integrations and merges to the documented authoritative target without repeated confirmation. Check workflow triggers and costs before any push. Use an authorized free runner, including a standard GitHub-hosted runner for a public repository or the owner's computer. Seek a decision only for materially new scope, a protected action, or an unresolved safety blocker. Do not stop at a PR when merge is part of the job.

### Job completion and automatic handoff

**Blockers remain unfinished work.** Prioritise a justified, reversible path to finishing the task. Defer only when proceeding requires an unsupported consequential assumption or unacceptable risk. A deferred task stays unfinished, reduces the reported completion percentage, and remains in the active job queue with the precise missing decision or evidence. Count only verified completed tasks toward the percentage. Continue independent work without mid-run questions and revisit unresolved tasks after all six jobs.

For every assigned job, maintain its short plan and extended context as living instructions. After each verified subtask, update its owning tracker and supporting evidence; retain durable technical guidance and links, but do not leave completed work presented as pending. **Jobs 1 and 2 are explicit exceptions to removal:** keep all 19 checkboxes in [Job 1](Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md), mark completed boxes `[x]`, and record matching stage/overall status in [Job 1 Evidence](docs/Job%201%20Evidence%20v1.md#completion-register). For Job 2, keep its 20 boxes checked as verified and record matching status in [Job 2 Evidence](docs/Job%202%20Evidence%20v1.md). Do not create a second task checklist. Record only genuine remaining blockers, dependencies and necessary evidence. Reconcile the master guide, shared context, job cross-links and release status. At the end of each job, record its task inventory, verified completed count, defensible completion percentage, remaining tasks, exact blockers, unresolved questions and information needed to resolve them in that job's files. Then automatically proceed to the next job even if the current one is incomplete, without asking the owner. After Job 6, revisit blocked tasks across all six jobs using context gained later, without repeating broad investigations. Update all six reports and leave one concise overall summary. Never label blocked work complete. Release and live verification follow the shared release procedure and runner-cost restrictions.


## Exceptions and Boundaries


### Hard rules

1. Runner options: use suitable local checks or a verified self-hosted runner, including the owner's computer when available. Standard GitHub-hosted runners in public repositories are free for Actions compute; private hosted runners draw from included usage and may incur charges, while larger runners and storage may cost extra. Use an authorized free runner, including a standard GitHub-hosted runner for a public repository or the owner's computer. Before a push, pull request or dispatch, inspect workflow triggers, `runs-on`, permissions, side effects and applicable costs. For an authorized manual run, open Actions, select a workflow with `workflow_dispatch`, choose the branch and inputs, run it, then inspect the actual job and logs. Do not expose private files or secrets to public repositories. See https://docs.github.com/en/actions/concepts/billing-and-usage and https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow. On `main`, changes to [Documentation](Reasoning/Documentation/), [Tools](Reasoning/Tools/), [Core](Reasoning/Core/), [ICC](Reasoning/ICC/), [Tests](Reasoning/Tests/), [Benchmarks](Reasoning/Benchmarks/), [Maintenance](Infrastructure/Maintenance/), [README.md](README.md), [README GitHub Integration.md](Reasoning/Documentation/Integration/README%20GitHub%20Integration.md), [Public Batch v1.json](Infrastructure/Execution/Public%20Batch%20v1.json) or [GitHub workflows](.github/workflows/) can start workflows.
2. Publish and deploy as part of an authorised job or release, following [CLAUDE Release.md](Infrastructure/Visual%20Operations/CLAUDE%20Release.md), including live verification. The approved job sequence includes its documented release steps; use the [release process](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) to qualify and verify each publication. Drawing Library GitHub Pages and Study Guide ChatGPT Sites remain separate. Follow rule 1's authorized free Actions route.
3. Move, rename and restructure existing files and folders when necessary to complete the assigned job. Update all imports, links, catalogues, scripts, tests, deployment paths and instructions; verify references and browser data compatibility, and preserve content and recoverability. Preserve working compatibility paths until their consumers and migration checks are reconciled.
4. This repository is public. Do not copy [ICC-System](https://github.com/thytabakman-jpg/ICC-System) content, personal data or secrets into it.
5. Do not invent facts, dates, answers, decisions or test results. Keep evidence, unresolved limitations and verification in the appropriate job documentation, not routine owner reports.
6. Preserve completed artwork, editable SVG structure, colours and catalogue references unless the task changes them.


### Owner-approved execution decisions (2026-12-28)

These five decisions govern current assigned work across Jobs 1–6, Drawing Library maintenance and release qualification. Apply them together with the owner's current explicit request, binding platform permissions, and the relevant repository's source authority. This is the shared policy; linked documents retain their technical details, design contracts and acceptance criteria.

1. **Instruction precedence:** The current explicit assignment, the current job plan and the newest *approved* applicable standards govern over outdated, contradictory or historical guidance. Resolve conflicts by checking scope, approval status and source authority; do not treat an unapproved proposal or a newer timestamp alone as approval. Preserve relevant older procedures when compatible, and repair obsolete cross-references.
2. **Autonomous recovery:** Diagnose a failed workflow, make the smallest safe in-scope repair, rerun relevant checks, and continue independent work. Do not ask for routine permission to edit, test, commit or integrate an explicitly assigned task. Record exact blockers and do not bypass protected rules or expand into unapproved destructive actions.
3. **Completion evidence:** Automated checks **and** relevant actual rendered or live verification are required when those surfaces are available and part of the task. Record source revision, observed behaviour and any negative-path tests. Source inspection, successful commit, generated mirrors, passed syntax checks and publication are different evidence types. If actual rendering or live readback is unavailable, record that gap and do not claim end-to-end verification. An implementation task can finish independently of a separate release task only under its documented handoff contract.
4. **Unused generated mirrors:** After verifying an unexpected generated mirror is not a canonical source and is unreferenced by catalogues, compositions, application or other consumers, remove it automatically as part of an authorised preparation task. Preserve anything referenced, ambiguous, manually edited or outside the generated mirror area. Report removals and verify the result; never delete canonical source assets merely to resolve mirror drift.
5. **Compute fallback:** Prefer equivalent permitted local execution or the owner's verified self-hosted runner when the preferred workflow is unavailable or prohibited. Verify triggers and `runs-on` before any operation that may start Actions. **Never use paid computing or consume limited computing allowances without explicit task-specific permission.** If no equivalent permitted route exists, defer only the blocked check, record the limitation and continue independent work; never claim an unrun test passed.

For implementation details, follow [Drawing Library instructions](docs/AGENTS.md), [one-command preparation](docs/Prepare%20Library%20v1.py), [card standards](docs/Card%20Standards%20v1.md) and [release authority](Infrastructure/Visual%20Operations/CLAUDE%20Release.md). These decisions do not grant a new website publication approval or override a platform-required approval.

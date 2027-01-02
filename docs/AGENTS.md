# Drawing Library: AI navigation

**For agents entering through this document:**

**Current tool ownership (completed Steps 1–3):** The [application source manifest](../Applications/Drawing%20Library/source-ownership.json) is the machine-readable ownership contract. The [canonical builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) and all ten [canonical maintenance tools](../Applications/Drawing%20Library/tools/) live under `Applications/Drawing Library/`. `docs/*.py` and `docs/Artwork Index/Refresh Index.py` remain compatibility commands for workflows and staging, not editable tool implementations. Original Library runtime, catalogue, mapping, template and SVG files remain in `docs/` until their independent migrations. Follow the current manifest rather than treating old script paths as canonical.

**Current publishing contract:** GitHub Pages uses the `Publish Drawing Library` GitHub Actions workflow. Git tracks only canonical SVGs, support originals, navigation indexes and entry-point guides. [Artwork](Artwork/AGENTS.md), [App](App/AGENTS.md), [Catalogues](Catalogues/AGENTS.md), [Mappings](Mappings/AGENTS.md), [Scripts](Scripts/AGENTS.md), [Templates](Templates/AGENTS.md) and [Workshops](Workshops/AGENTS.md) compatibility files are generated into an isolated site directory by `python3 "docs/Build Library Site.py" --output <new-directory>`. The public Pages URLs are preserved; generated copies are no longer Git editing locations. Run `Prepare Library v1.py --write` and `--check` on source; commit only canonical edits and updated browse indexes.

**Owner-approved execution decisions:** Follow [the five current decisions](../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


**GitHub Actions execution rule:** For public Personal-Tools workflows, default to a suitable standard GitHub-hosted runner with free compute, within the task-specific authorization and repository computing policy in [CLAUDE.md](../CLAUDE.md). Use local checks when practical; use a self-hosted runner only when the user explicitly authorizes it for the task. Verify `runs-on`, triggers, costs and runner availability before execution; never use paid or limited allowances without task-specific permission. Complete assigned source edits, integration into `main`, deployment and verification without repeated merge permission requests.


**Dedicated navigation index:** [Drawing Library Knowledge Web v1](Drawing%20Library%20Knowledge%20Web%20v1.md) maps task owners, canonical sources, typed relationships, consumers, verification evidence and wrong-entry recovery cases. This index does not replace any job plan.

## Ownership and Authority


### Drawing Library repository layout and source ownership

For Drawing Library work in `thytabakman-jpg/Personal-Tools`, use [the organized folder guide](Organized%20Folders%20v1.md) and [the current dependency checks](README.md). Canonical editing sources remain `docs/Drawings/`, `docs/Feedback/`, and original Library app, catalogue, mapping and template files directly under `docs/`; canonical Python development scripts are in `Applications/Drawing Library/tools/`. The Workshop application is owned by `Applications/Exposure Therapy Workshop/`, and the site builder by `Applications/Drawing Library/`; their `docs/` entrypoints and published copies are compatibility outputs. Organized `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/`, and `docs/Workshops/` are published/navigation mirrors, not separate editing sources. The website loads organized runtime assets. For normal edits run `python3 "docs/Prepare Library v1.py" --write` followed by `python3 "docs/Prepare Library v1.py" --check`; use the separate `docs/Sync Library v1.py`, `docs/Sync Artwork v1.py` and `docs/Check Library v1.py` scripts for targeted diagnosis. Preserve existing `Drawings/` and `Feedback/` public URLs, composed SVG `data-source` references, catalogue IDs and browser-saved edits. Changes are not live until the relevant deployment is verified. This repository-layout guidance is separate from Claude Job 1–6 scope and does not renumber, retire or replace any job.

### Library dependency reference

See [dependency audit procedure](../Applications/Drawing%20Library/Drawing%20Library%20Dependency%20Audit%20v1.0.md) and [organized folders](Organized%20Folders%20v1.md). Canonical artwork: `docs/Drawings/` and `docs/Feedback/`; generated public artwork: `docs/Artwork/`. Targeted staging diagnostics: `docs/Sync Library v1.py` and `docs/Sync Artwork v1.py`. Standalone Triangles and Drawing Library use GitHub Pages; Study Guide publication is separate.

## Navigation


### Knowledge Web navigation model

Use the existing [Personal Tools Knowledge Web](../Reasoning/Documentation/Knowledge%20Web.md) as the architectural pattern, not as a replacement for the Drawing Library's task-specific authorities. Its route is **question → authoritative file → relevant relationship → verification evidence**. Distinguish runtime, specification, verification, governance, navigation, semantic and provenance links. A linked file is not automatically an editing source or proof of completion.

| What the AI needs | Authoritative route | Important relationship | Verification |
| --- | --- | --- | --- |
| Individual People, Theory & Concepts or Feedback card | [Job 1](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md), [Card Standards](Card%20Standards%20v1.md), canonical `Drawings/` or `Feedback/` | Catalogue, question mapping, composed consumers | [Job 1 Evidence](Job%201%20Evidence%20v1.md), SVG and rendered checks |
| Combined People or All Answers | [Job 2](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md), canonical `Drawings/` composition | Source-card slots and question/variation identity; Job 3 consumes approved work | [Job 2 Evidence](Job%202%20Evidence%20v1.md), rendered relationship review |
| Study Guide selection, width or accepted-card propagation | [Job 3](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md), ICC-System authoritative source | Cross-repository mapping and deployed consumer | [Job 3 Evidence](Job%203%20Evidence%20v1.md), actual Study Guide readback |
| Triangle production or interactive Library preview | [Job 4](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md) or [Job 5](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md), according to runtime ownership | Shared renderer and adapter versus production behaviour | Relevant job evidence and observed interaction |
| Library site code, catalogues or SVG publishing mirrors | [Organized Folders](Organized%20Folders%20v1.md), canonical `docs/` files | Generated `App/`, `Catalogues/`, `Artwork/` and other mirrors | [Prepare Library](Prepare%20Library%20v1.py) checks, browser and live readback |
| Publication or release status | [Shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md), [Library publishing](README.md) | Source commit → build → served assets → actual user-visible result | Exact published revision and observed live response |

**Change-impact test:** Before editing, identify the canonical owner, direct consumers, generated mirrors, verification evidence and publication destination. Follow only relationships relevant to the assignment; do not turn this index into a second job plan. If any of those identities is unknown, navigate to its authority before changing files. Historical provenance is not current implementation authority.

### Wrong-entry recovery: find the right level before editing

**Use this route even when the session starts inside a deep folder, a mirrored file, a historical job document, or a live website.** Do not assume the current directory, open tab or first search result is the editing authority.

1. **Identify the target:** Ask internally whether the assignment concerns individual People / Feedback / Theory cards (Job 1), Combined People / All Answers compositions (Job 2), Study Guide selection and propagation (Job 3), Triangle runtime (Job 4), interactive library controls (Job 5), another active Job 6 assignment, or publication (shared release). A specific owner assignment takes priority over running the whole sequence.
2. **Locate the repository:** Drawing Library lives in `thytabakman-jpg/Personal-Tools`, with public site at `https://thytabakman-jpg.github.io/Personal-Tools/`. Study Guide native integration lives in `thytabakman-jpg/ICC-System` on `main`, under `Projects/Study Guide/`; follow its [project instructions](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/AGENTS.md) and [deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). Never treat the public site, another repository or a generated mirror as an editing source.
3. **Climb to the authority:** From any `docs/**` path, read [docs/AGENTS.md](AGENTS.md), then [root CLAUDE.md](../CLAUDE.md), then the **current assigned job plan** and only the necessary linked standards. From an `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` or `Workshops/` mirror, locate the canonical source using [Organized Folders v1.md](Organized%20Folders%20v1.md) before editing.
4. **Verify identity before edits:** Record the repository, branch, task ID, canonical path, catalogue ID or original question/variation, source revision and intended consumer. Search for competing versions and existing accepted work; do not overwrite an accepted item merely because another version is newer.
5. **Recover and prove:** Make the in-scope canonical change, run `python3 "docs/Prepare Library v1.py" --write` and `--check` from the repository root when relevant, inspect the diff, then verify actual rendered behaviour and destination publication separately. If a test fails, repair and retry using the suitable standard GitHub-hosted runner for this public repository, or run an appropriate local check; check the current workflow and costs. Do not consume paid or limited Actions allowances without explicit task-specific permission.

**Fast diagnostic:** If the AI cannot state **which repository, which current job, which canonical file, which version, and which verification surface** it is using, it has not navigated far enough to edit safely. Read [the owner-approved execution decisions](../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) before resolving conflicting instructions.

These instructions apply to the Drawing Library in this directory. Follow the user's current request and inspect the actual files before making changes.

**Assigned Git completion:** If the user assigned merging or integration into `main`, that is already authorization for the Git operation. Complete the change, checks, conflict resolution and merge; verify the resulting `main` commit before reporting completion. Do not return merely to ask for merge permission again. Check workflow triggers and costs before writes; Use an authorized free runner after checking workflow triggers and costs. Website publication and any protected publication approval remain separate from Git integration. If an actual protected-rule or safety blocker exists, report its exact cause.


### Find only what the task needs

- Open the [canonical artwork index](Artwork%20Index/README.md) first for browsing, or its [numeric Feedback index](Artwork%20Index/Feedback/README.md) for an original Purple Book question. The index links to the editable source, not `Artwork/`. The normal Prepare Library command refreshes and validates the index after SVG path changes. For targeted navigation checks, use `python3 "docs/Artwork Index/Refresh Index.py" --check`.

- Start with filenames and targeted searches. Open the relevant SVG and only the small number of examples needed to establish the applicable template.
- Use `rg --files docs/Drawings docs/Feedback` and filter by a person's name, concept, or Purple Book question number. Quote paths containing spaces.
- Search for a particular record or function in the catalogue or app, then read the surrounding lines. Avoid loading entire large files into the conversation when a targeted search answers the question. Expand the search when needed for correctness.
- For a whole-library audit, use scripts or focused searches to collect counts and exceptions. Inspect representative content, and report the actual scope of inspection.
- This repository contains other tools and a separate exposure workshop. Open those only when relevant to the task.

### Map

- [SVG Repair](https://chatgpt.com/plugins/plugins_6b29dc412f688191804590d5f22d908b) is a private ChatGPT plugin for inspecting, grouping and repairing individually editable SVG components. It may not be available to Claude. Its approach is also described here: inspect source and live slots, preserve transforms and references, use meaningful groups where supported, and compare rendered before/after output. It is not an automatic component extractor.
- `docs/README.md`: library overview, source rules, naming guidance and local checks. For Q3 All Answers, the current source is `docs/Drawings/all-answers-q3-find-common-therapeutic-ground.svg`; the old `index.html` panel identifiers are not current.
- `docs/index.html`: page structure and script references.
- `docs/Library Styles v1.css`: site styling.
- `docs/Library App v1.js`: site behaviour, filters, SVG loading, browser-local editing and filename migrations.
- `docs/Library Catalogue v1.js`: other drawing records. `docs/People Catalogue v1.js`: People records. `docs/Feedback Catalogue v1.js`: Feedback records. Records include titles, search text and source URLs. Search for the exact filename, person or question; inspect the complete relevant record before editing. The indexed drawing entries preserve their original display order.
- `docs/Drawings/`: individual People, Theory and Concepts, and other drawing SVGs. Search filenames for the subject or category.
- `docs/Feedback/`: individual Feedback SVGs, generally named with the Purple Book question number and concept. Match both identifiers.
- `docs/Feedback Templates/Stop Sign Template v1.svg`: stop-sign template. Use it when the requested card calls for that design, not as a universal template.
- Composed drawings: `<svg data-source="Feedback/Card.svg" x y width height/>` is a live slot. The library page fills it with the current card, so do not paste card artwork into it. Technical contract and test limitations: [Job 2 extended context](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md#operational-source-map), operational source map; [Job 2](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md) is the short work plan.
- `docs/Card Links v1.py`: find where a card is used, rename it or replace it. The Study Guide links to card paths, so do not rename or delete a card by hand. A small SVG with `data-moved="true"` is a forwarding file for an old path; do not delete it or draw in it.
- `docs/Prepare Library v1.py`: current source index preparation and validation; `docs/Build Library Site.py` generates isolated publishing mirrors (`--write` before commit; `--check` for read-only verification). `docs/Check Library v1.py`: underlying local reference and SVG syntax checks; run with Python and Node from a complete checkout when relevant.

## Operating Instructions


### Execution environment handoff

After identifying the authoritative source, use [the knowledge web execution-route recovery](Drawing%20Library%20Knowledge%20Web%20v1.md#execution-route-recovery-after-navigation) before editing. First distinguish an available local checkout from GitHub connector-only access. A failed clone is not proof that the connector is unavailable; a connector edit is not proof that Python/Node validation ran. Select a permitted execution route capable of preparing generated mirrors and rendering the specific asset. If none is accessible, preserve the source and identify the exact missing capability; do not silently skip preparation or claim the task complete. The current approved computing authorization in root `CLAUDE.md` governs conflicting historical wording.

### Job 6 dinosaur anatomy route

Use the [eight-task Job 6 checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md#active-checklist), [Job 6 Evidence](Job%206%20Evidence%20v1.md) and [Job 6 Extended Context](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%206%20Extended%20Context.md). Inventory actual SVGs before claiming Microraptor, Wendiceratops or Daspletosaurus assets are editable. Keep source-supported bone/landmark IDs, fossil versus inferred distinctions, original art and reversible corrections. Preserve unrelated Library tabs. Job 6 owns dinosaur implementation; shared release owns publication.

### Job 5 interactive Triangle route

Use the [eleven-task Job 5 checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md#active-checklist), [Job 5 Evidence](Job%205%20Evidence%20v1.md) and [Job 5 Extended Context](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md). Preserve source-linked identity, semantic Triangle colours, actual Canvas/3D interaction, experimental isolation and existing Library tabs. Interactive previews must use a verified shared renderer/adapter; static captures must be labelled. Job 4 owns production choreography; shared release owns publication. Keep verified boxes and revision-bound evidence.

### Job 2 composition route

For composition work, use the [20-task Job 2 checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md#assignment-and-checklist), [Job 2 Evidence](Job%202%20Evidence%20v1.md) and [Job 2 Extended Context](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md). Current stages are **2A Combined People, 2B All Answers, 2C Standards, 2D Pedagogy/visual QA, 2E GitHub alignment and handoff**. Older `2A.x` headings are reference material, not task status. Source compositions belong in canonical `docs/Drawings/` with root-level catalogue and question-map entries as applicable; organised mirrors are synchronized outputs. Distinguish candidate, reviewed, owner-approved and released compositions. [Job 3](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) owns native Study Guide integration and adaptive width. Record evidence and retain checked Job 2 boxes.

### Job 1 card-production route

For a Job 1 assignment, begin with the [19-item execution checklist](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md#assignment-and-checklist), [completion rules](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md#completion-and-handoff), [evidence register](Job%201%20Evidence%20v1.md), [Card Standards](Card%20Standards%20v1.md) and [make-cards skill](../.claude/skills/make-cards/SKILL.md). **1A = Theory & Concepts, 1B = People, 1C = Feedback, 1D = cross-family Pedagogy, 1E = source/Study Guide alignment.** Older headings in the extended context use legacy numbers; consult its current task-to-procedure routing table rather than treating those headings as new assignments.

Edit canonical source SVGs in `docs/Drawings/` and `docs/Feedback/`, canonical catalogues directly under `docs/`, and `docs/Question Card Map v1.json` where applicable. Those URL families are generated by the isolated Pages build, not tracked compatibility files. The source checkout contains only entry-point guides in those directories. Record actual source paths, test evidence and commit SHA in Job 1 Evidence. The native `docs/Check Library v1.py` checks catalogue source paths, SVG syntax and composed slot references; it **does not** establish factual correctness, original-answer identity, actual browser legibility or live deployment. Use the corresponding independent checks before marking those items complete.


### Removing catalogue drawings without broken cards

A drawing has **two independent resources**: a catalogue record in `docs/Library Catalogue v1.js` and an SVG in `docs/Drawings/`. The page loads the catalogue through the versioned `<script src="Library%20Catalogue%20v1.js?v=...">` in `docs/index.html`. Deleting SVGs before confirming that the deployed browser receives the new catalogue leaves empty cards with titles and broken previews. A fresh query string on the **page URL** alone does not invalidate an unchanged script URL.

For an owner-authorised removal: (1) identify the exact records and distinguish similarly named picks/versions; (2) preserve the named keepers and any reusable canonical People source cards; (3) check references to candidate SVG paths across the app, catalogues and compositions; (4) remove the unwanted catalogue records; (5) delete only their now-unreferenced SVGs, or retain source files if other references require them; (6) update the catalogue script URL version in `docs/index.html` so existing browsers request the new catalogue; (7) check the resulting catalogue has exactly the intended visible records and every retained `sourceUrl` resolves; (8) inspect the actual deployed site after Pages publishes, including the visible card count and rendered SVGs. Do not call the work live or complete solely because GitHub accepted commits.

If the browser still shows deleted titles or blank previews, compare the **served** `index.html`, catalogue script URL, catalogue contents and SVG HTTP responses to current `main`. Distinguish stale HTML, stale catalogue JavaScript, a failed Pages build and stale browser data. Diagnose the publication trigger and runner costs before rerunning Actions; Use an authorized free runner after checking workflow triggers and costs. Never delete additional assets to fix a stale catalogue. For Question 1 Combined People, the sole intended visible entry is `combined-people-q1-question.svg` (Combined Front Runner); the V1, V2, V3, V6 and Pick: Timeline to Scale variants were removed. Do not confuse V6 True Time Scale with the distinct Pick: Timeline to Scale.

### Feedback visibility

The application intentionally excludes `LIBRARY_BLANK_FEEDBACK` from the visible card list. The generated Option A-D SVG frames remain unfinished scaffolds in source and are not evidence of completed artwork. Do not restore the blank catalogue to the displayed ITEMS merely to increase coverage counts; consult the root CLAUDE.md for the established stop-sign, paired-concept and combined-option rules.


### Drawing Library asset replacement and cache regression (2026-12-28)

When modifying catalogue, application, or SVG files, preserve the following cache and asset-replacement behaviour:

1. `docs/index.html` loads `Catalogues/Library Catalogue v1.js` and `App/Library App v1.js` with explicit static versioned query strings, in that order. Do not restore runtime `document.write` with `Date.now()` or introduce ad hoc Q2 visibility overrides.
2. When replacing an existing SVG without renaming it, update that card's `sourceUrl` in `docs/Library Catalogue v1.js` with a NEW stable version query (for example `Drawings/example.svg?v=revision-2`). Replacing file bytes alone can leave a cached old preview.
3. When adding or changing catalogue entries, verify unique numeric IDs, correct category and question, source URL, search/status behaviour and the normal Combined People view. Avoid overriding user filters or localStorage deletion state to force a card visible.
4. Bump the static catalogue script version when catalogue contents change, and the app script version when app code changes. Keep both tags valid and loadable; validate JavaScript syntax and referenced SVG paths.
5. Confirm the actual GitHub Pages build for the merged `main` commit completes successfully, then compare the published page, scripts and SVG against the commit and check the normal UI. A successful merge alone is not publication. Run applicable checks using authorized free compute.
6. When the live view disagrees with GitHub, inspect HTML, catalogue, app script, SVG URL and browser cache separately before changing artwork, removing entries or adding special-case rendering logic. Retain unrelated working code and documentation.

This is a preventive regression procedure, not proof that every future cache or deployment problem is impossible.

## Verification and Completion


### Editing and verification

- The committed files in `docs/` are the permanent source. Browser-local SVG edits are previews, not repository changes.
- For People cards, inspect the target and an appropriate existing People card before changing artwork or data. Preserve existing facts and design unless the task calls for a change; do not invent missing information.
- For Feedback cards, check the specific question and concept, the existing SVG, and any applicable template. Avoid assuming answer correctness from a filename or colour.
- Preserve filenames, catalogue references, existing browser data migrations and links unless a requested change requires otherwise. Confirm references when adding, moving or renaming an SVG.
- Keep SVG elements independently editable when practical, with descriptive group IDs for meaningful components. Preserve viewBox, transforms, definitions and visual appearance unless the task requires a change.
- Check the relevant output and run appropriate local checks. Explain what was verified and any limitations.
- Runner options: default to a suitable standard GitHub-hosted runner for public Personal-Tools Actions; its compute is free. Local checks are also available. Use self-hosted runners only with explicit task-specific authorization. Private hosted runners draw from included usage and may incur charges, while larger runners and storage may cost extra. Use an authorized free runner after checking workflow triggers and costs. Before a push, pull request or dispatch, inspect workflow triggers, `runs-on`, permissions, side effects and applicable costs. For an authorized manual run, open Actions, select a workflow with `workflow_dispatch`, choose the branch and inputs, run it, then inspect the actual job and logs. Do not expose private files or secrets to public repositories. See https://docs.github.com/en/actions/concepts/billing-and-usage and https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow.


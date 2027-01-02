# My Drawing Library

**For agents entering through this document:**

Identify the task and canonical owner here first. Follow only the relevant linked procedure; do not load the entire repository or treat historical incident notes as instructions for unrelated work. **Source committed is not live verified.**

**Steps 1–3 source authority (current):** The canonical [Drawing Library ownership manifest](../Applications/Drawing%20Library/source-ownership.json), [isolated builder](../Applications/Drawing%20Library/Build%20Library%20Site.py), and all ten [development tools](../Applications/Drawing%20Library/tools/) now belong to `Applications/Drawing Library/`. The `docs/*.py` commands and `docs/Artwork Index/Refresh Index.py` are retained compatibility entry points. Runtime, catalogues, mappings, templates and all original SVGs remain in `docs/` pending separate migrations. See the [application README](../Applications/Drawing%20Library/README.md) for completed-step boundaries.

**Fast path:** Identify the task in [Task router](#task-router-where-to-go-next), edit its canonical source, follow the existing [edit-to-live verification contract](#one-pass-edit--live-verification-contract), and verify the actual consumer. A source commit, passing test and published site are distinct outcomes. For standalone 3D objects, use the [Triangles owner](../Applications/Triangles/README.md); for private Study Guide publication, use the [ICC-System deployment authority](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). This fast path is navigation, not a new release process.

**AI navigation:** [Task router](#task-router-where-to-go-next) · [Site ownership](#site-roles-and-direct-links) · [Folder authority](#folder-authority-quick-map) · [Artwork navigation](#artwork-navigation) · [Edit-to-live verification](#one-pass-edit--live-verification-contract). The task router is the entry point; use only the relevant existing procedure.

**Native 3D terminal-object assessment:** use the [Triangles assessment and repair route](../Applications/Triangles/README.md#terminal-object-assessment-find-the-right-tools-first), not this SVG catalogue's artwork or Gallery presentation instructions. That route connects semantic evaluation, the native Pedagogy specification and the canonical renderer without creating another process.

## Starting Point

### Reader acceptance test

For an artwork request, use the [task router](#task-router-where-to-go-next) to identify the editable SVG and its canonical owner, then trace its consuming gallery or website route. Confirm that the edited file is the source actually loaded by the destination, not a historical duplicate. For a standalone Triangle object, switch to the [public Triangle owner](../Applications/Triangles/README.md) rather than editing a rendered gallery copy. A passing test records source identity, consumer identity, actual rendered verification and whether a separate publication action remains.

## Ownership and Authority

### Reading order and authority

1. **Locate a task:** use [task router](#task-router-where-to-go-next) and [site roles](#site-roles-and-direct-links).
2. **Trace editable sources:** use [folder authority](#folder-authority-quick-map) and the [Drawing Library Knowledge Web](Drawing%20Library%20Knowledge%20Web%20v1.md); public Triangles 3D edits belong to the [Triangles source](../Applications/Triangles/README.md), not an SVG mirror.
3. **Verify a change:** use [one-pass edit-to-live verification](#one-pass-edit--live-verification-contract) and the [Pages workflow](../.github/workflows/publish-drawing-library.yml). Source commit and live publication are different states.
4. **Diagnose only when necessary:** use [archived incident evidence](../Archive/Documentation%20History/Readme%20Evidence/docs__README.md) for relevant regressions, never as current publication instructions.

### Authority, publishing and safety in brief

- **Library source:** Edit canonical SVGs in [Drawings](Drawings/) and [Feedback](Feedback/), and the original Library app/catalogue files directly in `docs/`. The [canonical site builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) lives in `Applications/Drawing Library/`; its [docs entry point](Build%20Library%20Site.py) is a compatibility wrapper. The [Workshop application](../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html) is the separate canonical Workshop source. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` contain generated compatibility copies; never edit those as independent sources. See [Organized Folders](Organized%20Folders%20v1.md).
- **Triangle source:** Edit [Personal-Tools canonical Triangle source](../Applications/Triangles/), not generated [Personal-Tools/docs/Triangles](Triangles/) release files. Qualify the complete release using the [standalone procedure](../Applications/Triangles/README.md#start-here-change--live-website). The [Gallery builder](../Applications/Triangle%20Gallery/Build%20Triangle%20Gallery.py) checks hashes and revision consistency.
- **Publishing:** [Publish Drawing Library](../.github/workflows/publish-drawing-library.yml) publishes staged files, but **does not rebuild Triangle source**. Follow the [one-pass Library workflow](#one-pass-edit--live-verification-contract) or [Triangle standalone release procedure](../Applications/Triangles/README.md#start-here-change--live-website), as appropriate. Never claim a commit, PR or queued run is a live deployment.
- **Protection:** Preserve public SVG URLs, catalogue IDs, browser-saved edits, learner data, the [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) boundary and [OBS display](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). Follow [shared release instructions](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md). For public Personal-Tools Actions, default to suitable standard GitHub-hosted runners with free compute. Local checks remain available; self-hosted runners require explicit task-specific authorization.

## Navigation

### Site roles and direct links

| Site | Job | Controls | Canonical owner |
|---|---|---|---|
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | **Primary presentation and display application** | Full Triangle navigation, model display, geometry, animation, keyboard interaction and [OBS display](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1) | [Personal-Tools Triangles application](../Applications/Triangles/) |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | **Inspect SVG artwork for all learning guides** | Canonical educational SVG catalogue, search and review, including Feedback, Theory & Concepts, People, Etymology and Triangle Learn/Explore/Compare artwork | [Personal-Tools canonical Drawings](Drawings/) and [Feedback](Feedback/), plus original app/catalogue files in `docs/` |
| [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) ([Terminal Objects](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html?category=Terminal+Objects)) | **View the same canonical interactive Triangle artwork in a dedicated inspection interface** | Individual object inspection, filtering, rotation and review; no separate 3D artwork authority | Qualified [Triangle component](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/component.html) from Personal-Tools; [Gallery template](../Applications/Triangle%20Gallery/Triangle%20Gallery.template) and [presentation CSS](../Applications/Triangle%20Gallery/Triangle%20Gallery%20Presentation.css) in Personal-Tools |

**Responsibility:** [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) is the parent *presentation application*, not the editing source for Study Guide SVGs. [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) is the inspection and review workspace for educational SVG artwork across **all** learning guides, including Triangle Learn, Explore, Compare, Etymology and People SVGs. Those educational SVG categories belong in the Library; they are not redundant with the 3D viewer. [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) is an alternate inspection interface for the **same canonical Triangle renderer and artwork** presented by Interactive Triangles, not a separate 3D asset collection. Public Triangle geometry, animation and visual object edits occur in Personal-Tools, then reach both views through a qualified, revision-consistent release. Do not create or preserve inferior 3D recreations as alternate authorities. Audit obsolete Library 3D duplicates and their references before removing them; preserve educational SVGs and saved data. Preserve all three sites and their URLs.

**Sidebar source:** `docs/index.html` owns the sidebar markup; `docs/Library App v1.js` owns view definitions and rendering; `docs/Library Sidebar v1.js` owns sidebar interactions; `docs/Library Styles v1.css` owns presentation. Historical filename aliases and saved-state migration mappings live in `docs/Library Identity Registry v1.js`, loaded before the app and mirrored into `App/` by the existing builder. Preserve category IDs and storage keys.

**Navigation:** The Library's Drawing views are for educational SVGs, including Triangle Learn, Explore, Etymology and People. The separate Triangle Gallery sidebar section links to the full Gallery and each of its six native categories: Terminal Objects, Lines & Artwork, Ends, Transitions, Shapes & Layers, and Labels & Colours. The former provisional SVG filters for these six categories are removed; all canonical SVG catalogue records, public URLs and saved review data remain intact. The Gallery builder supplies return navigation to the Library and Interactive Triangles without changing the qualified renderer bytes. Verify the published Library and Gallery routes after each navigation change.

### Task router: where to go next

| If the request is… | Start at… | Done only when… |
|---|---|---|
| Find or inspect educational SVG artwork for any learning guide | [Artwork Index](Artwork%20Index/README.md), [Feedback index](Artwork%20Index/Feedback/README.md), [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) | Correct canonical SVG identified |
| Edit learning-guide SVG or Library catalogue | [Canonical Drawings](Drawings/), [Feedback](Feedback/), [library app source](Library%20App%20v1.js), [catalogue source](Library%20Catalogue%20v1.js) | [One-pass edit-to-live contract](#one-pass-edit--live-verification-contract) passes |
| Inspect a Triangle visual or terminal object | [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), [Terminal Objects](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html?category=Terminal+Objects) | Correct visual and release observed |
| Change Triangle geometry, animation or presentation | [Personal-Tools Triangles application](../Applications/Triangles/) | Qualified [standalone release](../Applications/Triangles/README.md#start-here-change--live-website) published and verified |
| Change Gallery layout or Library → Gallery navigation | [Gallery template](../Applications/Triangle%20Gallery/Triangle%20Gallery.template), [Gallery presentation CSS](../Applications/Triangle%20Gallery/Triangle%20Gallery%20Presentation.css), [Library index](index.html) and [Library app](Library%20App%20v1.js); [historical embed](App/Triangle%20Animated%20Gallery.js) is not the active integration | Relevant desktop/mobile browser views verified; renderer hashes remain valid |
| Publish Library changes | [One-pass workflow](#one-pass-edit--live-verification-contract), [Pages workflow](../.github/workflows/publish-drawing-library.yml) | Actual live bytes and browser behaviour verified |
| Recover from the wrong folder or unclear owner | [Drawing Library Knowledge Web](Drawing%20Library%20Knowledge%20Web%20v1.md), [AGENTS.md wrong-entry recovery](AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing) | Canonical owner and consumer identified |

### Detailed contracts and operational references

The sections below contain task-specific commands and checks. Use the task router above to select the relevant procedure rather than executing every procedure in sequence.

**Current publishing contract:** GitHub Pages uses the [Publish Drawing Library workflow](../.github/workflows/publish-drawing-library.yml). Git tracks canonical SVGs, support originals, navigation indexes and entry-point guides. The [canonical site builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) (also callable through the [legacy command path](Build%20Library%20Site.py)) generates compatibility files into an isolated site directory. The public Pages URLs are preserved; generated copies are not Git editing locations. Run `python3 "docs/Prepare Library v1.py" --write` and `--check` on source; commit only canonical edits and updated browse indexes.

### Folder authority quick map

| Location | Responsibility | Edit authority |
|---|---|---|
| `Drawings/`, `Feedback/` | Stable public SVG source paths | Canonical SVGs; edit here |
| `Artwork/`, `Artwork Index/` | Generated public SVG copies and tracked browse indexes | Generated/navigation output; do not independently edit SVG copies |
| `Composition Templates/`, `Feedback Templates/` | Original template locations | Canonical template sources |
| `Templates/Composition/`, `Templates/Feedback/` | Organized template copies | Generated mirrors; do not independently edit |
| `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Workshops/` | Organized runtime and supporting copies | Generated mirrors; Library originals under `docs/`, Workshop source under `Applications/Exposure Therapy Workshop/` |

This is a path-ownership map, not a migration instruction. The two template pairs are intentional canonical-to-mirror relationships, not duplicate authorities. See [Organized Folders](Organized%20Folders%20v1.md) for exact file mappings. Preserve published paths and browser identities.

### Generated runtime and artwork compatibility URLs

**Source synchronization diagnostics:** `Sync Library v1.py` and `Sync Artwork v1.py` accept `--check --root _library-stage`; `Check Library v1.py` validates canonical references. The `Card Links v1.py` rename/replace operation invokes source preparation after a successful change; other edit routes use the preparation commands below. Commit canonical sources and refreshed browse indexes, not generated mirrors. Preserve legacy SVG URLs until Study Guide consumers and saved browser edits have been verified.

The application loads `App/` and `Catalogues/` URLs; the full generated site also serves `Artwork/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/`. These are produced by the isolated build, not tracked duplicate files. Run `python3 "docs/Prepare Library v1.py" --write` and `--check` for source preparation. Run `python3 "docs/Build Library Site.py" --output _library-stage` to generate a clean local preview and verify mirror parity. Reinstall the managed Git pre-commit hook using `--install-hook` in existing clones; it stages only canonical browse indexes. No GitHub mirror URLs are used as editing sources.

### Artwork navigation

[Browse the complete SVG index](Artwork%20Index/README.md). The category indexes link directly to canonical paths in `Drawings/` and `Feedback/`; Feedback is divided into numeric ranges of 50 original Purple Book questions. Index counts reflect SVG paths, not finished artwork. The standard `Prepare Library v1.py --write` now refreshes this index before regenerating mirrors, and `--check` rejects stale pages. For a targeted browse-only repair, use `python3 "docs/Artwork Index/Refresh Index.py" --write` or `--check` from the repository root. The index generator does not edit artwork, catalogues, IDs or runtime mirrors. For a local read-only dependency inventory, run `python3 "docs/Inventory Library v1.py"`.

**Project orientation:** [Claude Code repository guide](../CLAUDE.md) is the single repository-level Claude entry point, including NCE People, Feedback, All Answers and People by Question context. [Drawing Library AGENTS.md](AGENTS.md) contains task-specific navigation and editing guidance. These are reference files, not a request to load all linked resources at startup.

This directory contains the live page and the canonical source for the drawing library.

## Operating Instructions

### Native Gallery presentation and navigation

Gallery presentation, qualified build inputs and navigation verification are owned by the [Triangle Gallery application guide](../Applications/Triangle%20Gallery/README.md).

### Standalone Triangles publication route

Use the [canonical standalone Triangles release guide](../Applications/Triangles/README.md#start-here-change--live-website) for renderer ownership, qualification and publication.

### Source editing and operational safeguards

**Permanent edits:** Update the canonical source files named in the [folder authority map](#folder-authority-quick-map), not generated mirrors or browser-local previews. Commit the source changes, publish through the existing Pages workflow, then verify the live result. Browser local storage is not a source-of-truth replacement.

**SVG naming convention**

Feedback filenames include the Purple Book question number and concept. All Answers filenames may include a question number. Name other SVGs for their subject, such as the theory or concept, etymology word, or people/topic shown. Keep an asset-type suffix only when it helps distinguish the SVG, such as `-etymology`, `-knowledge`, `-people`, or `-feedback`. Question placement in the app comes from separate metadata, not the filename.

Use the [task router](#task-router-where-to-go-next) to select the owner, [authority and publishing boundaries](#authority-publishing-and-safety-in-brief) for source identity, and [folder authority](#folder-authority-quick-map) for generated mirrors. For artwork discovery, open the [canonical Artwork Index](Artwork%20Index/README.md). This section adds execution safeguards, not a second source or release procedure.

**Owner-approved execution decisions:** Follow [the five current decisions](../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.

**Computing authorization:** For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. References: [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners), [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners). Complete assigned source edits, integration into `main`, deployment and verification without repeated merge permission requests.

**Drawing Library Knowledge Web:** [Task-to-source and change-impact index](Drawing%20Library%20Knowledge%20Web%20v1.md). Use it to recover from a wrong starting directory before editing.

**AI navigation from any folder:** Follow [wrong-entry recovery](AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing) before editing. It routes the task to the correct job, repository and canonical source; this README remains the publishing contract.

**Organized folder guide:** [Organized Folders v1](Organized%20Folders%20v1.md) lists all supporting-file directories, their canonical editing locations, synchronization commands and deployment checks.

**Current dependency checks:** Run `python3 "docs/Audit Dependencies v1.py" --json dependency-audit.json` from the repository root to generate a fresh candidate-reference inventory for the checked-out revision. This scanner excludes large SVG directories and generated artwork indexes; its matches are not proof of active use, and it cannot identify every external Study Guide or browser-storage consumer. Preserve `docs/Drawings/` and `docs/Feedback/` public URL identities, catalogue `sourceUrl` references, composition `data-source` references, browser saved edits/status and legacy script entrypoints unless a separately verified migration covers every consumer. Use [Organized Folders](Organized%20Folders%20v1.md) for source/mirror ownership and [Shared release instructions](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md) for cross-site verification. Historical audit snapshots are evidence, not the current source of truth.

### Reference: detailed edit-to-live workflow (not an additional gate)

See [Drawing Library publication and verification](Publication%20and%20Verification.md#reference-detailed-edit-to-live-workflow-not-an-additional-gate).

### One-pass edit → live verification contract

See [Drawing Library publication and verification](Publication%20and%20Verification.md#one-pass-edit-live-verification-contract).

### Reference: live page and GitHub Pages publication

See [Drawing Library publication and verification](Publication%20and%20Verification.md#reference-live-page-and-github-pages-publication).

### Local checks

See [Drawing Library publication and verification](Publication%20and%20Verification.md#local-checks).

### Feedback source and scaffold reference

Detailed Feedback coverage, placeholder geometry and catalogue rules are maintained in [the canonical Feedback guide](Feedback/README.md#authored-artwork-versus-blank-scaffolds).

### All Answers composition reference

The reusable composition design and its implementation status are documented in the [All Answers index](Artwork%20Index/All%20Answers/README.md#reusable-all-answers-composition-design-target).

### Reference: one-command edit preparation and regression gates

See [Drawing Library publication and verification](Publication%20and%20Verification.md#reference-one-command-edit-preparation-and-regression-gates).

## Verification and Completion

### Repeatable dependency and publication verification

See [Drawing Library publication and verification](Publication%20and%20Verification.md#repeatable-dependency-and-publication-verification).

### Sidebar maintenance boundary

- `docs/index.html`: sidebar sections, accessible controls and semantic order; Questions 1–6 appears alongside Drawing views.
- `docs/Library App v1.js`: canonical view IDs, classification, filtering, workspace rendering and browser-local SVG editing.
- `docs/Library Sidebar v1.js`: sidebar visibility, mobile swipe, jump search, status buttons, layout/background/theme controls. Initialised after workspace creation.
- `docs/Library Styles v1.css`: sidebar and workspace styling, including responsive layout.
- `docs/Library Identity Registry v1.js`: filename migrations and saved-state compatibility. Preserve stable IDs and storage keys.

`docs/App/` remains a generated compatibility mirror. Use the existing builder and verify desktop/mobile navigation, category switching, jump-to-drawing, saved statuses and local SVG edits before publishing.

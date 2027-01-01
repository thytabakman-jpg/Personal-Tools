# My Drawing Library

Historical case studies and superseded policies have been relocated to [archived README evidence](../Documentation/History/Readme%20Evidence/docs__README.md). The archive is not current operating authority.


> **Agent entry point:** Identify the task and canonical owner here first. Follow only the relevant linked procedure; do not load the entire repository or treat historical incident notes as instructions for unrelated work. **Source committed is not live verified.**


**Fast path:** Identify the task in [Task router](#task-router-where-to-go-next), edit its canonical source, follow the existing [edit-to-live verification contract](#one-pass-edit--live-verification-contract), and verify the actual consumer. A source commit, passing test and published site are distinct outcomes. For standalone 3D objects, use the [Triangles owner](../Applications/Triangles/README.md); for private Study Guide publication, use the [ICC-System deployment authority](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). This fast path is navigation, not a new release process.

**AI navigation:** [Task router](#task-router-where-to-go-next) · [Site ownership](#site-roles-and-direct-links) · [Folder authority](#folder-authority-quick-map) · [Artwork navigation](#artwork-navigation) · [Edit-to-live verification](#one-pass-edit--live-verification-contract). The task router is the entry point; use only the relevant existing procedure.

## Reader acceptance test

For an artwork request, use the [task router](#task-router-where-to-go-next) to identify the editable SVG and its canonical owner, then trace its consuming gallery or website route. Confirm that the edited file is the source actually loaded by the destination, not a historical duplicate. For a standalone Triangle object, switch to the [public Triangle owner](../Applications/Triangles/README.md) rather than editing a rendered gallery copy. A passing test records source identity, consumer identity, actual rendered verification and whether a separate publication action remains.

## Reading order and authority

1. **Locate a task:** use [task router](#task-router-where-to-go-next) and [site roles](#site-roles-and-direct-links).
2. **Trace editable sources:** use [folder authority](#folder-authority-quick-map) and the [Drawing Library Knowledge Web](Drawing%20Library%20Knowledge%20Web%20v1.md); public Triangles 3D edits belong to the [Triangles source](../Applications/Triangles/README.md), not an SVG mirror.
3. **Verify a change:** use [one-pass edit-to-live verification](#one-pass-edit--live-verification-contract) and the [Pages workflow](../.github/workflows/publish-drawing-library.yml). Source commit and live publication are different states.
4. **Diagnose only when necessary:** use [archived incident evidence](../Documentation/History/Readme%20Evidence/docs__README.md) for relevant regressions, never as current publication instructions.

## Site roles and direct links

| Site | Job | Controls | Canonical owner |
|---|---|---|---|
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | **Primary presentation and display application** | Full Triangle navigation, model display, geometry, animation, keyboard interaction and [OBS display](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1) | [Personal-Tools Triangles application](../Applications/Triangles/) |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | **Inspect SVG artwork for all learning guides** | Canonical educational SVG catalogue, search and review, including Feedback, Theory & Concepts, People, Etymology and Triangle Learn/Explore/Compare artwork | [Personal-Tools canonical Drawings](Drawings/) and [Feedback](Feedback/), plus original app/catalogue files in `docs/` |
| [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) ([Terminal Objects](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html?category=Terminal+Objects)) | **View the same canonical interactive Triangle artwork in a dedicated inspection interface** | Individual object inspection, filtering, rotation and review; no separate 3D artwork authority | Qualified [Triangle component](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/component.html) from Personal-Tools; [Gallery template](../Applications/Triangle%20Gallery/Triangle%20Gallery.template) and [presentation CSS](../Applications/Triangle%20Gallery/Triangle%20Gallery%20Presentation.css) in Personal-Tools |

**Responsibility:** [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) is the parent *presentation application*, not the editing source for Study Guide SVGs. [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) is the inspection and review workspace for educational SVG artwork across **all** learning guides, including Triangle Learn, Explore, Compare, Etymology and People SVGs. Those educational SVG categories belong in the Library; they are not redundant with the 3D viewer. [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) is an alternate inspection interface for the **same canonical Triangle renderer and artwork** presented by Interactive Triangles, not a separate 3D asset collection. Public Triangle geometry, animation and visual object edits occur in Personal-Tools, then reach both views through a qualified, revision-consistent release. Do not create or preserve inferior 3D recreations as alternate authorities. Audit obsolete Library 3D duplicates and their references before removing them; preserve educational SVGs and saved data. Preserve all three sites and their URLs.

**Navigation:** The Library's Drawing views are for educational SVGs, including Triangle Learn, Explore, Etymology and People. The separate Triangle Gallery sidebar section links to the full Gallery and each of its six native categories: Terminal Objects, Lines & Artwork, Ends, Transitions, Shapes & Layers, and Labels & Colours. The former provisional SVG filters for these six categories are removed; all canonical SVG catalogue records, public URLs and saved review data remain intact. The Gallery builder supplies return navigation to the Library and Interactive Triangles without changing the qualified renderer bytes. Verify the published Library and Gallery routes after each navigation change.

## Task router: where to go next

| If the request is… | Start at… | Done only when… |
|---|---|---|
| Find or inspect educational SVG artwork for any learning guide | [Artwork Index](Artwork%20Index/README.md), [Feedback index](Artwork%20Index/Feedback/README.md), [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) | Correct canonical SVG identified |
| Edit learning-guide SVG or Library catalogue | [Canonical Drawings](Drawings/), [Feedback](Feedback/), [library app source](Library%20App%20v1.js), [catalogue source](Library%20Catalogue%20v1.js) | [One-pass edit-to-live contract](#one-pass-edit--live-verification-contract) passes |
| Inspect a Triangle visual or terminal object | [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html), [Terminal Objects](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html?category=Terminal+Objects) | Correct visual and release observed |
| Change Triangle geometry, animation or presentation | [Personal-Tools Triangles application](../Applications/Triangles/) | Qualified [standalone release](../Applications/Triangles/README.md#start-here-change--live-website) published and verified |
| Change Gallery layout or Library → Gallery navigation | [Gallery template](../Applications/Triangle%20Gallery/Triangle%20Gallery.template), [Gallery presentation CSS](../Applications/Triangle%20Gallery/Triangle%20Gallery%20Presentation.css), [Library index](index.html) and [Library app](Library%20App%20v1.js); [historical embed](App/Triangle%20Animated%20Gallery.js) is not the active integration | Relevant desktop/mobile browser views verified; renderer hashes remain valid |
| Publish Library changes | [One-pass workflow](#one-pass-edit--live-verification-contract), [Pages workflow](../.github/workflows/publish-drawing-library.yml) | Actual live bytes and browser behaviour verified |
| Recover from the wrong folder or unclear owner | [Drawing Library Knowledge Web](Drawing%20Library%20Knowledge%20Web%20v1.md), [AGENTS.md wrong-entry recovery](AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing) | Canonical owner and consumer identified |

## Authority, publishing and safety in brief

- **Library source:** Edit canonical SVGs in [Drawings](Drawings/) and [Feedback](Feedback/), and the original Library app/catalogue files directly in `docs/`. The [canonical site builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) lives in `Applications/Drawing Library/`; its [docs entry point](Build%20Library%20Site.py) is a compatibility wrapper. The [Workshop application](../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html) is the separate canonical Workshop source. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` contain generated compatibility copies; never edit those as independent sources. See [Organized Folders](Organized%20Folders%20v1.md).
- **Triangle source:** Edit [Personal-Tools canonical Triangle source](../Applications/Triangles/), not generated [Personal-Tools/docs/Triangles](Triangles/) release files. Qualify the complete release using the [standalone procedure](../Applications/Triangles/README.md#start-here-change--live-website). The [Gallery builder](../Applications/Triangle%20Gallery/Build%20Triangle%20Gallery.py) checks hashes and revision consistency.
- **Publishing:** [Publish Drawing Library](../.github/workflows/publish-drawing-library.yml) publishes staged files, but **does not rebuild Triangle source**. Follow the [one-pass Library workflow](#one-pass-edit--live-verification-contract) or [Triangle standalone release procedure](../Applications/Triangles/README.md#start-here-change--live-website), as appropriate. Never claim a commit, PR or queued run is a live deployment.
- **Protection:** Preserve public SVG URLs, catalogue IDs, browser-saved edits, learner data, the [Study Guide](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) boundary and [OBS display](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1). Follow [shared release instructions](../Documentation/Integration/CLAUDE%20Release.md). Use only authorised free/local/self-hosted computing.

## Detailed contracts and operational references

The sections below contain task-specific commands and checks. Use the task router above to select the relevant procedure rather than executing every procedure in sequence.

**Current publishing contract:** GitHub Pages uses the [Publish Drawing Library workflow](../.github/workflows/publish-drawing-library.yml). Git tracks canonical SVGs, support originals, navigation indexes and entry-point guides. The [canonical site builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) (also callable through the [legacy command path](Build%20Library%20Site.py)) generates compatibility files into an isolated site directory. The public Pages URLs are preserved; generated copies are not Git editing locations. Run `python3 "docs/Prepare Library v1.py" --write` and `--check` on source; commit only canonical edits and updated browse indexes.

## Native Gallery presentation and navigation

The native Triangle renderer release in `docs/Triangles/` is immutable and qualified from Personal-Tools source.
`Applications/Triangle Gallery/Build Triangle Gallery.py` validates the original release receipt and all three
artifact hashes **before** installing the public Gallery. The public `Triangle Gallery.html`
then links `Applications/Triangle Gallery/Triangle Gallery Presentation.css` for layout-only adjustments.
This stylesheet is owned by Personal-Tools and does not alter the qualified
`docs/Triangles/gallery.html` or `release.json`. The existing pinned
`Applications/Triangle Gallery/Triangle Gallery.template` is qualified by the public renderer build;
changes to its script or structural contract still require a new qualified release.

**Current navigation:** The Library uses direct category links to the dedicated Gallery, not an embedded object view. Verify Library-to-Gallery navigation, Gallery-to-Library return navigation and standalone mobile Gallery after publication. The unused compatibility file [`Triangle Animated Gallery.js`](App/Triangle%20Animated%20Gallery.js) is not an active entry point; retain it until its consumers have been checked.

## Standalone Triangles publication route

**Scope:** The standalone Triangle website is hosted at https://thytabakman-jpg.github.io/Personal-Tools/Triangles/ and uses the generated release files in [`docs/Triangles/`](Triangles/). Canonical source is in [Personal-Tools Triangles](../Applications/Triangles/). ICC-System retains only the private Study Guide compatibility copy. The combined Study Guide ChatGPT Sites publisher is **not** a standalone Triangle publication route.

**Build and release:** Use the [canonical standalone build procedure](../Applications/Triangles/README.md#start-here-change--live-website) to generate and qualify all four files on a clean Personal-Tools revision through authorized local Python/Node or private self-hosted Windows. The [Publish Drawing Library workflow](../.github/workflows/publish-drawing-library.yml) publishes these files but does not regenerate Triangle runtime. Verify the public-data gate, exact release manifest and hashes, then open a Personal-Tools PR; after merge, verify the live URL and OBS Browser Source. Do not edit generated HTML as canonical source.

**Independence contract:** Editing, building, testing, hosting and OBS operation for standalone Triangles must not depend on ChatGPT Sites, ChatGPT Library, ChatGPT APIs, or a ChatGPT publication approval. Keep Study Guide source, website and learner data unchanged during standalone publication.

## Start here

- **Find artwork:** Browse the [Artwork Index](Artwork%20Index/README.md), including [Feedback by original question number](Artwork%20Index/Feedback/README.md) and [knowledge-prefixed concepts](Artwork%20Index/Other/Knowledge.md). All index links open canonical SVGs, not mirrors.
- **Edit artwork:** Change the original SVG in `Drawings/` or `Feedback/`. [Build Library Site.py](Build%20Library%20Site.py) generates the organized Pages copies.
- **Edit the library:** The original app and catalogue files are directly in `docs/`; `App/` and `Catalogues/` contain published copies. See the folder map below.
- **Study Guide and Triangles:** The private [Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide) stays in ICC-System; standalone [Triangles](../Applications/Triangles/) is owned and released here.

**Owner-approved execution decisions:** Follow [the five current decisions](../CLAUDE.md#owner-approved-execution-decisions-2026-12-28) for instruction precedence, autonomous repair, completion evidence, verified removal of unused generated mirrors, and permitted local/self-hosted compute fallback. This reference supplements, rather than replaces, the detailed task and safety contracts below.


**Computing authorization:** For assigned work, freely use my computer or GitHub Actions on public repositories when execution is free. Never use paid computing or consume limited computing allowances without my explicit permission for that specific task. References: [GitHub Actions billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions), [GitHub-hosted runners](https://docs.github.com/en/actions/concepts/runners/github-hosted-runners), [Self-hosted runners](https://docs.github.com/en/actions/concepts/runners/self-hosted-runners). Complete assigned source edits, integration into `main`, deployment and verification without repeated merge permission requests.

**Drawing Library Knowledge Web:** [Task-to-source and change-impact index](Drawing%20Library%20Knowledge%20Web%20v1.md). Use it to recover from a wrong starting directory before editing.

**AI navigation from any folder:** Follow [wrong-entry recovery](AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing) before editing. It routes the task to the correct job, repository and canonical source; this README remains the publishing contract.

**Organized folder guide:** [Organized Folders v1](Organized%20Folders%20v1.md) lists all supporting-file directories, their canonical editing locations, synchronization commands and deployment checks.

**Current dependency checks:** Run `python3 "docs/Audit Dependencies v1.py" --json dependency-audit.json` from the repository root to generate a fresh candidate-reference inventory for the checked-out revision. This scanner excludes large SVG directories and generated artwork indexes; its matches are not proof of active use, and it cannot identify every external Study Guide or browser-storage consumer. Preserve `docs/Drawings/` and `docs/Feedback/` public URL identities, catalogue `sourceUrl` references, composition `data-source` references, browser saved edits/status and legacy script entrypoints unless a separately verified migration covers every consumer. Use [Organized Folders](Organized%20Folders%20v1.md) for source/mirror ownership and [Shared release instructions](../Documentation/Integration/CLAUDE%20Release.md) for cross-site verification. Historical audit snapshots are evidence, not the current source of truth.

## Repeatable dependency and publication verification

Run from the repository root against the latest checked-out `main`:

```sh
python3 "docs/Audit Dependencies v1.py" --json dependency-audit.json
python3 "docs/Prepare Library v1.py" --check
python3 "docs/Regression Library v1.py" --local
```

For a full release, also use `Maintenance/Browser Library v1.py` for browser-based Drawing Library checks and `Maintenance/Study Guide Library Link v1.py` for the separate Study Guide integration. `docs/Regression Library v1.py --live` compares deployed bytes and is meaningful only after the corresponding GitHub Pages deployment finishes. Verify the exact deployed revision, not merely a successful commit or queued workflow. Browser smoke tests use isolated storage and do not prove the owner's saved edits or every artwork mapping. Check cross-repository consumers before changing SVG paths, catalogue identities or stored browser keys. Refer to [shared release instructions](../Documentation/Integration/CLAUDE%20Release.md) for the complete release contract.

## Folder authority quick map

| Location | Responsibility | Edit authority |
|---|---|---|
| `Drawings/`, `Feedback/` | Stable public SVG source paths | Canonical SVGs; edit here |
| `Artwork/`, `Artwork Index/` | Generated public SVG copies and tracked browse indexes | Generated/navigation output; do not independently edit SVG copies |
| `Composition Templates/`, `Feedback Templates/` | Original template locations | Canonical template sources |
| `Templates/Composition/`, `Templates/Feedback/` | Organized template copies | Generated mirrors; do not independently edit |
| `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Workshops/` | Organized runtime and supporting copies | Generated mirrors; Library originals under `docs/`, Workshop source under `Applications/Exposure Therapy Workshop/` |

This is a path-ownership map, not a migration instruction. The two template pairs are intentional canonical-to-mirror relationships, not duplicate authorities. See [Organized Folders](Organized%20Folders%20v1.md) for exact file mappings. Preserve published paths and browser identities.

## Generated runtime and artwork compatibility URLs

The application loads `App/` and `Catalogues/` URLs; the full generated site also serves `Artwork/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/`. These are produced by the isolated build, not tracked duplicate files. Run `python3 "docs/Prepare Library v1.py" --write` and `--check` for source preparation. Run `python3 "docs/Build Library Site.py" --output _library-stage` to generate a clean local preview and verify mirror parity. Reinstall the managed Git pre-commit hook using `--install-hook` in existing clones; it stages only canonical browse indexes. No GitHub mirror URLs are used as editing sources.

## Artwork navigation

[Browse the complete SVG index](Artwork%20Index/README.md). The category indexes link directly to canonical paths in `Drawings/` and `Feedback/`; Feedback is divided into numeric ranges of 50 original Purple Book questions. Index counts reflect SVG paths, not finished artwork. The standard `Prepare Library v1.py --write` now refreshes this index before regenerating mirrors, and `--check` rejects stale pages. For a targeted browse-only repair, use `python3 "docs/Artwork Index/Refresh Index.py" --write` or `--check` from the repository root. The index generator does not edit artwork, catalogues, IDs or runtime mirrors. For a local read-only dependency inventory, run `python3 "docs/Inventory Library v1.py"`.

**Project orientation:** [Claude Code repository guide](../CLAUDE.md) is the single repository-level Claude entry point, including NCE People, Feedback, All Answers and People by Question context. [Drawing Library AGENTS.md](AGENTS.md) contains task-specific navigation and editing guidance. These are reference files, not a request to load all linked resources at startup.

This directory contains the live page and the canonical source for the drawing library.

## Permanent repair rule

Permanent changes must be made to the relevant files in this directory and committed to GitHub. The page structure lives in [index.html](index.html), styles in [Library Styles v1.css](Library%20Styles%20v1.css), catalogue records in [Library Catalogue v1.js](Library%20Catalogue%20v1.js), [People Catalogue v1.js](People%20Catalogue%20v1.js), and [Feedback Catalogue v1.js](Feedback%20Catalogue%20v1.js), and site behaviour in [Library App v1.js](Library%20App%20v1.js). SVG artwork lives in Drawings and Feedback. Do not treat edits stored in browser local storage as permanent source changes. Browser-local edits are local previews only.

After a repair is committed, refresh the live page after GitHub Pages has finished publishing the commit.

### SVG filenames

Feedback filenames include the Purple Book question number and concept. All Answers filenames may include a question number. Name other SVGs for their subject, such as the theory or concept, etymology word, or people/topic shown. Keep an asset-type suffix only when it helps distinguish the SVG, such as `-etymology`, `-knowledge`, `-people`, or `-feedback`. Question placement in the app comes from separate metadata, not the filename.

## Reference: detailed edit-to-live workflow (not an additional gate)

See [Drawing Library publication and verification](Publication%20and%20Verification.md#reference-detailed-edit-to-live-workflow-not-an-additional-gate).

## One-pass edit → live verification contract

See [Drawing Library publication and verification](Publication%20and%20Verification.md#one-pass-edit-live-verification-contract).

## Reference: live page and GitHub Pages publication

See [Drawing Library publication and verification](Publication%20and%20Verification.md#reference-live-page-and-github-pages-publication).

## Local checks

From a complete repository checkout, run `python3 "docs/Check Library v1.py"` to check catalogue references, duplicate filenames, and SVG syntax. Node.js is required to read the catalogue. Run the site through a local web server when testing changes because the browser loads SVG files separately.

## Blank Feedback coverage

The 1,100 original Purple Book questions each have four answer options. The original 120 question families (491 authored SVG files at the documented blank-generation baseline) were preserved when the additional blanks were created. For the other 980 question families, 3,920 blank 163 × 204 SVG cards are stored in `Feedback/` as `Purple Book N - Option A - Feedback.svg` through Option D. The `Blank Feedback Catalogue v1.js` file registers these as `artworkStatus: 'blank'`; the site loads it before `Library App v1.js`. Do not mistake blank placeholders for completed teaching art. The 120 pre-existing question families are deliberately excluded even if their existing file counts differ from four; audit those separately before generating additional options. Re-running generation must not overwrite existing SVGs.

## Blank Feedback template correction

The generated 3,920 Option A-D placeholders use only the established Feedback card frame and divider: a 180 × 190 SVG viewBox, translated/scaled 163 × 204 inner frame with radius 11, and horizontal divider at the existing position. No additional dashed boxes, decorative panels, titles, subtitles or explanatory artwork. Existing authored cards are preserved.

## Reusable All Answers composition (design target)

The reuse method now exists: live source slots, filled by the library page when it loads. Technical details and current limitations are in [Job 2 extended context](../Documentation/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md#operational-source-map), operational source map. [Job 2](../Documentation/Claude%20Jobs/CLAUDE%20Job%202.md) is the short plan. The six existing All Answers SVGs do not use it yet.

The six existing All Answers SVGs are standalone, not live embeddings. The goal is to compose unchanged canonical SVGs from Feedback, Theory & Concepts and People, with separate relationships and labels, so editing a source asset updates its presentations. Test Q4 Kinds of Information without reshaping source cards and Q5 Parenting Styles using a Theory & Concepts visual. Preserve the flagship first-six NCE learning sequence as a portfolio demonstration. Use the Study Guide Knowledge Web, pedagogy profile and Triangle Colour System before implementing. Do not claim this design is already implemented.

## Visible Feedback catalogue and unfinished scaffolds

The live Drawing Library lists authored Feedback records, not the 3,920 generated blank Option A-D placeholder records. The blank SVG files and their catalogue remain in the repository as unfinished scaffolds, but they are not shown as teaching cards. For example, `Purple Book 147 - Option C - Feedback.svg` is a blank frame, not an authored explanation. The established stop-sign template applies to categorically wrong practices, while paired concepts and combined answer choices may be better represented by reusable concept cards rather than a literal one-card-per-letter structure. See the root [CLAUDE.md](../CLAUDE.md) for the design decisions; no new work is implied by reading them.


## One-source editing and synchronization

**Canonical editing sources:** existing `docs/Drawings/`, `docs/Feedback/`, and the original Library files directly under `docs/` (catalogues, app, CSS, mappings, utilities and templates), plus the [canonical Library builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) and [canonical Workshop application source](../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html). These remain the only files to edit. `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/` and `docs/Workshops/` are generated organizational mirrors. The site loads generated runtime copies; canonical source becomes live only after the workflow builds and deploys them. The original public asset URLs remain valid.

For the standard path, use `python3 "docs/Prepare Library v1.py" --write` and then `python3 "docs/Prepare Library v1.py" --check`, as specified below. For targeted diagnostics, `Sync Library v1.py` and `Sync Artwork v1.py` accept `--check --root _library-stage`; `Check Library v1.py` validates canonical references.

Commit canonical files and refreshed browse indexes only; the workflow generates compatibility copies. The `Verify canonical library sources` pull-request workflow rejects stale copies and missing catalogue links. The `Card Links v1.py` rename/replace operation invokes source preparation automatically after a successful change. Other edit routes require the commands above; there is no claim of automatic GitHub-to-Pages propagation without a commit and deployment. Do not move or rename the legacy SVG URLs until external Study Guide consumers and saved browser edits have passed integration testing.

## Reference: one-command edit preparation and regression gates

For any change to canonical artwork, application code, catalogues, mappings, templates or workshop files, run `python3 "docs/Prepare Library v1.py" --write` before committing. This one command refreshes the canonical browse index and verifies catalogue references; the isolated site builder verifies mirror byte parity, and checks the syntax of the five JavaScript source files. To verify without modifying files, use `python3 "docs/Prepare Library v1.py" --check`. The command never stages, commits, pushes or deploys changes. Review the resulting diff, commit the canonical and mirror edits together, then merge and verify GitHub Pages.

The Verify canonical library sources workflow rejects tracked generated copies, builds a clean isolated site and deliberately corrupts one support copy and one artwork copy to prove the staged validators reject stale content.

### Mirror verification limits

`Build Library Site.py` generates compatibility copies into a new staging directory, validates them, and leaves the source checkout untouched. In source preparation, never recreate or commit mirrors. The staged copies are generated from exactly one canonical source each.

# My Drawing Library

> **Agent entry point:** Identify the task and canonical owner here first. Follow only the relevant linked procedure; do not load the entire repository or treat historical incident notes as instructions for unrelated work. **Source committed is not live verified.**


## Reader acceptance test

For an artwork request, use the [task router](#task-router-where-to-go-next) to identify the editable SVG and its canonical owner, then trace its consuming gallery or website route. Confirm that the edited file is the source actually loaded by the destination, not a historical duplicate. For a standalone Triangle object, switch to the [public Triangle owner](../Applications/Triangles/README.md) rather than editing a rendered gallery copy. A passing test records source identity, consumer identity, actual rendered verification and whether a separate publication action remains.

## Reading order and authority

1. **Locate a task:** use [task router](#task-router-where-to-go-next) and [site roles](#site-roles-and-direct-links).
2. **Trace editable sources:** use [folder authority](#folder-authority-quick-map) and the [Drawing Library Knowledge Web](Drawing%20Library%20Knowledge%20Web%20v1.md); public Triangles 3D edits belong to the [Triangles source](../Applications/Triangles/README.md), not an SVG mirror.
3. **Verify a change:** use [one-pass edit-to-live verification](#one-pass-edit--live-verification-contract) and the [Pages workflow](../.github/workflows/publish-drawing-library.yml). Source commit and live publication are different states.
4. **Consult historical cases only for diagnosis:** [Defence delivery](#historical-case-study-triangle-defence-delivery-gate-2026-12-30) and [cache regression](#historical-case-study-drawing-library-asset-replacement-and-cache-regression-2026-12-28) are evidence, not live incident reports.

## Site roles and direct links

| Site | Job | Controls | Canonical owner |
|---|---|---|---|
| [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | **Primary presentation and display application** | Full Triangle navigation, model display, geometry, animation, keyboard interaction and [OBS display](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1) | [Personal-Tools Triangles application](../Applications/Triangles/) |
| [My Drawing Library v2](https://thytabakman-jpg.github.io/Personal-Tools/) | **Inspect SVG artwork for all learning guides** | Canonical educational SVG catalogue, search and review, including Feedback, Theory & Concepts, People, Etymology and Triangle Learn/Explore/Compare artwork | [Personal-Tools canonical Drawings](Drawings/) and [Feedback](Feedback/), plus original app/catalogue files in `docs/` |
| [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) ([Terminal Objects](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html?category=Terminal+Objects)) | **View the same canonical interactive Triangle artwork in a dedicated inspection interface** | Individual object inspection, filtering, rotation and review; no separate 3D artwork authority | Qualified [Triangle component](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/component.html) from Personal-Tools; [Gallery template](../Applications/Triangle%20Gallery/Triangle%20Gallery.template) and [presentation CSS](../Applications/Triangle%20Gallery/Triangle%20Gallery%20Presentation.css) in Personal-Tools |

**Responsibility:** [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) is the parent *presentation application*, not the editing source for Study Guide SVGs. [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) is the inspection and review workspace for educational SVG artwork across **all** learning guides, including Triangle Learn, Explore, Compare, Etymology and People SVGs. Those educational SVG categories belong in the Library; they are not redundant with the 3D viewer. [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) is an alternate inspection interface for the **same canonical Triangle renderer and artwork** presented by Interactive Triangles, not a separate 3D asset collection. Public Triangle geometry, animation and visual object edits occur in Personal-Tools, then reach both views through a qualified, revision-consistent release. Do not create or preserve inferior 3D recreations as alternate authorities. Audit obsolete Library 3D duplicates and their references before removing them; preserve educational SVGs and saved data. Preserve all three sites and their URLs.

**Current versus intended navigation (do not confuse them):** **Source implementation committed; live verification pending:** [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/) now links directly to the [Triangle Gallery](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) instead of loading [the former embed](App/Triangle%20Animated%20Gallery.js) from [index.html](index.html). The [Gallery builder](../Applications/Triangle%20Gallery/Build%20Triangle%20Gallery.py) injects links back to the Library and onward to [Interactive Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) without changing qualified renderer bytes. These changes are **not confirmed live** until Pages publication and browser verification. Keep the [Interactive Triangles site](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) and [OBS view](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/?obs=1) unchanged. A README edit does not deploy this navigation change.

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

The sections below retain their detailed commands, checks and historical evidence. Use the task router above to select the relevant section rather than executing every procedure in sequence.

**Current publishing contract:** GitHub Pages uses the [Publish Drawing Library workflow](../.github/workflows/publish-drawing-library.yml). Git tracks canonical SVGs, support originals, navigation indexes and entry-point guides. The [canonical site builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) (also callable through the [legacy command path](Build%20Library%20Site.py)) generates compatibility files into an isolated site directory. The public Pages URLs are preserved; generated copies are not Git editing locations. Run `python3 "docs/Prepare Library v1.py" --write` and `--check` on source; commit only canonical edits and updated browse indexes.

## Native Gallery presentation: current implementation and pending navigation change

The native Triangle renderer release in `docs/Triangles/` is immutable and qualified from Personal-Tools source.
`Applications/Triangle Gallery/Build Triangle Gallery.py` validates the original release receipt and all three
artifact hashes **before** installing the public Gallery. The public `Triangle Gallery.html`
then links `Applications/Triangle Gallery/Triangle Gallery Presentation.css` for layout-only adjustments.
This stylesheet is owned by Personal-Tools and does not alter the qualified
`docs/Triangles/gallery.html` or `release.json`. The existing pinned
`Applications/Triangle Gallery/Triangle Gallery.template` remains part of the private renderer build;
changes to its script or structural contract still require a new qualified release.

**Historical embed implementation (no longer loaded by the Library index):** [Triangle Animated Gallery.js](App/Triangle%20Animated%20Gallery.js) previously
marks its same-origin Gallery frame `embedded-gallery` on narrow screens to
hide duplicated internal navigation. The Library remains the educational SVG inspection workspace; the dedicated Gallery provides its own Triangle object navigation and search. Verify the Library-to-Gallery link, Gallery-to-Library return link and standalone mobile Gallery after publication. **Replacement navigation is committed in source but not live-verified.** The embed code remains as an unused compatibility file; do not delete it without a dependency audit.

## Standalone Triangles publication route

**Scope:** The standalone Triangle website is hosted at https://thytabakman-jpg.github.io/Personal-Tools/Triangles/ and uses the generated release files in [`docs/Triangles/`](Triangles/). Canonical source is in [Personal-Tools Triangles](../Applications/Triangles/). ICC-System retains only the private Study Guide compatibility copy. The combined Study Guide ChatGPT Sites publisher is **not** a standalone Triangle publication route.

**Build and release:** Use the [canonical standalone build procedure](../Applications/Triangles/README.md#start-here-change--live-website) to generate and qualify all four files on a clean Personal-Tools revision through authorized local Python/Node or private self-hosted Windows. The [Publish Drawing Library workflow](../.github/workflows/publish-drawing-library.yml) publishes these files but does not regenerate Triangle runtime. Verify the public-data gate, exact release manifest and hashes, then open a Personal-Tools PR; after merge, verify the live URL and OBS Browser Source. Do not edit generated HTML as canonical source.

**Independence contract:** Editing, building, testing, hosting and OBS operation for standalone Triangles must not depend on ChatGPT Sites, ChatGPT Library, ChatGPT APIs, or a ChatGPT publication approval. Keep Study Guide source, website and learner data unchanged during standalone publication.

## Historical case study: Triangle Defence delivery gate (2026-12-30)

**Not live-verified.** The six-response Defence source was committed in ICC-System at `89df74a85bb4d4e8e612c4dcd65a3db5539237db`, after the current Drawing Library animated-gallery integration (`9c51d0d48833e50ffb8872dfe30fbae4b52bf420`). Source implementation is not a Drawing Library delivery.

The dependency direction is **Personal-Tools canonical Triangle renderer -> qualified public `Triangles/index.html` and `Triangles/component.html` -> native Drawing Library gallery -> Pages live verification**. `docs/Triangles/` contains only generated, qualified public release artifacts with `release.json` recording their exact hashes and canonical source revision. `Applications/Triangle Gallery/Build Triangle Gallery.py` verifies the matching source revision, UI template and artifact bytes, then installs the gallery at the existing `Triangle Gallery.html` URL. The Study Guide remains a separate consumer; the gallery no longer extracts its HTML. Regenerate the complete qualified release in Personal-Tools after changing the renderer or the public UI template; do not edit generated artifacts or copy private source wholesale.

Completion evidence requires all of the following, recorded with exact source and deployed revisions: (1) six distinct Fight, Flight, Freeze, Submission, Avoidance and Guarding animations pass full integrated application qualification; (2) authorised standalone Triangles release is live and its public geometry includes the six-response renderer, with Study Guide regression preserved; (3) regenerated Triangle Gallery selects the matching revision-pinned native component; (4) Drawing Library Pages is published; (5) a live browser check opens **Triangle Gallery > Terminal Objects > Defence**, confirms all six are simultaneously visible, independently moving locally within the shared floating frame, and verifies rotation, pause, reset and reduced-motion behaviour. A successful commit, unit test, build, queued workflow or stale gallery is not a substitute for the final live check.

If publication or verification is blocked, record the specific blocker and keep status **NOT DELIVERED**. This cross-repository delivery gate supplements the shared release ledger in [Shared release instructions](../Documentation/Integration/CLAUDE%20Release.md).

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

## Reference: repeatable edit-to-live workflow

**Single entry point for preparation:** `python3 "docs/Prepare Library v1.py" --write` refreshes the browse indexes and runs source checks. Follow with `python3 "docs/Prepare Library v1.py" --check` for a read-only parity check. Optionally install the local pre-commit guard once per clone using `--install-hook`; it does not install remotely. Review the generated diff and stage canonical and index files together. The [one-pass contract below](#one-pass-edit--live-verification-contract) governs integration and release; there is no second publishing mechanism.

**After integration:** The Publish Drawing Library workflow builds the `main:/docs` source in staging and publishes to GitHub Pages. A successful Pages workflow triggers [live byte-comparison verification](../.github/workflows/verify-library-live.yml) and [isolated desktop/mobile browser regression](../.github/workflows/browser-library.yml). The [canonical source verification workflow](../.github/workflows/verify-library-sources.yml) checks mirror parity on `main` and pull requests. A cancelled or queued Pages run, a failed check, or an unverified visual means `SOURCE COMMITTED; LIVE UNVERIFIED`, not completion. Confirm the actual current Pages deployment and both downstream results before reporting `LIVE VERIFIED`. Tests can complete after later commits; match the tested revision to the requested change and verify current live content.

**Scope:** This workflow does not edit source cards automatically, merge conflicting branches, install hooks on other computers, or prove visual/pedagogical quality from byte comparisons alone. Preserve stable catalogue IDs, versioned asset URLs, browser-saved edits and canonical source paths. Use only authorized free computing for Actions and local tests.

## One-pass edit → live verification contract

**Owner-facing result:** Once the edit is live and verified, reply with one sentence: “Check [exact item] in [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/).” If live verification fails, report the exact blocker instead of telling the owner to inspect an unverified change.

1. **Scope:** Identify the requested card, catalogue ID, current canonical SVG, mirrors, source links and neighbouring accepted work. Preserve unrelated content and the owner's browser-saved data.
2. **Edit:** Change canonical files only. For replacements, update the card's stable SVG `?v=` cache key; for catalogue changes, update the static catalogue-script version in `docs/index.html`. Do not use runtime timestamps or browser-storage resets as a publication workaround.
3. **Prepare and test:** Run `python3 "docs/Prepare Library v1.py" --write` and `python3 "docs/Prepare Library v1.py" --check`, inspect the diff, verify SVG parsing/rendering and intended catalogue order. Route applicable Actions tests to authorized free computing; confirm `runs-on` and online status.
4. **Integrate:** Merge the verified work into authoritative `main` without a repeat merge-permission question. Resolve conflicts without discarding unrelated changes; record the exact resulting commit SHA.
5. **Publish:** Confirm GitHub Pages source mode and that the Pages deployment completed for the integrated revision. A merge, successful workflow test, or changed cache key alone is not publication.
6. **Verify:** Compare served `index.html`, versioned catalogue JavaScript, referenced SVG bytes and the actual normal Combined People view against `main`. Confirm the changed card appears, deleted cards do not, and existing items still work.
7. **Report:** If live verified, issue the single-sentence “Check” response. Otherwise report `SOURCE COMMITTED; LIVE UNVERIFIED` with the failing layer and evidence, and continue diagnosis where tools allow.

This checklist governs the normal iteration loop. The detailed diagnosis and asset-integrity rules below remain authoritative.

## Reference: live page and GitHub Pages publication

**Execution order:** The [one-pass contract](#one-pass-edit--live-verification-contract) is the sole ordered checklist. The details below are troubleshooting references, not another sequence to execute independently.

**Cross-site boundary:** Personal-Tools `main:/docs` is the authoritative Drawing Library source, not the Study Guide's bundled source. The Study Guide lives in `ICC-System` `main:/Projects/Study Guide/` and publishes through a separate ChatGPT Sites process. Editing a Drawing Library SVG or catalogue does **not** automatically update a separately embedded or answer-linked Study Guide component. Trace the Study Guide's actual content mapping, admission, component-release and publication path before claiming cross-site parity. A Drawing Library Pages deployment is not evidence that the Study Guide site changed.

**This is a GitHub Pages website, not a ChatGPT Sites deployment.** The authoritative source is [Personal-Tools `main`](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs), directory `/docs`; the destination is [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/). The Study Guide's ChatGPT Sites release procedure does not apply here.

1. Follow the one-pass contract above, including canonical edits, preparation, self-hosted checks and source-link preservation.
2. Commit to `main` after checking applicable workflow triggers and runner policy. A commit is **source integration**, not proof of a published page. The Publish Drawing Library workflow publishes automatically after a validated main push; there is no separate ChatGPT publication step.
3. Inspect [Pages settings](https://github.com/thytabakman-jpg/Personal-Tools/settings/pages) to verify the actual publishing source, and [Actions](https://github.com/thytabakman-jpg/Personal-Tools/actions) for the Pages build/deployment outcome. GitHub Pages can use a GitHub Actions workflow even for branch-based publication. Do not assume the absence of a workflow run means the site is current.
4. **Important:** Commit messages containing `[skip ci]` or related skip instructions may suppress workflow execution. An automation-token push can also fail to trigger a Pages build. When a commit is not published, diagnose its trigger, actor, Pages configuration, and build status before claiming a live update. Never manufacture a no-op commit; inspect `runs-on` and route any rerun or dispatch to authorized free computing. Use an authorized free runner, including a standard GitHub-hosted runner for a public repository or the owner's computer.
5. Once publishing completes, refresh the live site and directly compare the served SVGs and catalogue with the intended `main` files. Browser caching can hide changes; use a fresh load or a cache-busting URL for verification. Record exact source commit, publication evidence, live paths checked, and any unresolved mismatch.

### GitHub Pages publishing contract and diagnosis

**Site type:** GitHub Pages static site. **Expected source:** GitHub Actions (Publish Drawing Library), building from `main:/docs`; verify the *actual* configured source in [Settings → Pages](https://github.com/thytabakman-jpg/Personal-Tools/settings/pages) before concluding it is deployed. **Entry point:** `docs/index.html`. **URL:** https://thytabakman-jpg.github.io/Personal-Tools/. This is not the Study Guide's ChatGPT Sites release. Do not invoke a ChatGPT Sites deployment or create a second website.

GitHub offers two Pages source modes: **Deploy from a branch** (choose branch and `/docs` in Pages settings) and **GitHub Actions** (custom deployment workflow). Even branch-based Pages publishing is represented by an Actions deployment run. A commit to `main` alone does **not** establish the deployed revision. GitHub's official [publishing-source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) explain both modes. Branch publication can fail to trigger when the pusher lacks a verified email or when the commit was made by an Actions workflow's `GITHUB_TOKEN`. Check [Actions](https://github.com/thytabakman-jpg/Personal-Tools/actions) and the Pages configuration rather than guessing. Publication can take up to ten minutes under normal circumstances; a longer delay calls for diagnosis, not repeated speculative edits.

**Mandatory completion gate:** A successful GitHub contents-API write, a changed cache-busting parameter, or a source-only check is **not** a published update. Before telling the user to look for a newly created or deleted card, establish the actual Pages source mode and deployment run, verify the served `index.html` and catalogue contain the change, and verify the referenced SVG renders. If live inspection is inaccessible, explicitly report **SOURCE COMMITTED; LIVE UNVERIFIED**, do not imply the user can already see it, and do not offer a cache-busting link as a substitute. If the user reports the card missing, investigate deployment and loaded HTML/catalogue/app resources before altering the SVG artwork. Do not make speculative source edits or trigger an unverified runner merely to force publication; diagnose the failing layer first.

**Catalogue/card verification details within the one-pass contract:**

1. Identify all affected catalogue entries and actual `sourceUrl` assets. Distinguish `combined-people-q1-pick.svg` from `combined-people-q1-v6.svg`; preserve the named keeper(s). Search app, composition and catalogue references before deleting any SVG. Remove unwanted catalogue entries *and* unreferenced assets in a coordinated change; leave canonical source People cards untouched.
2. Verify the local catalogue contains exactly the intended visible items, and that every remaining referenced SVG exists and parses. Use `docs/Check Library v1.py` and a browser render where available. The app uses `LIBRARY_DRAWINGS` from `docs/Library Catalogue v1.js` and renders one card for each item. A stale catalogue referencing a deleted SVG displays a title/empty or broken preview.
3. The catalogue script is loaded by `docs/index.html` with a versioned `?v=` parameter. Update that **script reference** when changing the catalogue. A `?refresh=` on the outer page URL is not a substitute for verifying the actual served catalogue, and script cache invalidation is not a substitute for publishing.
4. Commit the verified source change to the intended branch after checking workflow triggers and runner costs. Inspect the actual Pages source configuration, the resulting Pages workflow/deployment and any errors. **Run or rerun workflows using authorized free computing**, even for public repositories; read `runs-on` and trigger conditions first. No extra manual ChatGPT publication step exists for this Actions-based Pages site.
5. Inspect the live site's served `index.html`, its catalogue script URL and content, and the retained SVG URLs. Compare the live catalogue's exact Question 1 entries to the repository and verify images render, not just their titles. Record source SHA, Pages deployment result and observed live behaviour. If direct live inspection is unavailable, say **LIVE UNVERIFIED**, even if commits succeeded.

**Troubleshooting decision:** Old titles plus blank previews can indicate a stale catalogue, missing SVGs, incorrect asset URLs or browser caching; establish *which* by inspecting served resources. Old `index.html` points to a deployment/source problem; current HTML with old catalogue suggests script caching or stale deployment of that asset; current catalogue with missing SVGs suggests broken paths or partial publishing; current files with stale visual results suggest browser state or caching. Do not delete more artwork, fabricate a deployment, or keep changing cache keys until the failing layer is identified.

**Current Q1 intended inventory:** only `combined-people-q1-question.svg` (Combined Front Runner). The V1, V2, V3, V6 and Pick: Timeline to Scale candidates were removed. A source commit alone is not evidence that the public site reflects that inventory.

### Combined People verification

The current first-three question compositions include [Q1](Drawings/combined-people-q1-question.svg), the [Q2 Combined Front Runner](Drawings/combined-people-q2-v3.svg), and the retained Q3 options: [V1 Original Tidied](Drawings/combined-people-q3-v1.svg), [V5 Question First](Drawings/combined-people-q3-v5.svg), [V6 True Time Scale](Drawings/combined-people-q3-v6.svg), and [Pick: Shared Method](Drawings/combined-people-q3-pick-a.svg). The superseded `combined-people-q2-question.svg` was deleted; never restore its catalogue entry as the default. Verify all three appear under Combined People, retain their linked source People cards and conceptual relationships, and match the latest accepted `main` content. The older `review/combined-people-three-compositions` branch diverges from `main`; do not merge its older SVGs wholesale or reintroduce the Q1 referral panel. If Pages is delayed or blocked, label the live state **UNVERIFIED**, not published.

**Release ownership:** [Shared release process](../Documentation/Integration/CLAUDE%20Release.md) owns publication and live verification across sites. Job 6 owns dinosaur artwork and catalogue work, not deployment. Drawing Library publication uses GitHub Pages; Dot's native ChatGPT Sites procedure applies only to the Study Guide.

## Legacy standalone All Answers components (not live references)

These are **copied internal SVG groups**, not live source slots. Copying a `<g>` creates an independent snapshot: later changes to the original do not propagate. Live source slots are available for reusable compositions. Job 2 records the completed cross-application live-link checks for its tested scope; exported snapshots remain independent, and the six standalone All Answers compositions have not been converted.

Each of the six All Answers SVGs contains stable, non-transforming `<g>` wrappers around its major visual components. Search the relevant SVG file for a component ID such as `aa-q4-sem-example` to find the exact source block. The wrapper keeps the original elements in their existing order and coordinate system, so these IDs organize the source without changing the artwork.

Copy a complete component `<g>` when reusing it. Check the copied block for references such as `url(#marker-id)`; if present, copy the matching definition from that SVG's `<defs>` as well. Keep the source SVG's viewBox or adapt it only when placing the component into a different canvas.

### Question 3: current All Answers source

The current Q3 All Answers composition is [Find Common Therapeutic Ground](Drawings/all-answers-q3-find-common-therapeutic-ground.svg). The former description of ten `q3-*` panels in `docs/index.html` is historical and does **not** match the current page or current Q3 SVG. Inspect the actual SVG and its IDs when reusing components; do not rely on the old panel names.

## Local checks

From a complete repository checkout, run `python3 "docs/Check Library v1.py"` to check catalogue references, duplicate filenames, and SVG syntax. Node.js is required to read the catalogue. Run the site through a local web server when testing changes because the browser loads SVG files separately.

## Blank Feedback coverage

The 1,100 original Purple Book questions each have four answer options. The original 120 question families (491 authored SVG files at the documented blank-generation baseline) were preserved when the additional blanks were created. For the other 980 question families, 3,920 blank 163 × 204 SVG cards are stored in `Feedback/` as `Purple Book N - Option A - Feedback.svg` through Option D. The `Blank Feedback Catalogue v1.js` file registers these as `artworkStatus: 'blank'`; the site loads it before `Library App v1.js`. Do not mistake blank placeholders for completed teaching art. The 120 pre-existing question families are deliberately excluded even if their existing file counts differ from four; audit those separately before generating additional options. Re-running generation must not overwrite existing SVGs.

## Blank Feedback template correction

The generated 3,920 Option A-D placeholders use only the established Feedback card frame and divider: a 180 × 190 SVG viewBox, translated/scaled 163 × 204 inner frame with radius 11, and horizontal divider at the existing position. No additional dashed boxes, decorative panels, titles, subtitles or explanatory artwork. Existing authored cards are preserved.

## Reusable All Answers composition (design target)

The reuse method now exists: live source slots, filled by the library page when it loads. Technical details, test results and limitations are in [Job 2 extended context](../Documentation/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md#operational-source-map), operational source map. [Job 2](../Documentation/Claude%20Jobs/CLAUDE%20Job%202.md) is the short plan. The six existing All Answers SVGs do not use it yet.

The six existing All Answers SVGs are standalone, not live embeddings. The goal is to compose unchanged canonical SVGs from Feedback, Theory & Concepts and People, with separate relationships and labels, so editing a source asset updates its presentations. Test Q4 Kinds of Information without reshaping source cards and Q5 Parenting Styles using a Theory & Concepts visual. Preserve the flagship first-six NCE learning sequence as a portfolio demonstration. Use the Study Guide Knowledge Web, pedagogy profile and Triangle Colour System before implementing. Do not claim this design is already implemented.

## Visible Feedback catalogue and unfinished scaffolds

The live Drawing Library lists authored Feedback records, not the 3,920 generated blank Option A-D placeholder records. The blank SVG files and their catalogue remain in the repository as unfinished scaffolds, but they are not shown as teaching cards. For example, `Purple Book 147 - Option C - Feedback.svg` is a blank frame, not an authored explanation. The established stop-sign template applies to categorically wrong practices, while paired concepts and combined answer choices may be better represented by reusable concept cards rather than a literal one-card-per-letter structure. See the root [CLAUDE.md](../CLAUDE.md) for the design decisions; no new work is implied by reading them.


## Historical case study: Drawing Library asset replacement and cache regression (2026-12-28)

The verified Question 2 Combined People repair is on `main` at commit `cb5dacce4d113357db43e54b8dad305b418a9e0d` (PR #24). The user confirmed the replacement became visible. Preserve this working mechanism when modifying catalogue, app, or SVG files:

1. `docs/index.html` loads `Catalogues/Library Catalogue v1.js` and `App/Library App v1.js` with explicit static versioned query strings, in that order. Do not restore runtime `document.write` with `Date.now()` or introduce ad hoc Q2 visibility overrides.
2. When replacing an existing SVG without renaming it, update that card's `sourceUrl` in `docs/Library Catalogue v1.js` with a NEW stable version query (for example `Drawings/example.svg?v=revision-2`). Replacing file bytes alone can leave a cached old preview.
3. When adding or changing catalogue entries, verify unique numeric IDs, correct category and question, source URL, search/status behaviour and the normal Combined People view. Avoid overriding user filters or localStorage deletion state to force a card visible.
4. Bump the static catalogue script version when catalogue contents change, and the app script version when app code changes. Keep both tags valid and loadable; validate JavaScript syntax and referenced SVG paths.
5. Confirm the actual GitHub Pages build for the merged `main` commit completes successfully, then compare the published page, scripts and SVG against the commit and check the normal UI. A successful merge alone is not publication. Run the applicable Actions workflow using authorized free computing.
6. When the live view disagrees with GitHub, inspect HTML, catalogue, app script, SVG URL and browser cache separately before changing artwork, removing entries or adding special-case rendering logic. Retain unrelated working code and documentation.

This is a preventive regression procedure, not proof that every future cache or deployment problem is impossible.

## One-source editing and synchronization

**Canonical editing sources:** existing `docs/Drawings/`, `docs/Feedback/`, and the original Library files directly under `docs/` (catalogues, app, CSS, mappings, utilities and templates), plus the [canonical Library builder](../Applications/Drawing%20Library/Build%20Library%20Site.py) and [canonical Workshop application source](../Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html). These remain the only files to edit. `docs/Artwork/`, `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/` and `docs/Workshops/` are generated organizational mirrors. The site loads generated runtime copies; canonical source becomes live only after the workflow builds and deploys them. The original public asset URLs remain valid.

For the standard path, use `python3 "docs/Prepare Library v1.py" --write` and then `python3 "docs/Prepare Library v1.py" --check`, as specified below. For targeted diagnostics, `Sync Library v1.py` and `Sync Artwork v1.py` accept `--check --root _library-stage`; `Check Library v1.py` validates canonical references.

Commit canonical files and refreshed browse indexes only; the workflow generates compatibility copies. The `Verify canonical library sources` pull-request workflow rejects stale copies and missing catalogue links. The `Card Links v1.py` rename/replace operation invokes source preparation automatically after a successful change. Other edit routes require the commands above; there is no claim of automatic GitHub-to-Pages propagation without a commit and deployment. Do not move or rename the legacy SVG URLs until external Study Guide consumers and saved browser edits have passed integration testing.

## Reference: one-command edit preparation and regression gates

For any change to canonical artwork, application code, catalogues, mappings, templates or workshop files, run `python3 "docs/Prepare Library v1.py" --write` before committing. This one command refreshes the canonical browse index and verifies catalogue references; the isolated site builder verifies mirror byte parity, and checks the syntax of the five JavaScript source files. To verify without modifying files, use `python3 "docs/Prepare Library v1.py" --check`. The command never stages, commits, pushes or deploys changes. Review the resulting diff, commit the canonical and mirror edits together, then merge and verify GitHub Pages.

The Verify canonical library sources workflow rejects tracked generated copies, builds a clean isolated site and deliberately corrupts one support copy and one artwork copy to prove the staged validators reject stale content.

### Mirror verification limits

`Build Library Site.py` generates compatibility copies into a new staging directory, validates them, and leaves the source checkout untouched. In source preparation, never recreate or commit mirrors. The staged copies are generated from exactly one canonical source each.

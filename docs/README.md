# My Drawing Library

**Project orientation:** [Claude Code repository guide](../CLAUDE.md) is the single repository-level Claude entry point, including NCE People, Feedback, All Answers and People by Question context. [Drawing Library AGENTS.md](AGENTS.md) contains task-specific navigation and editing guidance. These are reference files, not a request to load all linked resources at startup.

This directory contains the live page and the canonical source for the drawing library.

## Permanent repair rule

Permanent changes must be made to the relevant files in this directory and committed to GitHub. The page structure lives in [index.html](index.html), styles in [Library Styles v1.css](Library%20Styles%20v1.css), catalogue records in [Library Catalogue v1.js](Library%20Catalogue%20v1.js), [People Catalogue v1.js](People%20Catalogue%20v1.js), and [Feedback Catalogue v1.js](Feedback%20Catalogue%20v1.js), and site behaviour in [Library App v1.js](Library%20App%20v1.js). SVG artwork lives in Drawings and Feedback. Do not treat edits stored in browser local storage as permanent source changes. Browser-local edits are local previews only.

After a repair is committed, refresh the live page after GitHub Pages has finished publishing the commit.

### SVG filenames

Feedback filenames include the Purple Book question number and concept. All Answers filenames may include a question number. Name other SVGs for their subject, such as the theory or concept, etymology word, or people/topic shown. Keep an asset-type suffix only when it helps distinguish the SVG, such as `-etymology`, `-knowledge`, `-people`, or `-feedback`. Question placement in the app comes from separate metadata, not the filename.

## Live page and GitHub Pages publication

**This is a GitHub Pages website, not a ChatGPT Sites deployment.** The authoritative source is [Personal-Tools `main`](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs), directory `/docs`; the destination is [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/). The Study Guide's ChatGPT Sites release procedure does not apply here.

1. Edit and verify the canonical files in `docs/`. Keep current catalogue entries, original People SVGs, source references, and unrelated changes intact.
2. Commit to `main` after checking applicable workflow triggers and runner policy. A commit is **source integration**, not proof of a published page. GitHub Pages normally publishes automatically when configured to use `main` and `/docs`; there is no separate ChatGPT publication step.
3. Inspect [Pages settings](https://github.com/thytabakman-jpg/Personal-Tools/settings/pages) to verify the actual publishing source, and [Actions](https://github.com/thytabakman-jpg/Personal-Tools/actions) for the Pages build/deployment outcome. GitHub Pages can use a GitHub Actions workflow even for branch-based publication. Do not assume the absence of a workflow run means the site is current.
4. **Important:** Commit messages containing `[skip ci]` or related skip instructions may suppress workflow execution. An automation-token push can also fail to trigger a Pages build. When a commit is not published, diagnose its trigger, actor, Pages configuration, and build status before claiming a live update. Never manufacture a no-op commit, rerun or dispatch an Actions workflow without inspecting its `runs-on` and obtaining explicit task-specific permission for any GitHub-hosted runner minutes. A verified self-hosted/no-hosted-minutes route is preferred.
5. Once publishing completes, refresh the live site and directly compare the served SVGs and catalogue with the intended `main` files. Browser caching can hide changes; use a fresh load or a cache-busting URL for verification. Record exact source commit, publication evidence, live paths checked, and any unresolved mismatch.

### Combined People verification

The current first-three question compositions are [Q1](Drawings/combined-people-q1-question.svg), [Q2](Drawings/combined-people-q2-question.svg), and [Q3](Drawings/combined-people-q3-question.svg). Verify all three appear under Combined People, retain their linked source People cards and conceptual relationships, and match the latest accepted `main` content. The older `review/combined-people-three-compositions` branch diverges from `main`; do not merge its older SVGs wholesale or reintroduce the Q1 referral panel. If Pages is delayed or blocked, label the live state **UNVERIFIED**, not published.

**Release ownership:** [Job 6](../CLAUDE%20Job%206.md) tracks publication and live verification across sites. For this Drawing Library, its publication action is GitHub Pages verification, not the Dot/ChatGPT Sites procedure reserved for the Study Guide.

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

The reuse method now exists: live source slots, filled by the library page when it loads. Technical details, test results and limitations are in [Job 2 extended context](../CLAUDE%20Job%202%20Extended%20Context.md#operational-source-map), operational source map. [Job 2](../CLAUDE%20Job%202.md) is the short plan. The six existing All Answers SVGs do not use it yet.

The six existing All Answers SVGs are standalone, not live embeddings. The goal is to compose unchanged canonical SVGs from Feedback, Theory & Concepts and People, with separate relationships and labels, so editing a source asset updates its presentations. Test Q4 Kinds of Information without reshaping source cards and Q5 Parenting Styles using a Theory & Concepts visual. Preserve the flagship first-six NCE learning sequence as a portfolio demonstration. Use the Study Guide Knowledge Web, pedagogy profile and Triangle Colour System before implementing. Do not claim this design is already implemented.

## Visible Feedback catalogue and unfinished scaffolds

The live Drawing Library lists authored Feedback records, not the 3,920 generated blank Option A-D placeholder records. The blank SVG files and their catalogue remain in the repository as unfinished scaffolds, but they are not shown as teaching cards. For example, `Purple Book 147 - Option C - Feedback.svg` is a blank frame, not an authored explanation. The established stop-sign template applies to categorically wrong practices, while paired concepts and combined answer choices may be better represented by reusable concept cards rather than a literal one-card-per-letter structure. See the root [CLAUDE.md](../CLAUDE.md) for the design decisions; no new work is implied by reading them.

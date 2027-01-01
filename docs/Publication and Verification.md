# Drawing Library publication and live verification

Operational reference for the [Drawing Library task router](README.md). Use the relevant procedure, not every section as an additional gate.

## Start with the one-pass contract

For an artwork or Library source change, use the [one-pass edit-to-live verification contract](#one-pass-edit--live-verification-contract). It is the primary workflow. The preparation notes and Pages diagnostics below explain individual steps; they are not additional gates or separate publishing mechanisms.

| Question | Relevant section |
|---|---|
| How do I prepare a canonical edit? | [Detailed edit-to-live reference](#reference-detailed-edit-to-live-workflow-not-an-additional-gate) |
| How do I integrate, publish and verify? | [One-pass contract](#one-pass-edit--live-verification-contract) |
| What if Pages is queued, cancelled or mismatched? | [Pages publication and diagnosis](#reference-live-page-and-github-pages-publication) |
| What verifies Combined People? | [Combined People verification](#combined-people-verification) |

**Evidence:** A source commit, a completed test and a live verified release are distinct states. Preserve canonical SVG paths, catalogue identities, browser-saved data and cross-site consumers.

## Reference: detailed edit-to-live workflow (not an additional gate)

**Single entry point for preparation:** `python3 "docs/Prepare Library v1.py" --write` refreshes the browse indexes and runs source checks. Follow with `python3 "docs/Prepare Library v1.py" --check` for a read-only parity check. Optionally install the local pre-commit guard once per clone using `--install-hook`; it does not install remotely. Review the generated diff and stage canonical and index files together. The [one-pass contract below](#one-pass-edit--live-verification-contract) governs integration and release; there is no second publishing mechanism.

**After integration:** The Publish Drawing Library workflow builds the `main:/docs` source in staging and publishes to GitHub Pages. A successful Pages workflow triggers [live byte-comparison verification](../.github/workflows/verify-library-live.yml) and [isolated desktop/mobile browser regression](../.github/workflows/browser-library.yml). The [canonical source verification workflow](../.github/workflows/verify-library-sources.yml) checks mirror parity on `main` and pull requests. A cancelled or queued Pages run, a failed check, or an unverified visual means `SOURCE COMMITTED; LIVE UNVERIFIED`, not completion. Confirm the actual current Pages deployment and both downstream results before reporting `LIVE VERIFIED`. Tests can complete after later commits; match the tested revision to the requested change and verify current live content.

**Scope:** This workflow does not edit source cards automatically, merge conflicting branches, install hooks on other computers, or prove visual/pedagogical quality from byte comparisons alone. Preserve stable catalogue IDs, versioned asset URLs, browser-saved edits and canonical source paths. Use only authorized free computing for Actions and local tests.

## One-pass edit → live verification contract

**Owner-facing result:** Once the edit is live and verified, reply with one sentence: “Check [exact item] in [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/).” If live verification fails, report the exact blocker instead of telling the owner to inspect an unverified change.

1. **Scope:** Identify the requested card, catalogue ID, current canonical SVG, mirrors, source links and neighbouring accepted work. Preserve unrelated content and the owner's browser-saved data.
2. **Edit:** Change canonical files only. For replacements, update the card's stable SVG `?v=` cache key; for catalogue changes, update the static catalogue-script version in `docs/index.html`. Do not use runtime timestamps or browser-storage resets as a publication workaround.
3. **Prepare and test:** Run `python3 "docs/Prepare Library v1.py" --write` and `python3 "docs/Prepare Library v1.py" --check`, inspect the diff, verify SVG parsing/rendering and intended catalogue order. Route applicable public Personal-Tools Actions tests to a suitable standard GitHub-hosted runner with free compute; confirm `runs-on` and availability.
4. **Integrate:** Merge the verified work into authoritative `main` without a repeat merge-permission question. Resolve conflicts without discarding unrelated changes; record the exact resulting commit SHA.
5. **Publish:** Confirm GitHub Pages source mode and that the Pages deployment completed for the integrated revision. A merge, successful workflow test, or changed cache key alone is not publication.
6. **Verify:** Compare served `index.html`, versioned catalogue JavaScript, referenced SVG bytes and the actual normal Combined People view against `main`. Confirm the changed card appears, deleted cards do not, and existing items still work.
7. **Report:** If live verified, issue the single-sentence “Check” response. Otherwise report `SOURCE COMMITTED; LIVE UNVERIFIED` with the failing layer and evidence, and continue diagnosis where tools allow.

This checklist governs the normal iteration loop. The detailed diagnosis and asset-integrity rules below remain authoritative.

## Reference: live page and GitHub Pages publication

**Execution order:** The [one-pass contract](#one-pass-edit--live-verification-contract) is the sole ordered checklist. The details below are troubleshooting references, not another sequence to execute independently.

**Cross-site boundary:** Personal-Tools `main:/docs` is the authoritative Drawing Library source, not the Study Guide's bundled source. The Study Guide lives in `ICC-System` `main:/Projects/Study Guide/` and publishes through a separate ChatGPT Sites process. Editing a Drawing Library SVG or catalogue does **not** automatically update a separately embedded or answer-linked Study Guide component. Trace the Study Guide's actual content mapping, admission, component-release and publication path before claiming cross-site parity. A Drawing Library Pages deployment is not evidence that the Study Guide site changed.

**This is a GitHub Pages website, not a ChatGPT Sites deployment.** The authoritative source is [Personal-Tools `main`](https://github.com/thytabakman-jpg/Personal-Tools/tree/main/docs), directory `/docs`; the destination is [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/). The Study Guide's ChatGPT Sites release procedure does not apply here.

1. Follow the one-pass contract above, including canonical edits, preparation, authorized free checks and source-link preservation. Inspect the relevant workflow's runner and costs.
2. Commit to `main` after checking applicable workflow triggers and runner policy. A commit is **source integration**, not proof of a published page. The Publish Drawing Library workflow publishes automatically after a validated main push; there is no separate ChatGPT publication step.
3. Inspect [Pages settings](https://github.com/thytabakman-jpg/Personal-Tools/settings/pages) to verify the actual publishing source, and [Actions](https://github.com/thytabakman-jpg/Personal-Tools/actions) for the Pages build/deployment outcome. GitHub Pages can use a GitHub Actions workflow even for branch-based publication. Do not assume the absence of a workflow run means the site is current.
4. **Important:** Commit messages containing `[skip ci]` or related skip instructions may suppress workflow execution. An automation-token push can also fail to trigger a Pages build. When a commit is not published, diagnose its trigger, actor, Pages configuration, and build status before claiming a live update. Never manufacture a no-op commit; inspect `runs-on` and route any rerun or dispatch to authorized free computing. For public Personal-Tools workflows, default to a suitable standard GitHub-hosted runner; use a self-hosted runner only with explicit task-specific authorization.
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

**Release ownership:** [Shared release process](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md) owns publication and live verification across sites. Job 6 owns dinosaur artwork and catalogue work, not deployment. Drawing Library publication uses GitHub Pages; Dot's native ChatGPT Sites procedure applies only to the Study Guide.

Legacy All Answers component history is preserved in [the archive](../Archive/Documentation%20History/Readme%20Evidence/Legacy%20All%20Answers%20Components.md).

## Repeatable dependency and publication verification

Run from the repository root against the latest checked-out `main`:

```sh
python3 "docs/Audit Dependencies v1.py" --json dependency-audit.json
python3 "docs/Prepare Library v1.py" --check
python3 "docs/Regression Library v1.py" --local
```

For a full release, also use `Infrastructure/Maintenance/Browser Library v1.py` for browser-based Drawing Library checks and `Infrastructure/Maintenance/Study Guide Library Link v1.py` for the separate Study Guide integration. `docs/Regression Library v1.py --live` compares deployed bytes and is meaningful only after the corresponding GitHub Pages deployment finishes. Verify the exact deployed revision, not merely a successful commit or queued workflow. Browser smoke tests use isolated storage and do not prove the owner's saved edits or every artwork mapping. Check cross-repository consumers before changing SVG paths, catalogue identities or stored browser keys. Refer to [shared release instructions](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md) for the complete release contract.

## Local checks

From a complete repository checkout, run `python3 "docs/Check Library v1.py"` to check catalogue references, duplicate filenames, and SVG syntax. Node.js is required to read the catalogue. Run the site through a local web server when testing changes because the browser loads SVG files separately.

## Reference: one-command edit preparation and regression gates

For any change to canonical artwork, application code, catalogues, mappings, templates or workshop files, run `python3 "docs/Prepare Library v1.py" --write` before committing. This one command refreshes the canonical browse index and verifies catalogue references; the isolated site builder verifies mirror byte parity, and checks the syntax of the five JavaScript source files. To verify without modifying files, use `python3 "docs/Prepare Library v1.py" --check`. The command never stages, commits, pushes or deploys changes. Review the resulting diff, commit the canonical and mirror edits together, then merge and verify GitHub Pages.

The Verify canonical library sources workflow rejects tracked generated copies, builds a clean isolated site and deliberately corrupts one support copy and one artwork copy to prove the staged validators reject stale content.

### Mirror verification limits

`Build Library Site.py` generates compatibility copies into a new staging directory, validates them, and leaves the source checkout untouched. In source preparation, never recreate or commit mirrors. The staged copies are generated from exactly one canonical source each.

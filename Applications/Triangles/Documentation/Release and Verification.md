# Triangles release and verification

**For agents entering through this document:** Use this procedure to qualify and publish the canonical standalone Triangles and Gallery release. For source ownership and editing, return to the [Triangles README](../README.md).

### Start here: change → live website

For an authorised Triangles or Gallery repository repair, the default completion route includes scoped verification, integration into `main`, qualified publication and live read-back. A source-only assessment or explicitly requested unpublished experiment is an exception, not the default. Work on independent source repairs continues when publication capability is unavailable, but report the release milestone as incomplete rather than treating a draft PR as finished. A larger unfinished quality target does not block merging and publishing independently qualified repairs. Do not create an extra review or approval gate merely because further improvements remain.

1. **Inspect before implementing:** identify the existing canonical subsystem, its entry point, camera/projection, animation, component identities, tests and all consumers. **Reuse the installed subsystem first; do not introduce parallel projection, rendering, camera, transport or publication infrastructure for a local artwork repair.** Then edit the canonical [source directory](../src/) files. Gallery uses the shared renderer, not a second artwork implementation.
2. Run the focused tests and repair failures. For a complete standalone release, prepare the existing release candidate on authorised Windows with Python, Node 22 and Edge:

   ```powershell
   python Applications/Triangles/tools/prepare_release.py --output triangle-release-candidate
   ```

   This prepares and verifies the release; **it does not publish**. Use a fresh output directory. The preparation script runs the native browser regression suite, public-data audit, release-hash checks and rollback capture.
3. Publish **only the four qualified generated files** from the candidate into `docs/Triangles/`: `index.html`, `component.html`, `gallery.html`, `release.json`. Preserve their exact bytes and the rollback receipt. On a qualifying main-branch source change, the existing [Windows build workflow](../../../.github/workflows/build-triangles-on-change.yml) prepares the candidate and commits the four files; the [Pages workflow](../../../.github/workflows/publish-drawing-library.yml) handles publication after the build. Inspect the actual run and its result; do not hand-edit generated HTML.
4. Confirm the Pages deployment and read back the live [Triangles site](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/), its release receipt and Gallery route. Verify the intended change plus navigation, animation, reduced motion and OBS query mode. Physical OBS Interact requires the owner's equipment; record it as unverified when unavailable.

### Publication trigger ownership

Native Gallery source changes to `Triangle Gallery.template`, `Triangle Gallery Base.css` or `Triangle Gallery Interface.js` enter through `build-triangles-on-change.yml` and are deployed by the Pages workflow's successful `workflow_run` trigger after qualification. The Pages workflow's direct `push` trigger is reserved for `docs/**`, Drawing Library source, Exposure Therapy Workshop source, Gallery public-only `Triangle Gallery Presentation.css`, Gallery public site builder `Build Triangle Gallery.py`, and its own workflow. Do not add the entire `Applications/Triangle Gallery/**` directory to both workflows: doing so creates an immediate unqualified Pages build plus a second build after Triangle qualification. A push touching both independent direct-publish sources and native qualified sources can still trigger more than one run; preserve the qualification gate and inspect the run sequence rather than cancelling a valid deployment.

### Script-boundary qualification and recovery

The canonical [build script](../tools/build.py) concatenates manifest-listed JavaScript into an HTML script element. Its safety check rejects a literal closing-script sequence even when it appears in a JavaScript comment or authored string. Component builds additionally include `component-isolated-view.js` and `component-native-bridge.js`. Visual JSON is checked independently. A failure now identifies the offending source path; repair that canonical source, not generated Pages HTML. Keep the guard intact and rerun the existing release qualification. The builder also rejects unresolved Triangle template markers and private functionality in generated output.

**Completion rule:** A source commit, passing unit tests, prepared candidate or queued workflow is **not** a live release. Continue through publication and read-back when the tools permit. Before declaring an execution blocker, discover the existing authorised build workflow, inspect its dispatch mechanism and runner availability, and attempt an available qualified execution route. Never bypass release qualification or substitute unverified generated HTML. If no authorised route is executable, identify the precise blocker and explicitly report **not published**. Do not invent extra approvals or make subjective artwork grading a universal prerequisite. Preserve privacy, rollback and existing live consumers.

For a quick local build only:

```powershell
python Applications/Triangles/tools/build.py --verify --output triangle-local-build
```

### Execution recovery when a release stalls

1. Inspect the actual repository workflows, runner labels and latest relevant runs rather than assuming an older README describes current automation. **Queue diagnosis:** A run remaining `queued` with no assigned runner is not a failed test or successful publication. Check `runs-on` against available eligible runners; if an unverified `self-hosted` selector replaced the documented public Windows route, restore the established free standard Windows selector instead of repeatedly waiting or changing qualification gates. Inspect the new run after the change.
2. Use the existing **standard GitHub-hosted Windows** build/qualification route for this public repository; standard runner compute is free for eligible public repositories. This application-specific runner decision takes precedence over generic self-hosted preferences in broader repository/tooling guidance, but does not authorise paid or private-repository compute. Preserve the user's no-paid-hosted-minutes constraint. Check whether the connected GitHub tools can dispatch, monitor, download artifacts and commit qualified outputs. A tool that can edit files but cannot dispatch a workflow is not itself a publishing route.
3. If the ordinary route is unavailable, investigate another already-authorised route that runs the **same** preparation, native browser tests, public-data audit and exact-byte publication. Do not invent a second release process, bypass qualification, or alter repository protections merely to make progress.
4. After a qualified build, update exactly the four generated files, confirm the actual Pages deployment and read back live content. Distinguish **source committed**, **release qualified**, **Pages deployed** and **live verified**.
5. Report **not published** only after concrete available execution paths have been checked. State the exact unavailable capability and next executable action. Do not stop at an optional visual-review or approval gate.

### Stage acceptance: evidence, not activity

**Stage 1 is passed only when all four facts are verified for the same source revision:** (1) the main-branch Triangles qualification run succeeded; (2) the canonical generated `docs/Triangles/release.json` names that revision and lists the four qualified outputs; (3) the Pages deployment for those outputs succeeded; and (4) an independent HTTP read-back of the public release receipt and the Triangles, component and Gallery routes succeeds. Compare the live receipt revision with the generated receipt. A skipped live-assets workflow, an uploaded artifact, or a queued Pages run is not evidence of live read-back. If the connected environment cannot access the live host, record **Stage 1 not passed: live read-back unavailable**; do not repeatedly re-run an already successful build solely to substitute for the missing check.

**Stage 2 is passed only when every existing education and CSS file listed by the current `src/manifest.json`, plus every HTML fragment actually assembled from `src/markup/` by `tools/build.py` has been inspected and assigned evidence-backed scores of at least 93/100 for internal organisation, AI navigation, pedagogy and architecture.** Determine the actual markup fragment list from the canonical builder rather than assuming HTML fragments appear in the CSS/JS manifest. Record each filename, four scores, source revision and any repair PR. An ownership comment, successful build or one repaired file does not automatically earn an A. Repair meaningful defects in their existing owners, preserve decoded authored content where the repair is structural, and confirm the qualifying build after the last Stage 2 change. Update the relevant current README/agent navigation when ownership changes. No new test suite is required by this stage definition.

### Stage 2: one inventory, grouped repairs, one final gate

The Stage 2 target is **33 files**: 20 manifest-listed `components/education/*.js` files, four manifest-listed `components/styles/*.css` files, and nine builder-listed `src/markup/*.html` fragments. The bundle prefix CSS is an assembly boundary, not a styles-directory file. Do not silently expand this stage to unrelated model, runtime or map JavaScript; those belong to later stages.

Use one source-revision-specific audit table with columns **file, organisation, AI navigation, pedagogy, architecture, evidence, repair PR, result**. Mark uninspected entries **pending**, never assign passing scores from a prior estimate. Inspect the 33 files in three ownership batches (education, markup, styles); group shared problems into cohesive PRs rather than opening a PR for every file. Inspect first, then fix structural and pedagogical defects, and rescore the affected batch. A passing file does not need a cosmetic edit. Apply the same 93/100 threshold to all four axes, using concrete evidence such as discoverable owners, bounded sections, clear concepts, accessible controls, preserved data contracts and absence of duplicate responsibility. A subjective numeric grade alone is not evidence.

After all 33 rows have evidence-backed passing scores, qualify the final merged revision with the existing build and publication route. If a file cannot reach the threshold without a risky redesign, keep the stage open and record the specific failing axis and blocker; do not relax the threshold or fabricate a pass.

**Do not conflate the stages:** Stage 2 can proceed while live read-back is unavailable. Close each stage only against its own complete evidence, not against the number of merged PRs or workflow runs.

## Verification and Completion

### Standalone release acceptance test

Given a terminal-symbol or geometry repair, locate the actual editable source under [`src/`](../src/), trace its renderer consumer and Gallery relationship, then run the documented focused checks. Verify the published GitHub Pages result independently after an authorised release. The ICC-System compatibility mirror is not the primary editing location, and a successful public release does not publish the combined Study Guide. A passing test records source identity, affected consumer, test evidence and actual live destination.

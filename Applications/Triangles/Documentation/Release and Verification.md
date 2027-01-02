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

### Script-boundary qualification and recovery

The canonical [build script](../tools/build.py) concatenates manifest-listed JavaScript into an HTML script element. Its safety check rejects a literal closing-script sequence even when it appears in a JavaScript comment or authored string. Component builds additionally include `component-isolated-view.js` and `component-native-bridge.js`. Visual JSON is checked independently. A failure now identifies the offending source path; repair that canonical source, not generated Pages HTML. Keep the guard intact and rerun the existing release qualification. The builder also rejects unresolved Triangle template markers and private functionality in generated output.

**Completion rule:** A source commit, passing unit tests, prepared candidate or queued workflow is **not** a live release. Continue through publication and read-back when the tools permit. Before declaring an execution blocker, discover the existing authorised build workflow, inspect its dispatch mechanism and runner availability, and attempt an available qualified execution route. Never bypass release qualification or substitute unverified generated HTML. If no authorised route is executable, identify the precise blocker and explicitly report **not published**. Do not invent extra approvals or make subjective artwork grading a universal prerequisite. Preserve privacy, rollback and existing live consumers.

For a quick local build only:

```powershell
python Applications/Triangles/tools/build.py --verify --output triangle-local-build
```

### Execution recovery when a release stalls

1. Inspect the actual repository workflows, runner labels and latest relevant runs rather than assuming an older README describes current automation.
2. Use the existing **standard GitHub-hosted Windows** build/qualification route for this public repository; standard runner compute is free. Preserve the user's no-paid-hosted-minutes constraint. Check whether the connected GitHub tools can dispatch, monitor, download artifacts and commit qualified outputs. A tool that can edit files but cannot dispatch a workflow is not itself a publishing route.
3. If the ordinary route is unavailable, investigate another already-authorised route that runs the **same** preparation, native browser tests, public-data audit and exact-byte publication. Do not invent a second release process, bypass qualification, or alter repository protections merely to make progress.
4. After a qualified build, update exactly the four generated files, confirm the actual Pages deployment and read back live content. Distinguish **source committed**, **release qualified**, **Pages deployed** and **live verified**.
5. Report **not published** only after concrete available execution paths have been checked. State the exact unavailable capability and next executable action. Do not stop at an optional visual-review or approval gate.

## Verification and Completion

### Standalone release acceptance test

Given a terminal-symbol or geometry repair, locate the actual editable source under [`src/`](../src/), trace its renderer consumer and Gallery relationship, then run the documented focused checks. Verify the published GitHub Pages result independently after an authorised release. The ICC-System compatibility mirror is not the primary editing location, and a successful public release does not publish the combined Study Guide. A passing test records source identity, affected consumer, test evidence and actual live destination.

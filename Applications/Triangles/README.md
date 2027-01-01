# Triangles — independent application and release source

**Status:** Canonical standalone public Triangle source; release published and live-verified. The old ICC standalone export trigger is retired. The combined Study Guide has a private compatibility source until its own migration.

## Source and execution

The reviewed public Triangle source is in `staged/`: manifest, 51 CSS/JS resources, nine markup fragments, shell, public-only Companion renderer/data, sanitised visuals and native component adapters. Private originals remain the Study Guide compatibility source; Personal-Tools is the owner of the public application.

Local build:

```powershell
python Applications/Triangles/tools/build.py --verify --output triangle-local-build
```

Independent release preparation (Windows, Python, Node 22 and installed Edge):

```powershell
python Applications/Triangles/tools/prepare_release.py --output triangle-release-candidate
```

The release command uses local source, the canonical Gallery template, public-data checks, the native browser regression suite and existing release hashes for rollback. It does not publish. Complete merged qualification passed in [run 53071056378](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53071056378) at `a6d6fb870aad89bb8d9ee9167ac04f2d67df8906`. All 108 native identities and 71 Gallery cards passed; rollback Git bytes matched all three original hashes. ICC provides the self-hosted execution environment only.

## Verified boundary

Job 1 passed [run 53068173084](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53068173084) at `f7626fc6703573bee3cd311d2f0b152548e538f4`: independent checkout/build, generated HTML validation, 12 component browser tests, normal standalone rendering and transparent OBS query mode. Source-level review removed private research links and owner-only editing functionality. Physical OBS Interact remains untested; browser OBS mode and live public release checks passed.

The cutover passed [Pages publication](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53072941330), [live asset verification](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53073139918) and [browser regression](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53073140020). No Study Guide source or publication was changed.

## Publish a standalone release

1. Pin and cleanly check out the intended Personal-Tools source revision. Run `prepare_release.py` as above on authorized local/private self-hosted Windows; retain the generated receipt and the rollback directory. ICC repository source is not required.
2. On a review branch copy only `index.html`, `component.html`, `gallery.html`, `release.json` into `docs/Triangles/` using binary-safe copying; verify SHA-256 and byte lengths against the receipt and ensure the Git bytes match. Open a PR; merge only the qualified artifacts.
3. Existing [Pages publication](../../.github/workflows/publish-drawing-library.yml) publishes the generated output. Verify the live receipt and exact file hashes, Gallery inspection, navigation/animation and OBS query; test physical OBS Interact on the owner's equipment when available. Roll back by restoring the prior verified four Git blobs and republishing if necessary. Never publish the Study Guide for a standalone Triangle release.

## Terminal objects: architecture and visual-quality work

**Canonical implementation:** `staged/components/runtime/geometry.js` owns `reviewedTerminalGlyph()` and `terminalGlyph()`. There is no separate authoritative file named "Terminal Symbol Registry" in this source tree: the accepted-name dispatch list inside `reviewedTerminalGlyph()` is the current effective registry. The fallback `terminalGlyph()` is not an alternate editing authority. `staged/components/runtime/semantic-geometry.js` owns semantic coordinate layouts; `staged/components/runtime/animation.js` owns frame advancement and transition clocks; `staged/components/runtime/presentation-display.js` owns optional OBS presentation; `staged/components/model/object-registry.js` registers detail objects, **not** terminal glyph definitions.

**Consumers:** `staged/component-gallery-adapter.js` maps Gallery records to native identities and mounts the shared renderer through `TriangleComponentTransport`. `Applications/Triangle Gallery/` owns the Gallery presentation and build, not the glyph artwork. Published `docs/Triangles/*.html` files are qualified release artifacts, not editable sources. Read the [Gallery contract](../Triangle%20Gallery/README.md) and [living architecture plan](../../Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md) for the current ownership boundary; verify release receipts and live bytes rather than trusting historical status text.

**Observed design limitation:** most reviewed glyphs use screen-space `[x,y]` points and Canvas lines/circles even though `project()` already supports 3D world coordinates, camera rotation and perspective. An animated 2D icon is not a 3D object. A 3D redesign must preserve the concept's semantic distinction and legibility at small size.

See [Terminal Object Audit](Documentation/Terminal%20Object%20Audit.md) for the 27-object source inventory, visual capture protocol, pilot candidates and open verification gates. The isolated P1 helper is at `staged/components/runtime/terminal-3d-primitives.js` with Node tests at `tests/terminal-3d-primitives.test.cjs`; it is deliberately not loaded by the production manifest.

**P0, source inventory and optional visual review:** enumerate terminal identities from the implementation and diagnose geometry directly from code. Browser captures and subjective grades improve the finished artwork, but they are not prerequisites to fixing a proven code defect, running tests, or releasing a qualified improvement. Distinguish code-level findings from browser-verified appearance.

**P1, shared 3D primitives and production integration:** reuse the existing Canvas projection, camera, animation and native component transport; avoid a second renderer or Gallery-specific copy. Integrate improved terminal glyphs, run relevant tests, repair failures, build the qualified release artifacts, publish them through the existing Pages mechanism and verify the live site. Do not stop after a source commit or require a separate subjective review when automated checks and existing safeguards are sufficient.

**Follow-on independently useful jobs:** pilot Possibility/Choice/Necessity, improve semantic motion, upgrade related object families, add meaningful inspection interactions, and qualify both consumers with OBS, navigation, reduced-motion and rollback checks. Each job requires its own evidence before being called complete.

## Completion rule for requested website changes

A request to **fix**, **implement**, or **go for it** on the public Triangles site includes the complete workflow: edit canonical source → run focused tests → prepare and qualify release → update the four published `docs/Triangles/` artifacts using the existing release mechanism → confirm Pages deployment → verify the live website. Do not return to the user after the source commit as though the task were complete. Browser-based aesthetic review is useful but is not a universal blocker. If execution tools cannot run the build, cannot update the generated artifacts, or cannot verify deployment, explicitly identify the exact tool limitation and report **not published**, rather than creating extra approval steps or implying completion. Preserve the existing public/private boundary and rollback contract.

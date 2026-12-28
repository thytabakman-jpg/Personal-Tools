# Job 5 extended context: Interactive Triangle objects

[Job 5](CLAUDE%20Job%205.md) · [Shared context](CLAUDE%20Extended%20Context.md)

Read only the sections needed for an assigned task. Historical findings are not approval or a current audit; refresh the affected records before changing them.

## Preserved interactive visual requirements

**Goal:** Expand My Drawing Library with dedicated, discoverable tabs and appropriate previews/containers for the user's Triangle 3D visual objects, rather than forcing them into the static educational-card model. This is a **future design and implementation job**, not an instruction to add tabs when this file is read.

- **Inventory and classify when assigned:** Identify each existing Triangle visual/object and its actual runtime source, data/state dependencies and supported interactions. Distinguish static SVG assets from dynamic Canvas, 3D, JavaScript or composite visualisations. Determine meaningful tab categories based on real objects rather than inventing duplicate source art.
- **Design the library experience:** Provide tabs or grouped views that can list, locate, preview and inspect each Triangle visual, with clear identity, state, ownership and source references. Where feasible, offer an interactive preview with the same controls and transition behaviour as its authoritative renderer; where not feasible, label static thumbnails as previews rather than functioning 3D objects.
- **Author once, reuse:** Prefer a shared renderer or source-linked representation over copying 3D implementations into the Drawing Library. If cross-repository runtime reuse is technically unsuitable, specify a versioned adapter or snapshot contract with explicit synchronisation limits. Avoid maintaining two diverging interactive Triangle systems.
- **Keep systems distinct:** The Drawing Library is a catalogue/authoring interface, not automatically the production Triangle runtime. Preserve keyboard interactions, navigation state, geometry, per-object glow, colours and established transition behaviour when integrating interactive previews. Do not disturb existing Feedback, People or All Answers tabs.
- **Verify:** Confirm each intended visual is discoverable in the correct tab, its preview accurately represents the source, interactive controls work where supported, and no obsolete duplicate implementations or stale references are introduced. Document any unsupported behaviours and check both mobile and desktop presentation where relevant.

**Optional reference pointers:** [Drawing Library application](docs/Library%20App%20v1.js), [Drawing Library documentation](docs/README.md), [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), and [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md).


## Inventory record

For each visual, record stable identity, authoritative source location, renderer type, state/data dependencies, supported input, preview mode, catalogue/tab, colour and geometry constraints, source revision and verified compatibility. Determine which already exist and work before proposing new tabs. Keep static captures clearly distinguished from functional previews.

## Execution checklist and evidence

Inventory each current Drawing Library Triangle-related tab and its actual content before designing new controls. For every item, record source location, object type (static SVG, JavaScript, Canvas, 3D or composite), renderer ownership, inputs, dependencies, preview capability, publication status and verified behaviour. An image of a Triangle is not equivalent to an interactive Triangle. Prefer reuse or a thin adapter to the existing ICC-System runtime rather than copying its engine into the public library. Keep the user-facing catalogue organised by meaningful object identity, not duplicate exported variants. Verify a real preview, navigation controls, source revisions and mobile/desktop constraints before marking an object supported.

## Conversation reconciliation: library scope

The requested result is discoverable, usable tabs or catalogue entries for **each actual interactive 3D Triangle visual**, not merely a gallery of screenshots or another copy of the production Triangle engine. Audit what the four reported Triangle-related tabs contain before creating more. Distinguish real 3D objects, SVGs, Canvas scenes, JavaScript-driven interactions and static captures.

Keep My Drawing Library v2 as the existing authoring/catalogue site. Prefer references or adapters to the authoritative ICC-System implementation, with explicit cross-origin, security, private-source and publication constraints. If a preview cannot run interactively in the public library, label it accurately rather than implying that a static SVG is functional.

Record object name, stable ID, source revision, dependency graph, controls, intended use, preview mode, acceptance evidence and actual tested browser behaviour (owner approval only for out-of-scope design decisions). Preserve Triangle colour semantics and the per-object hologram look. Do not modify the production Triangle to solve a catalogue-only problem; that is Job 4.


## Autonomous execution and binding acceptance criteria

Assignment of Job 5 authorizes routine in-scope catalogue implementation, testing, repairs and documentation without individual approvals. Existing deployment, private-source, runner and repository permissions remain binding. Do not use paid runner minutes. Escalate only genuine blockers, incompatible requirements or decisions outside the assigned scope; continue independent work where possible.

1. Inventory the four previously reported Triangle-related tabs and the authoritative ICC-System runtime. Enumerate actual objects and dependencies, including existing catalogue entries, stable IDs, renderer type, controls, state, source revision and ownership. Distinguish objects from states and exported variants; do not manufacture duplicate assets.
2. Classify each object and map it to a meaningful catalogue entry. Preserve unrelated library tabs and existing useful entries. Resolve duplicate references without deleting authoritative source assets or unrelated content.
3. Implement faithful previews using the authoritative renderer or a thin, versioned adapter. Preserve geometry, semantic colours, labels, transparency, per-object glow, state and supported interactions. Where a full interactive preview is infeasible, document the concrete technical/security constraint and label the fallback explicitly; never count a screenshot as interactive support. Keep private source and credentials out of public artifacts.
4. Consume the shared source ownership, renderer/adapter and synchronization contract delivered by Job 2C. Verify that authoritative updates appear in the actual library preview; report contract defects to Job 2 rather than implementing a second bridge. Job 4 owns production animation changes; Job 5 owns catalogue integration.
5. Test actual browser rendering, supported input, focus/keyboard isolation, resizing, mobile/desktop layout, multiple previews, opening/closing/reopening and source revision consistency. Verify supported transitions against Job 4's element-level choreography requirements, not merely destination states. Record expected versus observed results and repair regressions. Check existing Feedback, People and All Answers functionality.
6. Profile preview performance (5G). Measure representative frame times, dropped frames, CPU/render cost and memory where available. Avoid starting a full active renderer for every catalogue thumbnail; use lazy initialization, visibility-aware scheduling, resource reuse, disposal and idle suspension where compatible with behaviour. Prevent duplicate animation loops and leaked listeners/contexts. Benchmark before/after and compare equivalent rendered frames; preserve visual quality and interaction. Target the owner's Intel i7-6700 / Intel HD 530 desktop where accessible; disclose if target hardware is untested.
7. Repeat repair and verification until all applicable criteria pass. Update catalogue inventory and documentation, mark verified subjobs complete, and return one consolidated report (5H) with object counts, interactive/static/blocked counts, source revisions, compatibility results, performance evidence, remaining limitations and deployment status. Do not report all clear if required coverage remains unverified. No routine approval gate; no unauthorized deployment or runner execution.


## Approved additions to Job 5 (5I and 5J)

### Transition Inspector — detailed design and test context (5I)

The owner wants the **whole existing Triangle system to look and behave the same in My Drawing Library v2**, including actual navigation and transitions, rather than a static facsimile. The library also needs a discoverable transition list, adjustable slow motion, timeline scrubbing, pause, frame-by-frame inspection, and synchronized side-by-side **Original / Modified** comparison. The user accepted the comparison concept.

Preserve production authority in ICC-System. Inventory the actual transitions, states, geometry, object IDs, animation clock, and source revision before wiring UI. An illustrative Triangle graphic is not an acceptable runtime substitute. Prefer a shared engine or a thin versioned adapter; ensure security when crossing the private-source/public-library boundary. Keep modified previews sandboxed; production choreography remains Job 4's responsibility; deployment belongs to Job 6.

Inspect individual labels, lines and endpoints, orientation (including occasionally inverted heartbeat), axes, floating objects, and expensive rendering. Measure frame times, dropped frames, and resource use with matched baselines. Slowing the logical clock must preserve animation interpolation and deterministic seeking, not simply throttle frames. Test Feelings regular-to-full and reverse, other inventoried transitions, focus and keyboard isolation, repeated open/close, mobile and desktop, and existing library tab regression.

### Anatomical SVG and dinosaur inventory — detailed context (5J)

The owner wants to reuse the kind of targeted anatomy correction possible with the Microraptor artwork for other dinosaurs, especially skulls. A skull consists of multiple bones and landmarks, not one editable bone. Separate semantic vector elements where supported by the source; retain sutures, teeth, fenestrae, relationships, specimen provenance and uncertain reconstruction explicitly. Do not assert that current Microraptor bones are separate until inspecting the SVG DOM/path structure. Preserve raster references and original art; automatic tracing alone does not establish scientifically accurate bone separation.

Initial inventory candidates: Microraptor, Wendiceratops, Daspletosaurus (asset existence to verify), and additional dinosaurs identified by an audit of existing artwork. Track each entry's source asset, species/specimen, reference, editable structure, completeness, uncertain anatomy and next repair. The initial framework and catalogue are in Job 5; exhaustive reconstruction of every species remains separately tracked work.

Cross-reference [Job 5](CLAUDE%20Job%205.md) for binding acceptance criteria. These are approved planning requirements, not completed implementations or deployment authorisation.


### Toolbar and workspace redesign — detailed context (5K)

The owner reports that My Drawing Library v2's top bar is excessively thick, cluttered and obstructs the artwork. This is a **shared library interface problem**, not solely a Triangle-object problem. Give it a dedicated subjob, 5K, coordinated with 5C catalogue organisation and 5F regression checks.

Inspect the actual running interface and its current source before redesigning. Measure top-bar height, row wrapping and canvas space at desktop and phone widths. Inventory every visible action, identify duplicates and low-frequency controls, and distinguish navigation, editing, selection and file operations. Design a compact responsive toolbar, using grouped/overflow menus or collapsible secondary panels where they improve clarity. Preserve discoverability, keyboard shortcuts, touch accessibility and all existing functionality; no silent removal of tools.

Verify before/after usable workspace area and all existing library tabs, including Feedback, People, All Answers and Triangle views. Do not count a conceptual mock-up as a repaired interface. Production Study Guide chrome is outside this subjob. No publication or runner use is implied.


## Current library implementation versus release ownership (2026-12-28)

Preserve all existing 5A–5K implementation requirements: real Triangle renderer/adapter, inspection and slow-motion tools, object catalogue, performance, dinosaur anatomy and responsive toolbar. **Job 5 completes on integrated source plus implementation evidence. Job 6 owns publication and live verification of the existing Drawing Library or ChatGPT Sites destination, as applicable.** Any historical sentence assigning production Triangle publication to Job 4 or requiring live deployment for Job 5 completion is superseded. Do not interpret the transfer as deleting tests, artwork, anatomical QA, renderer parity or user-interface acceptance criteria.


## Shared infrastructure boundary (2026-12-28)
Job 2C owns shared runtime/adapter implementation, stable identity, dependency and revision contracts, synchronization and cross-system compatibility. Job 5D/5E/5F and 5I consume that interface and own library preview UI, catalogue integration, inspector controls, user-facing fidelity and library regression tests. Job 5A/5B provide the inventory; 5G retains library-specific profiling. Preserve every functional acceptance criterion, including dinosaur anatomy and toolbar work. Independent library tasks can proceed while 2C is pending. Job 6 owns publication and live verification.

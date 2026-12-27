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

Record object name, stable ID, source revision, dependency graph, controls, intended use, preview mode, owner approval and actual tested browser behaviour. Preserve Triangle colour semantics and the per-object hologram look. Do not modify the production Triangle to solve a catalogue-only problem; that is Job 4.

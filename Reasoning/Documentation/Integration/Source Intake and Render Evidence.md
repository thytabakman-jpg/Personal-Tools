# Source intake and rendered-evidence integration

## Current executable scope

The shared Python module `Reasoning/Core/source_intake.py` classifies selected
source paths and extracts bounded lexical relative JavaScript/TypeScript module
references from an explicitly supplied path-to-source mapping.

It does **not** fetch repositories, execute JavaScript, parse a complete ECMAScript
grammar, render WebGL/Canvas, identify object semantics, or evaluate learning.
Lexical references are possible source relationships, not proof of actual execution.
Missing selected-basis targets are `OPEN`, not broken.

Run the focused check from `Reasoning/`:

```bash
python -m unittest Tests.test_source_intake Tests.test_pedagogy_rendered_scene
```

## Integrated tool route

1. Resolve a pinned source revision and an explicit target inventory.
2. Use shared source intake to classify source files and collect lexical references.
3. Feed admitted evidence to the **existing native** Architect, Pedagogy,
   Multi-Object and Show Me The Math functions, preserving each tool's contract.
4. Acquire render frames, interaction traces, geometry measurements and semantic
   labels from an independently qualified browser/runtime adapter.
5. Bind every measurement to a source revision, scene identity, viewport, camera,
   state, and capture configuration. Mark absent or stale evidence `OPEN`.
6. Report completed native checks separately from unavailable checks. Do not
   replace an unavailable native tool with an informal AI judgement.

## Pending integration, not yet executable

- JavaScript parser-grade import resolution, re-export and alias semantics.
- Architect native intake integration and complete repository inventory.
- Browser-backed render provider for Pedagogy `rendered_scene` tasks. The native dispatcher now accepts revision-bound scene measurements via `scene={expected, observations, upper_bounds}` and evaluates them through native Show Me The Math `assess_render_trace`; this is not a rendered screenshot or an aesthetic judgement.
- Multi-Object semantic object discovery and provider selection.
- Show Me The Math JavaScript mathematics extraction and comparison harness.
- End-to-end Triangle neuron capture, perceptual pedagogical review and live qualification.

These are implementation tasks, not existing capabilities.

## Ownership and completion

The shared source intake lives in `Reasoning/Core/`; native tool mathematics
remain in `Reasoning/Tools/`. Host capture and repository execution remain
separate from semantic adjudication. An implementation is complete only when
its focused tests pass, the relevant native tool is exercised on a real target,
the documentation matches the code, and publication is verified where applicable.

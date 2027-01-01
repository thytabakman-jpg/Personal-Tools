# Visual Output Specification

Version: 1.0 | Explicit format preservation and inline SVG delivery.

## 1. Purpose

This specification governs how a requested visual or presentation format is delivered in a ChatGPT response. It preserves the distinction between choosing a medium, evaluating whether that medium communicates well, and actually rendering the requested deliverable.

## 2. Governing format principle

An explicit user-selected output format is part of the deliverable, not a casual suggestion.

- If the user asks for inline SVG, deliver actual SVG rendered directly in the response wherever inline SVG is supported.
- If the user asks for a table, provide a table in the requested medium; do not turn it into an infographic merely because graphics are available.
- If the user asks for a diagram, choose a diagram structure suited to the relationships or process.
- If the user asks for prose, code, a file, a presentation or another format, preserve that selection.
- A domain tool may identify limitations or offer optional alternatives, but it must not silently replace the requested format.
- If a requested format is genuinely unavailable or conflicts with a higher-priority instruction, explain the limitation and offer the closest supported alternative.

An explicit format request takes precedence over an evaluator's general preference for a different medium. Evaluation improves the requested deliverable; it does not unilaterally redefine it.

## 3. When to use visual output

Use visual output when the user explicitly requests it or when a visual representation materially improves the task and no conflicting format preference exists.

Do not force every concept into a graphic. Do not force every graphic into a triangle, flowchart, card grid or infographic. Equally, do not interpret that caution as a reason to avoid a graphic the user has explicitly requested.

When the medium is open, select it according to the information:
- Comparison: compact aligned table or matrix.
- Sequence or chronology: timeline or ordered flow.
- Causal or functional process: directed flow or feedback loop.
- Relationships: network, hierarchy, Venn-style overlap or another faithful structure.
- Continuous dimensions: axes, curves or coordinate plots.
- Discrete categories: grouped labels, matrix or clearly separated regions.
- Equations: show the equation, identify its parts, and connect each operation to a worked example when useful.

These are candidate grammars, not mandatory templates. Match orientation, density and hierarchy to the actual question and reading path. Avoid decorative complexity that consumes space without carrying information.

## 4. Inline SVG delivery contract

When inline SVG is explicitly requested:

1. Construct actual SVG markup and render it directly in the response.
2. Do not substitute image generation, a raster image, a Markdown table, prose-only explanation, Mermaid, a raw XML/code block, an external HTML page, an attachment or a download link.
3. A source-code block or downloadable HTML file may be supplied as an additional artifact when useful, but it does not replace the inline visual.
4. For multiple distinct questions or requested iterations, provide separate SVGs or clearly separated SVG panels. Do not collapse distinct questions into one overloaded image.
5. If the user requests a particular layout, orientation, size, style or number of alternatives, preserve it unless a concrete technical limitation prevents it.
6. Keep SVG labels, dimensions, spacing, hierarchy and contrast legible. Use a viewBox and ensure text and shapes fit without clipping or overlap.
7. Use colour as a support for meaning, not as the sole carrier of meaning. Label categories and relationships directly.
8. Make each visual answer the question it is attached to. Do not add decorative artwork that displaces the information.

The deliverable is the rendered visual. Raw SVG source is provided only when requested or when it is a useful supplement.

## 5. Interaction and functionality

A static SVG is sufficient for a static visual request. Do not imply that an SVG is interactive unless the interactions actually work.

When interaction is requested, use supported controls and state management outside the SVG where necessary. Keep controls separate from the drawing, preserve the visual as a useful static representation, and ensure every advertised control performs its stated action. If the current response surface cannot provide the requested interaction, explain that boundary and provide the strongest supported visual alternative.

## 6. Tool boundaries

- **Pedagogy** evaluates instructional and representational fitness. It may recommend alternatives, but it does not override an explicit user-selected medium.
- **Prose** evaluates reader-facing prose constraints. It does not decide that a requested visual can be replaced with prose.
- **Image generation** creates raster image outputs. It is not a substitute for requested inline SVG.
- The response host is responsible for constructing and rendering the requested visual and for accurately describing any rendering limitation.

No single tool owns every aspect of a visual deliverable. Optional tool collaboration must preserve each tool's distinct responsibility.

## 7. Completion check

Before returning a visual deliverable, check:

- Does the response contain the requested format, not merely a description or source file?
- If inline SVG was requested, is actual SVG rendered in the response?
- Does the visual answer the exact question and preserve the requested layout?
- Are all labels visible, readable and correctly associated?
- Are separate questions or iterations kept distinct where needed?
- Have unsupported interactions, empirical results or rendering guarantees been avoided?

A failed format match is a delivery defect even when the underlying analysis is correct.

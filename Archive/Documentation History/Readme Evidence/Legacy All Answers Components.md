# Legacy standalone All Answers components

Historical, non-live component inventory preserved from `docs/README.md` on 2027-01-01.

## Legacy standalone All Answers components (not live references)

These are **copied internal SVG groups**, not live source slots. Copying a `<g>` creates an independent snapshot: later changes to the original do not propagate. Live source slots are available for reusable compositions. Job 2 records the completed cross-application live-link checks for its tested scope; exported snapshots remain independent, and the six standalone All Answers compositions have not been converted.

Each of the six All Answers SVGs contains stable, non-transforming `<g>` wrappers around its major visual components. Search the relevant SVG file for a component ID such as `aa-q4-sem-example` to find the exact source block. The wrapper keeps the original elements in their existing order and coordinate system, so these IDs organize the source without changing the artwork.

Copy a complete component `<g>` when reusing it. Check the copied block for references such as `url(#marker-id)`; if present, copy the matching definition from that SVG's `<defs>` as well. Keep the source SVG's viewBox or adapt it only when placing the component into a different canvas.

### Question 3: current All Answers source

The current Q3 All Answers composition is [Find Common Therapeutic Ground](Drawings/all-answers-q3-find-common-therapeutic-ground.svg). The former description of ten `q3-*` panels in `docs/index.html` is historical and does **not** match the current page or current Q3 SVG. Inspect the actual SVG and its IDs when reusing components; do not rely on the old panel names.


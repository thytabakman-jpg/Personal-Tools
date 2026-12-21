# My Drawing Library

This directory contains the live page and the canonical source for the drawing library.

## Permanent repair rule

All permanent changes, including SVG repairs, must be made to [index.html](index.html) and committed to GitHub. Do not treat edits stored in browser local storage as permanent source changes. Browser-local edits are local previews only.

After a repair is committed, refresh the live page after GitHub Pages has finished publishing the commit.

## Live page

When GitHub Pages is configured to publish the `main` branch's `/docs` folder, open:

https://thytabakman-jpg.github.io/Personal-Tools/

## Reusable All Answers components

Each of the six All Answers SVGs contains stable, non-transforming `<g>` wrappers around its major visual components. Search `docs/index.html` for a component ID such as `aa-q4-sem-example` to find the exact source block. The wrapper keeps the original elements in their existing order and coordinate system, so these IDs organize the source without changing the artwork.

Copy a complete component `<g>` when reusing it. Check the copied block for references such as `url(#marker-id)`; if present, copy the matching definition from that SVG's `<defs>` as well. Keep the source SVG's viewBox or adapt it only when placing the component into a different canvas.

# My Drawing Library

This directory contains the live page and the canonical source for the drawing library.

## Permanent repair rule

Permanent changes must be made to the relevant files in this directory and committed to GitHub. The page structure lives in [index.html](index.html), styles in [Library Styles v1.css](Library%20Styles%20v1.css), catalogue records in [Library Catalogue v1.js](Library%20Catalogue%20v1.js), [People Catalogue v1.js](People%20Catalogue%20v1.js), and [Feedback Catalogue v1.js](Feedback%20Catalogue%20v1.js), and site behaviour in [Library App v1.js](Library%20App%20v1.js). SVG artwork lives in Drawings and Feedback. Do not treat edits stored in browser local storage as permanent source changes. Browser-local edits are local previews only.

After a repair is committed, refresh the live page after GitHub Pages has finished publishing the commit.

### SVG filenames

Feedback filenames include the Purple Book question number and concept. All Answers filenames may include a question number. Name other SVGs for their subject, such as the theory or concept, etymology word, or people/topic shown. Keep an asset-type suffix only when it helps distinguish the SVG, such as `-etymology`, `-knowledge`, `-people`, or `-feedback`. Question placement in the app comes from separate metadata, not the filename.

## Live page

When GitHub Pages is configured to publish the `main` branch's `/docs` folder, open:

https://thytabakman-jpg.github.io/Personal-Tools/

## Reusable All Answers components

Each of the six All Answers SVGs contains stable, non-transforming `<g>` wrappers around its major visual components. Search the relevant SVG file for a component ID such as `aa-q4-sem-example` to find the exact source block. The wrapper keeps the original elements in their existing order and coordinate system, so these IDs organize the source without changing the artwork.

Copy a complete component `<g>` when reusing it. Check the copied block for references such as `url(#marker-id)`; if present, copy the matching definition from that SVG's `<defs>` as well. Keep the source SVG's viewBox or adapt it only when placing the component into a different canvas.

### Original Knowledge Sources · Question 3

The Q3 composite uses descriptive `q3-*` IDs for its ten topic panels. Panels that contain multiple diagrams also have smaller named groups, including `q3-games`, `q3-scripts`, `q3-classical-conditioning`, `q3-operant-conditioning`, `q3-observational-learning`, `q3-shaping`, and `q3-reinforcement-schedules`. Search these IDs in `docs/index.html` to find and copy the relevant source block. The groups keep the original transforms and child elements; they only add handles for locating sections.

## Local checks

From a complete repository checkout, run `python3 "docs/Check Library v1.py"` to check catalogue references, duplicate filenames, and SVG syntax. Node.js is required to read the catalogue. Run the site through a local web server when testing changes because the browser loads SVG files separately.

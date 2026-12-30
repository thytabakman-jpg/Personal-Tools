# Drawing Library Dependency Audit v1.0

> **Historical baseline, not a current inventory (reviewed 2026-12-29).** The recorded counts, references and Phase 2 checklist describe the checkout at `78924333c25a69e358dc19f55a604436b2e1eb69`. A GitHub comparison on 2026-12-29 found `main` 652 commits ahead of that baseline. Do not use the counts or unchecked phase items as current status without rerunning `docs/Audit Dependencies v1.py` on the latest `main` and checking the later [Phase 6 verification](Drawing%20Library%20Phase%206%20Verification%20v1.0.md) and [Phase 7 cleanup](Drawing%20Library%20Phase%207%20Cleanup%20v1.0.md) records. The compatibility warnings below remain relevant until independently reverified.

## Scope and evidence

Repository: `thytabakman-jpg/Personal-Tools`. Audit branch: `drawing-library-dependency-audit`, based on `main` commit `78924333c25a69e358dc19f55a604436b2e1eb69`. GitHub Actions run [52383540695](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/52383540695) passed and uploaded the full machine-readable `drawing-library-dependency-audit` artifact. Run `python3 "docs/Audit Dependencies v1.py" --json dependency-audit.json` to reproduce. The scanner examines tracked text files, excluding the large SVG directories and generated artwork indexes. It reports candidate references, not a proof that every reference is executable or every external consumer is known.

- 12,850 tracked files in the audited checkout; 114 non-artwork text files had matching references.
- 10,289 **lines** matching legacy `Drawings/` or `Feedback/` patterns; the bulk are catalogue records, not 10,289 independent dependencies.
- 37 legacy runtime filename matches, 35 legacy utility matches, 5 template matches, 2 workshop matches, 2 mapping matches, 12 browser-storage matches.
- 698 lines with GitHub-hosted URLs; many are documentation links.
- The detailed JSON artifact contains source paths, line numbers, match categories and excerpts. It expires after the Actions retention period, so the scanner remains the durable reproduction mechanism.

## Dependency contracts and migration decisions

| Consumer | Confirmed dependency | Required compatibility | Phase 2 action |
| --- | --- | --- | --- |
| `docs/index.html` | Loads `App/Library App v1.js`, `App/Library Styles v1.css`, and four `Catalogues/` scripts | Keep these active relative URLs and their versioned query strings | Make organized runtime files authoritative; provide intentional legacy compatibility, not independent copies |
| `docs/App/Library App v1.js` | Fetches `item.sourceUrl`; resolves composed `<svg data-source="Feedback/Card.svg">` slots using `itemBySource` | Preserve exact `Drawings/` and `Feedback/` source URLs, including query handling | Keep public canonical URLs stable or implement tested forwarding; verify composition resolution |
| Catalogue files | Thousands of `sourceUrl` references to legacy asset directories | Preserve URL-to-asset identity and numeric IDs | Introduce one authoritative catalogue edit location; validate all source URLs |
| `docs/Card Links v1.py` | `ROOT` is its containing directory; `CATALOGUES` expects adjacent files; regex accepts only `Drawings/` or `Feedback/` | Keep original CLI entry point working until paths and invocation semantics are migrated together | Refactor root resolution and catalogue locations before removing original script |
| `docs/Check Library v1.py`, `docs/Sync Artwork v1.py`, `docs/Check Artwork Mirror v1.py` | Depend on relative `docs/` structure | Maintain existing CLI and CI calls | Refactor imports/root resolution, retain tested wrappers if needed |
| `docs/Question Card Map v1.json` | Organized mirror at `docs/Mappings/`; documentation references legacy path | Keep old consumers until audited | Update consumers, then decide canonical path |
| Templates and workshop | Original and organized copies coexist | Preserve externally linked paths and relative asset loads | Test workshop and template resolution before removing old paths |
| Browser storage | `loadRenamedStorage` migrates filename-keyed status and edits; keys `drawings` and `drawing-svg-edits-v2` | Never discard saved edits/status or change filename identity without migration | Add tests with pre-migration localStorage fixtures |
| `.claude/skills/make-cards/` | Instructions explicitly write `docs/Feedback/`, `docs/Drawings/`, and old catalogue paths | Keep publishing and cataloguing workflow valid | Update instructions only after canonical ownership is decided |
| Root `CLAUDE*.md`, `docs/AGENTS.md`, `CLAUDE Release.md` | Links and commands target old paths; some instructions assume adjacent catalogues | Keep valid instructions, links, IDs and operational details | Reconcile references systematically in Phase 4 |
| GitHub Actions | Multiple workflows watch canonical paths and compare compatibility copies | Preserve CI coverage and Pages publication | Update workflow triggers and parity checks with canonical-path change |

## External integrations and limits

The Study Guide may load direct raw or GitHub Pages URLs; the repository scanner cannot establish every consumer in other repositories or browser caches. Treat `docs/Drawings/` and `docs/Feedback/` public paths as **permanent compatibility contracts** until a separate cross-repository audit and live regression test demonstrate that a specific URL is unused. Never delete the original SVGs merely because an organized copy exists.

The scan also does not parse arbitrary JavaScript-generated paths, minified embedded workshop code or binary files. The browser-storage migration and composed SVG resolver were manually located in `docs/App/Library App v1.js` (lines 838-840, 958-963, 1006, 1026-1027). These require behavioural tests, not just grep.

## Phase 1 exit and Phase 2 handoff

- [x] Inventory tracked repository content and reference categories.
- [x] Identify runtime, catalogue, script, template, workshop, workflow and Claude documentation consumers.
- [x] Record concrete compatibility contracts and external-audit limits.
- [x] Produce reproducible source scanner and full JSON report artifact.
- [ ] Phase 2: make organized runtime/catalogues authoritative without breaking existing URLs.
- [ ] Phase 2: provide automatic mirror synchronization for canonical artwork and tested legacy wrappers for utilities.
- [ ] Phase 6: validate external Study Guide and saved browser state through real integration tests.

**Do not treat the numeric line-match counts as unique dependency counts.** Re-run the audit whenever authoritative paths or catalogue generation changes.

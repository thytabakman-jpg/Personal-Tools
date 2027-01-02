# Drawing Library Knowledge Web

**Current publishing contract:** GitHub Pages uses the `Publish Drawing Library` GitHub Actions workflow. Git tracks only canonical SVGs, support originals, navigation indexes and entry-point guides. `Artwork/`, `App/`, `Catalogues/`, `Mappings/`, `Scripts/`, `Templates/` and `Workshops/` compatibility files are generated into an isolated site directory by `python3 "docs/Build Library Site.py" --output <new-directory>`. The public Pages URLs are preserved; generated copies are no longer Git editing locations. Run `Prepare Library v1.py --write` and `--check` on source; commit only canonical edits and updated browse indexes.

Version: 1.0 | Scope: `thytabakman-jpg/Personal-Tools/docs/` and the relevant Study Guide handoff.

## Purpose and authority

Recover the correct work location from any entry point. This is a **navigation and change-impact index**, not a new job plan, specification, approval register or proof of successful execution. Follow the [repository Knowledge Web](../Reasoning/Documentation/Knowledge%20Web.md) relationship model: **question → authoritative file → relevant relationship → verification evidence**. Current owner instructions, [CLAUDE.md](../CLAUDE.md), the assigned job and newest approved applicable standards govern decisions. Never infer that an indexed file is current or approved without inspecting its revision and role.

## Start here by task

| Request | Owner and source | Related consumers | Verification |
| --- | --- | --- | --- |
| Individual Theory & Concepts, People or Feedback artwork | [Job 1](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md), [Card Standards](Card%20Standards%20v1.md), canonical [Drawings](Drawings/) / [Feedback](Feedback/) | Root-level catalogues, question map, compositions | [Job 1 Evidence](Job%201%20Evidence%20v1.md), SVG parsing, factual review and rendered card |
| Combined People or All Answers | [Job 2](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md), canonical [Drawings](Drawings/) | Source-card slots, approved question/variation identity, Job 3 | [Job 2 Evidence](Job%202%20Evidence%20v1.md), educational and rendered relationship review |
| Study Guide card selection, responsive width or accepted-card updates | [Job 3](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md), [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide) | Cross-repository mapping and deployed Companion | [Job 3 Evidence](Job%203%20Evidence%20v1.md), target rendering and readback |
| Public standalone Triangles, 3D camera or terminal glyphs | [Triangles source and release](../Applications/Triangles/README.md), [terminal object architecture](../Applications/Triangles/Documentation/Terminal%20Object%20Audit.md), [native camera and geometry](../Applications/Triangles/src/components/runtime/geometry.js), [terminal artwork dispatch](../Applications/Triangles/src/components/runtime/object-definitions.js) | [Gallery shared transport](../Applications/Triangles/src/component-gallery-adapter.js), [Gallery presentation](../Applications/Triangle%20Gallery/README.md) | [Standalone release qualification](../Applications/Triangles/tools/prepare_release.py), Pages receipt and live readback |
| Private Study Guide Triangle behaviour | [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide), historical [Job 4](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%204.md) | Private Study Guide renderer, keyboard/OBS interactions | [Job 4 Evidence](Job%204%20Evidence%20v1.md), current private qualification and behavioural parity |
| Interactive Drawing Library or Triangle previews | [Job 5](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%205.md), canonical [Library App v1.js](Library%20App%20v1.js) and [Library Styles v1.css](Library%20Styles%20v1.css) | Runtime `App/`, catalogues, live site | [Job 5 Evidence](Job%205%20Evidence%20v1.md), interactive browser behaviour |
| Dinosaur anatomy and editable fossil-informed artwork | [Job 6](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%206.md), [Job 6 Evidence](Job%206%20Evidence%20v1.md) | Canonical artwork, source-linked anatomy and scientific/editability constraints; confirm current checklist before implementation | Actual editable SVGs, source evidence, rendering checks and explicit acceptance |
| Publication and live availability | [Shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md), [Drawing Library README](README.md) | GitHub Pages and separately managed Study Guide site | Published SHA, served assets and live readback |

## Public Triangle function navigation

For a 3D terminal or Gallery rendering issue: [native camera](../Applications/Triangles/src/components/runtime/geometry.js) → [projection](../Applications/Triangles/src/components/runtime/geometry.js) → [terminal dispatch](../Applications/Triangles/src/components/runtime/object-definitions.js) → [Gallery transport and camera forwarding](../Applications/Triangles/src/component-gallery-adapter.js). [Terminal semantics](../Applications/Triangles/Documentation/Terminal%20Object%20Audit.md) and [standalone release](../Applications/Triangles/README.md) are separate authorities. The [Gallery presentation owner](../Applications/Triangle%20Gallery/README.md) does not own native geometry.

## Find a canonical artwork file

Use the [Artwork Index](Artwork%20Index/README.md) for direct canonical links, [Feedback by original question number](Artwork%20Index/Feedback/README.md) for the largest folder, or [knowledge-prefixed concepts](Artwork%20Index/Other/Knowledge.md) for a narrower search. Verify the matching catalogue record before editing. The normal Prepare Library command refreshes and checks browse-only indexes along with mirror preparation. For targeted navigation work, use `python3 "docs/Artwork Index/Refresh Index.py" --write` or `--check`.

## Canonical sources versus generated mirrors

| Canonical editing source | Generated/navigation counterpart | Relationship |
| --- | --- | --- |
| `docs/Drawings/*.svg`, `docs/Feedback/*.svg` | `docs/Artwork/<category>/*.svg` | Generated artwork mirror; original URLs remain authoritative |
| `docs/Library App v1.js`, `docs/Library Styles v1.css` | `docs/App/` | Runtime mirror loaded by site |
| `docs/*Catalogue v1.js` | `docs/Catalogues/` | Catalogue mirror loaded by site |
| `docs/Question Card Map v1.json` | `docs/Mappings/` | Mapping mirror |
| Canonical `docs/*.py` (except the Drawing Library builder's compatibility wrapper) | `docs/Scripts/` | Generated script mirror; `Applications/Drawing Library/Build Library Site.py` owns the site builder, while `docs/Build Library Site.py` remains a supported command wrapper |
| `docs/Feedback Templates/`, `docs/Composition Templates/` | `docs/Templates/` | Template mirrors |
| `Applications/Exposure Therapy Workshop/Exposure Therapy Workshop v1.2.html` | `docs/Exposure Therapy Workshop v1.2.html` and published `Workshops/` URL | Canonical application source is outside `docs/`; both public URLs are generated compatibility outputs |

Use [Organized Folders v1](Organized%20Folders%20v1.md) for exact paths and [current dependency checks](README.md) for observed consumers. `docs/index.html` is the page entry point, not a substitute for source authority. The browser's local edits are not GitHub commits.

## Relationship types and change-impact procedure

Reuse the repository Knowledge Web's seven distinct edge types: **runtime** (imports/loads), **specification** (defines contract), **verification** (tests), **governance** (constraints), **navigation** (links), **semantic** (conceptual relation), **provenance** (historical evidence). A link or nearby file does not establish a runtime dependency. A provenance document does not override a current approved job.

1. Identify the user's actual task, repo, branch, job, question/variation and accepted source revision.
2. Locate the canonical source through the table above, not from the current folder name or an organised mirror.
3. Inspect the exact catalogue entries, source-slot `data-source` links, mappings, runtime consumers and target deployment route relevant to that change. Use [Card Links v1.py](Card%20Links%20v1.py) for card-use/rename impact rather than deleting old paths by hand.
4. Modify the canonical source and preserve approved work. Refresh the source index using `python3 "docs/Prepare Library v1.py" --write` and `--check`; build the published compatibility files in an isolated directory with `Build Library Site.py`.
5. Check automated validation **and** actual relevant rendered or live behaviour; record exact revisions and limitations in the job's evidence file. Do not equate a commit, mirror update or syntax check with live publication.
6. If an expected source or relation is missing, use [wrong-entry recovery](AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing) and escalate only genuine blocked decisions. Use the repository computing authorization in `CLAUDE.md`: permitted local or verified self-hosted execution, or free standard GitHub-hosted Actions on this public repository when the task authorizes it. Never use paid computing or limited allowances without explicit task-specific permission.

## Execution-route recovery after navigation

Navigation is not execution. Once the canonical files and validation commands are known, inspect the tools actually available in the current session before attempting a checkout. Use an existing complete local checkout when Git, Python and Node are executable. If cloning fails (including DNS/network failure), do not interpret that failure as loss of GitHub access: test the connected GitHub file/read/write capabilities independently, then look for an accessible verified owner-computer/self-hosted execution route or an existing authorized free public-repository workflow. Read workflow triggers, `runs-on`, permissions, side effects and costs before any dispatch or source write.

A GitHub contents connector can make source edits but cannot execute local Python by itself. The source validation workflow builds a complete staged site, and Publish Drawing Library deploys only the validated build output. Canonical artwork, catalogues and indexes remain source; compatibility assets are never committed.

After integration, follow `docs/README.md` for Pages and inspect the **specific edited card**, not only representative assets or the Q2 browser fixture. A passing source check, merge or representative live workflow is not proof of that card's visual correctness or publication. Record the exact source revision, executed checks and observed live asset. Do not claim an execution route has been tested merely because it is documented.

## Wrong-level recovery and validation scenarios

| Entry point | Correct recovery |
| --- | --- |
| An SVG under `Artwork/` | Return to canonical `Drawings/` or `Feedback/`; locate its catalogue and original question identity |
| JavaScript under `App/` or `Catalogues/` | Find its root-level `docs/` canonical counterpart and runtime consumer |
| Script under `Scripts/` | Run the original `docs/*.py` from the repository root |
| A Combined People image in the Study Guide | Determine whether the task belongs to Job 2 composition or Job 3 deployed selection |
| An old job heading or historical knowledge document | Read the current job checklist and owner-approved standards before acting |
| A GitHub commit that does not appear live | Follow shared release, compare served assets and actual rendered state |

**Test expectation:** For each scenario, an agent identifies the repository, current task owner, canonical path, affected consumers and verification surface *before* changing anything. This table describes navigation checks; it does not claim an independent AI trial has passed.

## Related entry points

[Root CLAUDE.md](../CLAUDE.md) · [Drawing Library AGENTS](AGENTS.md) · [Drawing Library README](README.md) · [Organized Folders](Organized%20Folders%20v1.md) · [Repository Knowledge Web](../Reasoning/Documentation/Knowledge%20Web.md) · [Shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md)

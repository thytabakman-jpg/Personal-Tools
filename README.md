# Personal Tools and My Drawing Library

**For agents entering through this document:**

**Root structure:** Applications own user-facing products; Reasoning owns the native tool system; Infrastructure owns repository operations and batch entry points; Archive retains non-authoritative evidence; `docs/` remains the Pages publication tree and contains canonical Drawing Library assets.

**Fast navigation:** Choose the task owner below, edit its canonical source, inspect a real consumer and run existing relevant verification. Publication is separate from a source change.

**AI section map:** [Canonical owner](#start-here-choose-the-canonical-owner) · [Ownership and verification](#ownership-boundaries-and-verification-rules) · [Root inventory](#root-directory-map) · [Native tool routes](Reasoning/Documentation/Operations.md#personal-tools-native-reasoning-tool-routes) · [Portable release procedure](Reasoning/Documentation/Operations.md#portable-release-synchronization). Select one route for the task; the others are references, not additional steps.

**3D object ownership and repair:** For all individual Triangle objects, start with the [full object collection route](Applications/Triangles/README.md#all-3d-objects-ownership-and-scope). The 27 reviewed terminal identities are one subset, not the full collection. For terminal-specific assessment, use the [terminal-object route](Applications/Triangles/README.md#terminal-object-assessment-find-the-right-tools-first).

## Starting Point


### Start here: choose the canonical owner

Choose the task's canonical owner in the table below; the [operations guide](Reasoning/Documentation/Operations.md) covers exceptional paths and evidence boundaries. Open its local guide, inspect the editable implementation and at least one real consumer, then use its existing verification and publication route. A passing source test, merged commit and live deployment are different outcomes; report each accurately.

| Request | First owner | Verification or release |
|---|---|---|
| Educational SVG, Feedback, People or catalogue | [Drawing Library task router](docs/README.md) | [Library release guide](Infrastructure/Visual%20Operations/CLAUDE%20Release.md) |
| Native 3D geometry, motion, OBS or Triangle endpoints | [Standalone Triangles](Applications/Triangles/README.md) | [Triangles release procedure](Applications/Triangles/README.md#start-here-change--live-website) |
| Gallery object order or category membership | [Gallery catalogue](Applications/Triangle%20Gallery/Triangle%20Gallery%20Catalogue.js) via [Gallery README](Applications/Triangle%20Gallery/README.md) | [Qualified Triangles release](Applications/Triangles/README.md) then [Pages publisher](.github/workflows/publish-drawing-library.yml) |
| Gallery interface, rotation or object inspection | [Triangle Gallery](Applications/Triangle%20Gallery/README.md) | [Existing Pages publisher](.github/workflows/publish-drawing-library.yml) |
| Combined Study Guide and learner-facing deployment | [Private Study Guide authority](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [Private deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) |
| Public-safe Study Guide modules in this repository | [Reviewed source group](Applications/Study%20Guide/README.md) | [Study Guide verification contract](Applications/Study%20Guide/README.md); not a live deployment |
| Python tools and tool selection | [Tool documentation](Reasoning/Documentation/README.md) | [Specifications](Reasoning/Documentation/Tool%20Specifications/) and [Tests](Reasoning/Tests/) |
| Portable runtime and ChatGPT Library refresh | [GitHub integration](Reasoning/Documentation/Integration/README%20GitHub%20Integration.md) | [Portable README generation contract](Reasoning/Documentation/Integration/README%20GitHub%20Integration.md#portable-readme-generation-contract) |
| Existing root batch commands | [Execution index](Infrastructure/Execution/README.md) | [Execution contracts](Infrastructure/Execution/README.md) and exact caller |

**Authority:** Each asset has one editable owner. Generated pages, mirrors, indexes and historical receipts are not alternate sources. Follow the more specific current owner when descriptions differ, and confirm actual code and consumers rather than trusting documentation alone.

**Runner authority for this public repository:** For standalone Triangles/Gallery qualification, follow the active [Windows build workflow](.github/workflows/build-triangles-on-change.yml) and [release recovery owner](Applications/Triangles/Documentation/Release%20and%20Verification.md#execution-recovery-when-a-release-stalls). Its standard GitHub-hosted Windows runner is the documented free public-repository route; do not replace its `runs-on` with `self-hosted` merely because the user prohibits paid or limited minutes. Self-hosted is an optional verified alternative, not a repository-wide default. Inspect run queue and runner availability before changing selectors. This rule is scoped to this public release and does not override stricter rules for private workflows.

**Execution:** Make a scoped repair, verify affected behaviour with existing checks, integrate it into `main`, and follow the affected application's existing publication and live-verification route for repository repairs. A source-only assessment or an explicitly requested unpublished experiment is not a publication task; label its outcome accordingly. Do not introduce extra gates, workflows or paid compute. Before moving or deleting a file, trace actual imports, references, generated paths and live URLs.

**Other entry points (reference, not additional steps):** [Root directory map](#root-directory-map) for inventory; [Documentation](Reasoning/Documentation/README.md) and [Knowledge Web](Reasoning/Documentation/Knowledge%20Web.md) for tool semantics; [agent instructions](CLAUDE.md) for AI-specific operation.

## Ownership and Authority


### Ownership boundaries and verification rules

The [canonical-owner table](#start-here-choose-the-canonical-owner) is the single task-selection route. The [repository tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) is the file inventory, not an alternative editing authority. Visual applications and educational artwork have separate owners; Python tools live under [`Core/`](Reasoning/Core/) and [`Tools/`](Reasoning/Tools/). For agent-specific instructions use [`CLAUDE.md`](CLAUDE.md) and [`docs/AGENTS.md`](docs/AGENTS.md); for wrong-entry recovery use the [Drawing Library recovery guide](docs/AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing).

**Evidence rule:** A documented release procedure is not evidence that a release ran. For Triangles, verify separately: (1) source merged, (2) [`prepare_release.py`](Applications/Triangles/tools/prepare_release.py) qualification passed, (3) the four generated `docs/Triangles/` artifacts and receipt match the qualified output, and (4) GitHub Pages deployed and live URLs were read back. The committed [`release.json`](docs/Triangles/release.json) records a specific source revision; compare it to the current implementation before claiming recent repairs are live. The [Pages workflow](.github/workflows/publish-drawing-library.yml) currently specifies `ubuntu-latest`; check actual runner access, cost and deployment evidence rather than assuming self-hosted publication.

**Authority rule:** One canonical editing source per asset or implementation. Generated mirrors, public pages, galleries and indexes are consumers or navigation aids, not competing editing locations. A link to another repository does not transfer ownership. Preserve distinct educational SVGs and interactive 3D objects; do not conflate them merely because both depict Triangles.

**Complete-change rule:** Every assigned structural repair includes its own scoped dependency inspection, source changes, consumer/path updates, relevant tests, integration into `main`, affected publication, live verification, and direct repair of stale README/AGENTS text. Do not close a phase with only an audit, plan, draft or unmerged pull request, passing source test, or unverified deployment. A larger unfinished quality target does not block independently complete, qualified repairs from merging and publishing. Draft pull requests are for genuine blockers or explicitly requested review, not an automatic holding state for routine repairs. If a genuine blocker prevents completion, identify the exact blocker and leave the phase explicitly incomplete. Never use paid or limited compute without task-specific authorization.

**Structural migration rule:** Move or delete files only after tracing actual imports, generated paths, workflow references, catalogue references and external URLs. Repair consumers in the same change. Keep compatibility paths only where an identified live consumer requires them; avoid permanent forwarding layers for unverified hypothetical consumers. Later phases update their affected navigation in place, rather than accumulating addenda.


### Cross-system ownership boundaries

This repository owns its canonical Drawing Library artwork, website source and Personal Tools implementations. It owns the explicitly reviewed public-safe Study Guide application source in [Applications/Study Guide](Applications/Study%20Guide/README.md), while ICC-System retains private educational data, integrated assembly and publication. Consuming Library artwork alone does not transfer that artwork's ownership. For educational application edits, start at [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md); for its publication, follow the [Study Guide deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). For existing ICC128 runtime changes, start at [Take-5](https://github.com/thytabakman-jpg/Take-5/blob/main/MIGRATION_STATE.yaml). For the shared repository portfolio map, follow [Research-System routing](https://github.com/thytabakman-jpg/Research-System/blob/main/portfolio-operations/README.md#repository-routing).

These links are routing guidance only; they do not transfer ownership, approve source migration, or authorize deployment. Confirm the destination's current authority and live state before changing downstream consumers.

## Navigation


### Root directory map

| Directory | Responsibility | First stop |
|---|---|---|
| [`Applications/`](Applications/) | User-facing applications, local source, tests and guidance | [Drawing Library](Applications/Drawing%20Library/README.md), [Triangles](Applications/Triangles/README.md), [Gallery](Applications/Triangle%20Gallery/README.md), [Study Guide](Applications/Study%20Guide/README.md) |
| [`Reasoning/`](Reasoning/) | Tools, shared foundations, ICC, reasoning specifications and regression suite | [Reasoning guide](Reasoning/README.md) |
| [`Infrastructure/`](Infrastructure/) | Repository-wide automation, execution entry points and integration | [Infrastructure guide](Infrastructure/README.md) |
| [`Archive/`](Archive/) | Retained evidence, not current operating instructions | Locate current owner before using evidence |
| [`docs/`](docs/) | GitHub Pages and canonical Drawing Library artwork | [Drawing Library guide](docs/README.md) |
| [`.github/`](.github/) | GitHub configuration and workflows | [Workflows](.github/workflows/) |
| [`.claude/`](.claude/) | Agent-specific configuration | [Claude guide](CLAUDE.md) |

Repository-wide entry files are README, CLAUDE and .gitignore. Use [the architecture contract](Infrastructure/Repository%20Target%20Architecture.md) for ownership rules. No central repository-wide Documentation or Tests folder remains. The reasoning runtime preserves its established package-relative module names and archive layout: from a repository checkout use `cd Reasoning` for native imports and tests. From a portable archive use the archive root.

### Task-oriented documentation

- [Visual job plans](Infrastructure/Visual%20Operations/Claude%20Jobs/README.md) and [technical context](Infrastructure/Visual%20Operations/Claude%20Extended%20Context/README.md).
- [Integration and release](Infrastructure/Visual%20Operations/README.md).
- [Batch execution](Infrastructure/Execution/README.md).
- [Reasoning source and documentation](Reasoning/Documentation/README.md).

Before moving any source, identify its consumer and publication boundary. Archive evidence is not current guidance; the active owner and its tests govern.

### Repository directory

This directory is synchronized from a private registry. Follow each repository's own instructions for its authoritative source and release process.

| Repository | Purpose |
|---|---|
| [`AI-Conversation-Exporter`](https://github.com/thytabakman-jpg/AI-Conversation-Exporter) | Conversation export utilities |
| [`Local-File-Renamer`](https://github.com/thytabakman-jpg/Local-File-Renamer) | Local file renaming |
| [`PaperForge`](https://github.com/thytabakman-jpg/PaperForge) | Document tooling |
| [`Personal-Tools`](https://github.com/thytabakman-jpg/Personal-Tools) | Drawing Library and personal tools |
| [`Take-2`](https://github.com/thytabakman-jpg/Take-2) | Earlier Take generation |
| [`Take-3`](https://github.com/thytabakman-jpg/Take-3) | Earlier Take generation |
| [`Take-4`](https://github.com/thytabakman-jpg/Take-4) | Earlier Take generation |
| [`Take-5`](https://github.com/thytabakman-jpg/Take-5) | Working ICC controller |

<!-- REPOSITORY-DIRECTORY:END -->

## Operating Instructions


### Direct route: Exposure Therapy Workshop

Edit the [canonical Workshop source](Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html), not the generated [root public Workshop URL](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) or [Workshops compatibility URL](https://thytabakman-jpg.github.io/Personal-Tools/Workshops/Exposure%20Therapy%20Workshop%20v1.2.html). [Build Library Site](docs/Build%20Library%20Site.py) stages both byte-identical URLs using the existing [Sync Library](docs/Sync%20Library%20v1.py) mirror contract. The embedded renderer is preserved during the internal move; future renderer deduplication is a separate verified phase.

### Direct route: standalone Triangles

For standalone [Tzvi's Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) or OBS clean display, go to the [independent release procedure](Applications/Triangles/README.md#start-here-change--live-website). Personal-Tools owns the canonical public application and reviewed generated artifacts under `docs/Triangles/`; the existing Pages workflow publishes them. The private Study Guide compatibility copy in ICC-System is not an independent standalone release authority. Do not modify or deploy the Study Guide as part of standalone publication.


### Operations reference

For execution, tool selection, collaboration, release and verification, use the [canonical Personal Tools operations guide](Reasoning/Documentation/Operations.md). It owns the detailed procedures; this README is the repository entry point.


## Local documentation entry points

- [Applications index](Applications/README.md): choose the editable product owner before changing user-facing applications.
- [Native tool implementations](Reasoning/Tools/README.md): locate and run the actual reasoning tool, with [agent execution boundaries](Reasoning/Tools/AGENTS.md).
- [Reasoning core](Reasoning/Core/README.md): shared tool services, separate from individual tool specifications.

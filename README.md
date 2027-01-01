# Personal Tools and My Drawing Library

Historical case studies and superseded policies are kept in [archived README evidence](Documentation/History/Readme%20Evidence/README.md), not in the active operating instructions.

**Fast navigation:** Choose the task owner in the table below. Edit that owner's canonical source, inspect a real consumer, use the existing focused verification, then verify publication separately if the task requires a live change. The later sections are detailed reference material, not additional mandatory stages. If guidance appears inconsistent, use the current, task-specific owner and verify against code and consumers.

**AI section map:** [Canonical owner](#start-here-choose-the-canonical-owner) · [Detailed task routes](#start-here-task-ownership-and-navigation) · [Root inventory](#root-directory-map) · [Native tool routes](Documentation/Operations.md#personal-tools-native-reasoning-tool-routes) · [Portable release procedure](Documentation/Operations.md#portable-release-synchronization). Select one route for the task; the others are references, not additional steps.

## Start here: choose the canonical owner

Choose the task's canonical owner in the table below; [the detailed task router](#start-here-task-ownership-and-navigation) covers exceptional paths and evidence boundaries. Open its local guide, inspect the editable implementation and at least one real consumer, then use its existing verification and publication route. A passing source test, merged commit and live deployment are different outcomes; report each accurately.

| Request | First owner | Verification or release |
|---|---|---|
| Educational SVG, Feedback, People or catalogue | [Drawing Library task router](docs/README.md) | [Library release guide](Documentation/Integration/CLAUDE%20Release.md) |
| Native 3D geometry, motion, OBS or Triangle endpoints | [Standalone Triangles](Applications/Triangles/README.md) | [Triangles release procedure](Applications/Triangles/README.md#start-here-change--live-website) |
| Gallery interface, rotation or object inspection | [Triangle Gallery](Applications/Triangle%20Gallery/README.md) | [Existing Pages publisher](.github/workflows/publish-drawing-library.yml) |
| Combined Study Guide and learner-facing deployment | [Private Study Guide authority](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [Private deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) |
| Public-safe Study Guide modules in this repository | [Reviewed source group](Applications/Study%20Guide/README.md) | [Study Guide verification contract](Applications/Study%20Guide/README.md); not a live deployment |
| Python tools and tool selection | [Tool documentation](Documentation/README.md) | [Specifications](Documentation/Tool%20Specifications/) and [Tests](Tests/) |
| Portable runtime and ChatGPT Library refresh | [GitHub integration](Documentation/Integration/README%20GitHub%20Integration.md) | [Portable README generation contract](Documentation/Integration/README%20GitHub%20Integration.md#portable-readme-generation-contract) |
| Existing root batch commands | [Execution index](Documentation/Execution/README.md) | [Execution contracts](Documentation/Execution/README.md) and exact caller |

**Authority:** Each asset has one editable owner. Generated pages, mirrors, indexes and historical receipts are not alternate sources. Follow the more specific current owner when descriptions differ, and confirm actual code and consumers rather than trusting documentation alone.

**Execution:** Make a scoped repair, verify the affected behaviour using existing checks, integrate and publish only where the task requires publication. Do not introduce extra gates, workflows or paid compute. Before moving or deleting a file, trace actual imports, references, generated paths and live URLs.

**Other entry points (reference, not additional steps):** [Root directory map](#root-directory-map) for inventory; [Documentation](Documentation/README.md) and [Knowledge Web](Documentation/Knowledge%20Web.md) for tool semantics; [agent instructions](CLAUDE.md) for AI-specific operation; [archived README evidence](Documentation/History/Readme%20Evidence/README.md) for historical context only.

## Root file placement and wrong-entry recovery

The root is an entry point, not a default storage location. Keep application implementation under [`Applications/`](Applications/), educational canonical artwork and its publishing instructions under [`docs/`](docs/README.md), general Python utilities under [`Core/`](Core/) or [`Tools/`](Tools/), verification under [`Tests/`](Tests/), and historical evidence under [`Historical Records/`](Historical%20Records/). Root-level batch executables remain at their current paths until their actual callers, workflows and external consumers have been traced; their presence is not permission to relocate them.

For an unfamiliar file, first decide whether it is **canonical source, generated publication, navigation index, or historical evidence**. Then follow [task ownership](#start-here-task-ownership-and-navigation) and the relevant local README. Confirm imports, build scripts, consumers and current published behaviour before editing or moving anything. A documentation link alone does not establish that its target is the active implementation.

## Start here: task ownership and navigation

This repository contains two major ownership domains: the [visual applications and Drawing Library](Applications/), with canonical educational artwork and the public Library site under [docs/](docs/README.md), and [Personal Tools Python utilities](Documentation/README.md), with implementation under [Core/](Core/) and [Tools/](Tools/). Within the visual domain, standalone [Triangles](Applications/Triangles/README.md), [Triangle Gallery](Applications/Triangle%20Gallery/README.md), [Exposure Therapy Workshop](Applications/Exposure%20Therapy%20Workshop/) and the reviewed [Study Guide source group](Applications/Study%20Guide/README.md) have distinct source and publication boundaries. **Choose the owner by task, not by the current folder or a similar-looking filename.** The current [repository tree](https://github.com/thytabakman-jpg/Personal-Tools/tree/main) is the inventory; the links below identify the editing authority.

| Task | Canonical starting point | Publication or verification |
|---|---|---|
| Find, create, or edit educational SVGs | [Drawing Library task router](docs/README.md), [Drawings](docs/Drawings/), [Feedback](docs/Feedback/) | [Library release procedure](Documentation/Integration/CLAUDE%20Release.md) |
| Inspect Triangle 3D artwork or change geometry and animation | [Canonical Triangles application](Applications/Triangles/) | [Independent release procedure](Applications/Triangles/README.md#start-here-change--live-website) |
| Change Library or Triangle Gallery interface | [Drawing Library source and task router](docs/README.md); [canonical Gallery application](Applications/Triangle%20Gallery/) | [Pages publishing workflow](.github/workflows/publish-drawing-library.yml) |
| Change Python tools | [Core](Core/), [Tools](Tools/), [Personal Tools documentation](Documentation/README.md) | [Tests](Tests/) and task-specific verification |
| Find an agent's task-specific instructions | [Agent entry point](CLAUDE.md), [Drawing Library agent instructions](docs/AGENTS.md) | The relevant source-specific release procedure |
| Recover from an unfamiliar or generated path | [Drawing Library wrong-entry recovery](docs/AGENTS.md#wrong-entry-recovery-find-the-right-level-before-editing) | Verify canonical source and actual consumer before editing |

**Evidence rule:** A documented release procedure is not evidence that a release ran. For Triangles, verify separately: (1) source merged, (2) [`prepare_release.py`](Applications/Triangles/tools/prepare_release.py) qualification passed, (3) the four generated `docs/Triangles/` artifacts and receipt match the qualified output, and (4) GitHub Pages deployed and live URLs were read back. The committed [`release.json`](docs/Triangles/release.json) records a specific source revision; compare it to the current implementation before claiming recent repairs are live. The [Pages workflow](.github/workflows/publish-drawing-library.yml) currently specifies `ubuntu-latest`; check actual runner access, cost and deployment evidence rather than assuming self-hosted publication.

**Authority rule:** One canonical editing source per asset or implementation. Generated mirrors, public pages, galleries and indexes are consumers or navigation aids, not competing editing locations. A link to another repository does not transfer ownership. Preserve distinct educational SVGs and interactive 3D objects; do not conflate them merely because both depict Triangles.

**Complete-change rule:** Every assigned structural repair includes its own scoped dependency inspection, source changes, consumer/path updates, relevant tests, integration into `main`, affected publication, live verification, and direct repair of stale README/AGENTS text. Do not close a phase with only an audit, plan, unmerged branch, passing source test, or unverified deployment. If a genuine blocker prevents completion, identify the exact blocker and leave the phase explicitly incomplete. Never use paid or limited compute without task-specific authorization.

**Structural migration rule:** Move or delete files only after tracing actual imports, generated paths, workflow references, catalogue references and external URLs. Repair consumers in the same change. Keep compatibility paths only where an identified live consumer requires them; avoid permanent forwarding layers for unverified hypothetical consumers. Later phases update their affected navigation in place, rather than accumulating addenda.

## Direct route: Exposure Therapy Workshop

Edit the [canonical Workshop source](Applications/Exposure%20Therapy%20Workshop/Exposure%20Therapy%20Workshop%20v1.2.html), not the generated [root public Workshop URL](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) or [Workshops compatibility URL](https://thytabakman-jpg.github.io/Personal-Tools/Workshops/Exposure%20Therapy%20Workshop%20v1.2.html). [Build Library Site](docs/Build%20Library%20Site.py) stages both byte-identical URLs using the existing [Sync Library](docs/Sync%20Library%20v1.py) mirror contract. The embedded renderer is preserved during the internal move; future renderer deduplication is a separate verified phase.

## Direct route: standalone Triangles

For standalone [Tzvi's Triangles](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) or OBS clean display, go to the [independent release procedure](Applications/Triangles/README.md#start-here-change--live-website). Personal-Tools owns the canonical public application and reviewed generated artifacts under `docs/Triangles/`; the existing Pages workflow publishes them. The private Study Guide compatibility copy in ICC-System is not an independent standalone release authority. Do not modify or deploy the Study Guide as part of standalone publication.

## Cross-system ownership boundaries

This repository owns its canonical Drawing Library artwork, website source and Personal Tools implementations. It owns the explicitly reviewed public-safe Study Guide application source in [Applications/Study Guide](Applications/Study%20Guide/README.md), while ICC-System retains private educational data, integrated assembly and publication. Consuming Library artwork alone does not transfer that artwork's ownership. For educational application edits, start at [ICC-System Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md); for its publication, follow the [Study Guide deployment contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md). For existing ICC128 runtime changes, start at [Take-5](https://github.com/thytabakman-jpg/Take-5/blob/main/MIGRATION_STATE.yaml). For the shared repository portfolio map, follow [Research-System routing](https://github.com/thytabakman-jpg/Research-System/blob/main/portfolio-operations/README.md#repository-routing).

These links are routing guidance only; they do not transfer ownership, approve source migration, or authorize deployment. Confirm the destination's current authority and live state before changing downstream consumers.

## Task-oriented documentation shelves

- [Claude jobs](Documentation/Claude%20Jobs/README.md): six active job plans and their evidence.
- [Claude technical context](Documentation/Claude%20Extended%20Context/README.md): shared and job-specific references.
- [Integration and release](Documentation/Integration/README.md): publishing and integration contracts.
- [Execution files](Documentation/Execution/README.md): root scripts and their path dependencies.
- [Design proposals](Documentation/Design%20Proposals/Study%20Guide%20Card%20Colour%20System%20v1.1.md): proposed card colour treatment, not an approved blanket rule.

The Claude job plans, technical contexts and integration contracts are physically located in these Documentation shelves. The execution shelf indexes the still-rooted batch files; none of the shelves duplicates a canonical file.

## Root directory map

The folders below are the current top-level layout. This map describes **existing locations**, not proposed moves.

| Directory | Role | First stop |
|---|---|---|
| [`.claude/`](.claude/) | Claude-specific agent support and configuration. | [`CLAUDE.md`](CLAUDE.md) |
| [`.github/`](.github/) | GitHub configuration, automation and workflow definitions. | [`.github/workflows/`](.github/workflows/) |
| [`Applications/`](Applications/) | Canonical source for public visual applications, including the reviewed Study Guide code group. | [`Applications/Study Guide/README.md`](Applications/Study%20Guide/README.md) |
| [`Benchmarks/`](Benchmarks/) | Performance and comparison fixtures. | [`Benchmarks/`](Benchmarks/) |
| [`Core/`](Core/) | Personal Tools Python implementation. | [Python tool selection and boundaries](Documentation/README.md#tool-selection-and-boundaries) |
| [`Documentation/`](Documentation/) | Personal Tools specifications and supporting documentation. | [`Documentation/README.md`](Documentation/README.md) |
| [`ICC/`](ICC/) | ICC execution entry point and its contract. | [`ICC/`](ICC/) |
| [`Historical Records/`](Historical%20Records/) | Retained historical material, not current operating instructions. | [`Historical Records/`](Historical%20Records/) |
| [`Maintenance/`](Maintenance/) | Maintenance and repository repair utilities. | [`Maintenance/`](Maintenance/) |
| [`Tests/`](Tests/) | Personal Tools regression and validation tests. | [`Tests/`](Tests/) |
| [`Tools/`](Tools/) | Personal Tools modules and tool implementations. | [`Tools/`](Tools/) |
| [`docs/`](docs/) | Published Drawing Library, canonical SVGs, application, catalogues and compatibility mirrors. | [`docs/README.md`](docs/README.md) |

**Root-level file groups:** [`README.md`](README.md) and [`CLAUDE.md`](CLAUDE.md) are orientation entry points; the four batch files remain executable inputs and entry points. The six job plans, seven technical contexts and two integration contracts now live in their respective Documentation shelves. The colour-system proposal lives in [`Documentation/Design Proposals/`](Documentation/Design%20Proposals/).

**Safe-cleanup gate:** Before relocating a root file, verify its exact-path consumers in workflows, scripts, documentation, external links and published pages. Update and validate consumers before deleting the old path. A navigation-only cleanup is preferable to an unverified move.

**Root file placement:** The root-level batch scripts ([`Batch Execution v1.py`](Batch%20Execution%20v1.py), [`Batch Execution v1.1.py`](Batch%20Execution%20v1.1.py), [`Private Batch v1.py`](Private%20Batch%20v1.py)) and [`Public Batch v1.json`](Public%20Batch%20v1.json) are operational entry points or supporting inputs. Do not relocate them merely for visual tidiness: inspect their callers, workflow paths and documentation references first. The [Study Guide Card Colour System v1.1](Documentation/Design%20Proposals/Study%20Guide%20Card%20Colour%20System%20v1.1.md) is a working design proposal, not an approved global recolouring rule. The [Claude Extended Context index](Documentation/Claude%20Extended%20Context/README.md) files are companions to the numbered job plans, not separate jobs.

**Change rule:** Preserve existing links and working commands. Before moving a file, search its references, update consumers, verify the new path and published behavior, then remove the old path only when safe.

---


## Operations reference

For execution, tool selection, collaboration, release and verification, use the [canonical Personal Tools operations guide](Documentation/Operations.md). It owns the detailed procedures; this README is the repository entry point.

## Repository directory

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

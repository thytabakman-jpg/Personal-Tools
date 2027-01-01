# Visual Sites Architecture: Living Execution Plan

**Status:** Standalone Triangles transfer complete. Study Guide application transfer in progress. Drawing Library, Gallery and Workshop source ownership repairs complete.

**Next action:** Qualify the 17 already-transferred, public-reviewed but not-yet-private-pinned Study Guide files by dependency group; do not copy them again. The 19-module private pin and synthetic integration fixture already exist. Background: [Personal-Tools PR #68](https://github.com/thytabakman-jpg/Personal-Tools/pull/68) and [ICC PR #76](https://github.com/thytabakman-jpg/ICC-System/pull/76). Identify the next public-cleared source group, qualify it with synthetic fixtures, then establish the private integrated build without changing the live publisher.

**Purpose:** This is the current execution plan, not a history of every completed repair. Completed work lives in linked repository instructions, PRs and workflow runs. Update this page when the active boundary or next action changes.

## 1. Goal and operating boundaries

Keep one canonical editable source for each approved visual application while preserving its existing published route and integrations.

| Application | Editable source | Publication / operational boundary | Status |
| --- | --- | --- | --- |
| [Drawing Library](../../Applications/Drawing%20Library/README.md) | Public site builder in `Applications/Drawing Library/`; canonical SVGs in `docs/Drawings/` and `docs/Feedback/`; stable library runtime source in `docs/` | [GitHub Pages](https://thytabakman-jpg.github.io/Personal-Tools/) and isolated Library build | Complete |
| [Triangle Gallery](../../Applications/Triangle%20Gallery/README.md) | `Applications/Triangle Gallery/` | [Gallery route](https://thytabakman-jpg.github.io/Personal-Tools/Triangle%20Gallery.html) | Complete |
| [Exposure Therapy Workshop](../../Applications/Exposure%20Therapy%20Workshop/) | `Applications/Exposure Therapy Workshop/` | [Workshop route](https://thytabakman-jpg.github.io/Personal-Tools/Exposure%20Therapy%20Workshop%20v1.2.html) | Complete |
| [Standalone Triangles](../../Applications/Triangles/README.md) | `Applications/Triangles/staged/` and its qualified build tooling | [Standalone route](https://thytabakman-jpg.github.io/Personal-Tools/Triangles/) | Complete; physical OBS Interact not independently tested |
| [Study Guide](../../Applications/Study%20Guide/README.md) | Reviewed public-safe code group in `Applications/Study Guide/`; private source/data and assembly in [ICC Study Guide](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/README.md) | [Existing private Study Guide site](https://tzvis-study-guide.victoriouslarch1.chatgpt.site/) and [private publisher](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md) | In progress; no production cutover |

The application folder is not automatically a deployment owner. Preserve the distinct public Pages and private Study Guide release processes, existing URLs, OBS behaviour, learner state, overrides, canonical artwork, rollback and historical source identities.

## 2. Current source boundaries

### Public Personal-Tools

- `Applications/Study Guide/owned-source.json` enumerates the reviewed transferred source; `README.md` and `AGENTS.md` define its limits. Its synthetic fixtures are tests, not a public or production Study Guide.
- `Applications/Triangles/` owns standalone renderer source and its qualified generated `docs/Triangles/` output. Public output is not an independent editable source.
- `Applications/Drawing Library/Build Library Site.py` is the site builder. `docs/Build Library Site.py` is a compatibility wrapper. Library originals and approved compatibility routes retain their established locations.
- `Applications/Triangle Gallery/` and `Applications/Exposure Therapy Workshop/` own their respective application sources.
- `docs/App/`, `docs/Catalogues/`, `docs/Mappings/`, `docs/Scripts/`, `docs/Templates/` and `docs/Workshops/` include compatibility/publication paths; apparent duplication is not sufficient evidence for deletion. The [tracked legacy Gallery exception](../../docs/App/AGENTS.md) has unverified external consumers.
- [Root README](../../README.md), [CLAUDE.md](../../CLAUDE.md), [docs/AGENTS.md](../../docs/AGENTS.md) and relevant application READMEs provide local navigation and ownership instructions.

### Private ICC Study Guide

- [`Projects/Study Guide/Resources/`](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Resources) holds authored private data and compatibility resources.
- [`Projects/Study Guide/Deployment/`](https://github.com/thytabakman-jpg/ICC-System/tree/main/Projects/Study%20Guide/Deployment) owns current private assembly, tests, hosting and publication. Its `source_layout.py` enforces logical resource identities and duplicate-owner checks.
- The `Resources/triangle/` versus `Deployment/src/triangle/` split is intentional for the current private builder. The 67 pinned Triangle compatibility paths and their 31 consumers remain until integration and historical lookup are proven.
- The private input boundary covers 26 enumerated logical inputs, including educational datasets and mixed embedded concepts content. Public disclosure requires individual review; a passing synthetic fixture does not authorise real-data transfer.

## 3. Remaining work: Study Guide application transfer

The [public source inventory](../../Applications/Study%20Guide/owned-source.json) has 36 reviewed files: [19 admitted modules](../../Applications/Study%20Guide/modules.json) and [17 staged public-reviewed files](../../Applications/Study%20Guide/staged-source.json). All 17 staged public copies matched their private counterparts by Git blob identity in the 2026-12-31 audit; they are not yet admitted into the private source pin. The [private assembly boundary](https://github.com/thytabakman-jpg/ICC-System/pull/76) are the starting point. [PR #68](https://github.com/thytabakman-jpg/Personal-Tools/pull/68) already merged the first reviewed source group and synthetic integration tests. Do not restart that work.

### Job 1: Establish the reviewed public-safe source and fixture boundary (ownership inventory repaired; admission pending)

1. The public inventory and private counterpart bytes have been reconciled for the 17 staged files. Continue by tracing private consumers and source graph at pinned revisions before expanding admission.
2. Review remaining candidate application code individually for disclosure, dependencies and data coupling. Keep unreviewed or mixed private modules behind the private boundary.
3. The 36 reviewed files are already in the public tree. Do not retransfer them. Admit staged files into the private pin only in independently qualified dependency groups, preserving logical paths and extending the existing synthetic fixture with invented questions, cases and learner state.
4. Run the public fixture tests and affected source/navigation checks on the existing self-hosted Windows infrastructure where GitHub Actions are needed. Verify no real educational or learner data entered the public tree.

**Exit:** The reviewed public ownership inventory is explicit and disjoint, synthetic tests pass, and the private production build remains unchanged. Subsequent private admission belongs to Job 2.

### Job 2: Qualify the private integrated build

1. Assemble reviewed public code with the original private inputs through the existing private build boundary. Preserve the 21 manifest JSON datasets, additional Companion records, embedded concepts, pedagogy inputs and production overrides.
2. Compare component identities, output bytes or justified differences, renderer pinning, artwork sync, 120-question/variation mapping, learner-state behaviour and private release predecessor.
3. Run positive and negative tests for missing/duplicate inputs, variations, Companion editing, SVG edits, navigation, OBS and release reproducibility. Retain the previous private build as rollback.

**Exit:** The private integrated candidate passes all relevant existing tests and an independently reviewed predecessor comparison. A successful commit or build is not a live deployment.

### Job 3: Controlled publication and ownership closure

1. Establish exact private source revision, release digest, live predecessor and rollback before requesting a production publication.
2. Publish through the **existing private Study Guide route** only after its release-specific approval and checks. Verify live startup, learning/Companion state, mirroring, artwork links and OBS behaviour.
3. Retire only verified redundant *Study Guide application* editable copies and superseded application handoffs; preserve private data, publisher, compatibility paths still consumed and historical lookup.
4. Update local application instructions, this plan and relevant repository navigation to reflect the verified source owner and release.

**Exit:** One established owner for each transferred Study Guide application component, qualified private assembly, verified live route, intact learner data and rollback, and no unresolved application consumers.

## 4. Essential evidence and navigation

| Question | Primary evidence |
| --- | --- |
| What public Study Guide code exists? | [Application README](../../Applications/Study%20Guide/README.md), [source inventory](../../Applications/Study%20Guide/owned-source.json), [PR #68](https://github.com/thytabakman-jpg/Personal-Tools/pull/68) |
| What is private, and how is it assembled? | [ICC PR #76](https://github.com/thytabakman-jpg/ICC-System/pull/76), [ICC Study Guide Deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/README.md), [source ownership test](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tests/test_source_ownership.py) |
| How are educational artwork and variations linked? | [Question Card Map](../../docs/Question%20Card%20Map%20v1.json), [Library linker](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/link_library_sources.py), [Companion editing contract](https://github.com/thytabakman-jpg/ICC-System/blob/main/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) |
| Is standalone Triangles already qualified? | [Triangles README](../../Applications/Triangles/README.md), [public PR #66](https://github.com/thytabakman-jpg/Personal-Tools/pull/66), [Pages publication](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53072941330), [browser regression](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53073140020) |
| Did the private preparation pass? | [ICC main qualification](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53078386543) |
| How is the Library published? | [Drawing Library README](../../Applications/Drawing%20Library/README.md), [Library source verification](../../.github/workflows/verify-library-sources.yml), [live verification](../../.github/workflows/verify-library-live.yml) |

Historical completed decisions and full workflow details belong to the linked PRs, application instructions and Git history, not repeated prose here.

## 5. Verification and maintenance rules

- **Privacy:** No real question banks, learner records, embedded private datasets, credentials or private host configuration in public fixtures or source without explicit clearance.
- **Source ownership:** Distinguish editable source, pinned compatibility mirrors, generated publication output and private assembly. Trace consumers before removing a path.
- **Release isolation:** Public Pages publication never implies private Study Guide publication. Preserve the existing live site and predecessor until a verified cutover.
- **Testing:** Preserve positive/negative source checks, Windows compatibility, component IDs, navigation, learner state, variation mapping, artwork, OBS and rollback. Physical OBS Interact remains unverified until tested on the actual device.
- **Execution:** Use existing self-hosted Windows runners; avoid paid hosted runner minutes. Do not replace a working release with an unqualified candidate.
- **Status accuracy:** Distinguish **committed**, **tested**, **merged**, **published** and **live-verified**. Do not infer current live behaviour solely from a historical workflow run.
- **Living maintenance:** After each completed job, update the status, next action, source boundary, evidence and exit conditions here. Keep completed-job detail in Git history rather than appending a migration diary.

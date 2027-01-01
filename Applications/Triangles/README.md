# Triangles — independent application and release source

**Status:** Stage 3 Phase 1 Jobs 1 and 2 qualified and merged. Job 3 release merged in [PR #66](https://github.com/thytabakman-jpg/Personal-Tools/pull/66); [Pages publication](https://github.com/thytabakman-jpg/Personal-Tools/actions/runs/53072941330) and live verification are pending. Follow the [authoritative living plan](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md).

## Source and execution

The reviewed public Triangle source is in `staged/`: manifest, 51 CSS/JS resources, nine markup fragments, shell, public-only Companion renderer/data, sanitised visuals and native component adapters. Private originals and production ownership remain in ICC-System until controlled cutover.

Local build:

```powershell
python Applications/Triangles/tools/build.py --verify --output triangle-local-build
```

Independent release preparation (Windows, Python, Node 22 and installed Edge):

```powershell
python Applications/Triangles/tools/prepare_release.py --output triangle-release-candidate
```

The release command uses local source, the canonical Gallery template, public-data checks, the native browser regression suite and existing release hashes for rollback. It does not publish. Complete merged qualification passed in [run 53071056378](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53071056378) at `a6d6fb870aad89bb8d9ee9167ac04f2d67df8906`. All 108 native identities and 71 Gallery cards passed; rollback Git bytes matched all three original hashes. ICC provides the self-hosted execution environment only.

## Verified boundary

Job 1 passed [run 53068173084](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53068173084) at `f7626fc6703573bee3cd311d2f0b152548e538f4`: independent checkout/build, generated HTML validation, 12 component browser tests, normal standalone rendering and transparent OBS query mode. Source-level review removed private research links and owner-only editing functionality. Physical OBS and live release verification remain outstanding.

Job 2 retained exact candidate/rollback evidence. Job 3 promotes the byte-identical four artifacts through the existing GitHub Pages workflow and verifies live routes before retiring the old export. No Study Guide source or publication was changed. No paid runners or private checkout credentials are required for the public candidate build.

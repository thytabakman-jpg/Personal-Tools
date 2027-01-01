# Triangles — independent migration candidate

**Status:** Stage 3 Phase 1 Job 1 qualified; Job 2 active; Job 3 not started. This branch is not production. Follow the [authoritative living plan](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/Documentation/Integration/Visual%20Sites%20Architecture%20Living%20Plan.md).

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

The release command uses local source, the canonical Gallery template, public-data checks, the native browser regression suite and existing release hashes for rollback. It does not publish. Complete qualification passed in [run 53070129807](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53070129807) at `070b808d36ddf220356d3897a4f83455943ab714`. All 108 native identities and 71 Gallery cards passed; rollback Git bytes matched all three original hashes. ICC provides the self-hosted execution environment only.

## Verified boundary

Job 1 passed [run 53068173084](https://github.com/thytabakman-jpg/ICC-System/actions/runs/53068173084) at `f7626fc6703573bee3cd311d2f0b152548e538f4`: independent checkout/build, generated HTML validation, 12 component browser tests, normal standalone rendering and transparent OBS query mode. Source-level review removed private research links and owner-only editing functionality. Physical OBS and live release verification remain outstanding.

Job 2 must pass complete release qualification and retain exact candidate/rollback evidence before closure. Job 3 publishes through existing GitHub Pages and verifies live routes before retiring the old export. The Study Guide and all live sites remain untouched. No paid runners or private checkout credentials are required for the public candidate build.

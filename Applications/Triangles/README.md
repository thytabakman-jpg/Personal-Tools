# Triangles: copy-first migration (not live)

This directory is a migration candidate on the `stage3-triangles-copy-first` branch, **not** the current canonical published Triangle application.

## Source and execution

The private source remains in [ICC-System](https://github.com/thytabakman-jpg/ICC-System), under `Projects/Study Guide/Resources/triangle/` and `Projects/Study Guide/Deployment/src/triangle/`. The public repository owns a candidate source copier, read-only data exporter and local builder:

- `tools/copy_first.py`: reads only manifest-listed Triangle resources, plus explicit public export inputs.
- `tools/public_export.py`: removes private research URLs and privileged Companion editing pathways; exports Triangle-scoped Companion data.
- `tools/build.py`: assembles and verifies local `index.html` and `component.html` outputs from staged source.
- [Manual Windows workflow](../../.github/workflows/triangle-copy-first-migration.yml): runs on a self-hosted Windows X64 runner, using repository secret `ICC_SOURCE_READ_TOKEN` with read-only access to the private source. It commits only after verification and only to this migration branch.

The workflow does not publish Pages, update ICC-System, deploy the Study Guide, or change live OBS URLs. It does not merge into `main`. The workflow has not yet been run successfully.

## Local invocation

On a trusted machine with both repositories accessible:

```powershell
python Applications/Triangles/tools/copy_first.py --source path/to/ICC-System --destination Applications/Triangles
python Applications/Triangles/tools/build.py --verify --output path/to/local-output
```

Generated `staged/` data is only public after the exporter and builder pass; review source changes before any merge. **Do not treat this candidate as canonical or published** until the independent browser/regression tests pass and the planned controlled cutover is complete.

## Completion boundary

Job 1 requires the complete public-cleared source, an independently runnable local build, verified standalone and component behaviour, and qualified regression coverage. Job 2 prepares a release; Job 3 performs the separately approved cutover. Existing live Triangle, Gallery, Drawing Library and Study Guide sites retain their current ownership until then.

## Direct source transfer status

The 51 manifest-listed Triangle CSS/JS files, nine markup fragments, manifest, shell, both component adapters, shared diagram validator, public-only Companion renderer, Triangle-only Companion data and sanitised visual data have been copied directly into `staged/` on this branch. This avoids a new private checkout credential for the initial transfer. The copy is **not yet a verified independent runtime**: local build and browser qualification remain outstanding. Do not deploy or cut over based on file presence alone.

## Verification record: 2026-12-31

GitHub-source static audit: **passed**. All 51 manifest-listed CSS/JS paths, all nine markup fragments, and the manifest, shell, component adapters, visual data, public Companion data, read-only Companion renderer and diagram validator were fetched and inspected on this migration branch. No checked file contained `publisher-mcp`, `edit-content` or `Limits-of-Justification`; JavaScript and inline JSON did not contain a closing `</script` boundary; visual data contained no `github.com/` research link. The shell has exactly one occurrence of each of the 11 Triangle template slots, and the builder's expected shell replacement boundaries exist.

**Not verified:** execution of `tools/build.py`, JavaScript parsing, actual browser rendering, navigation, animations, OBS behaviour, component embedding and regression tests. No Actions run was observed for the previous execution-request commit. Static inspection is not a substitute for a successful independent build or browser smoke test. Do not merge or deploy until these remaining checks pass.

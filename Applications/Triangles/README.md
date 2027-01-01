# Triangles: copy-first migration (not live)

This directory is a migration candidate on the `stage3-triangles-copy-first` branch, **not** the current canonical published Triangle application.

## Source and execution

The Triangle source candidate has been transferred directly into `staged/` on this isolated branch. Its current build entrypoint is `tools/build.py`. The private ICC-System repository remains authoritative for the currently published application until controlled cutover.

The [read-only verification workflow](../../.github/workflows/triangle-copy-first-migration.yml) checks out this branch only, validates Python and JavaScript, and generates standalone and component HTML on a self-hosted Windows runner. It requires **no private repository checkout, token, source copying, write permission, automatic commit or publication**.

For local verification, run:

```powershell
python Applications/Triangles/tools/build.py --verify --output triangle-local-build
```

Run browser checks against the generated HTML for navigation, animations, Companion, OBS and component messaging. No build or browser qualification result is recorded yet. The old `tools/copy_first.py` and `tools/public_export.py` remain as migration provenance, not prerequisites to verify the transferred candidate.

## Completion boundary

Job 1 requires the complete public-cleared source, an independently runnable local build, verified standalone and component behaviour, and qualified regression coverage. Job 2 prepares a release; Job 3 performs the separately approved cutover. Existing live Triangle, Gallery, Drawing Library and Study Guide sites retain their current ownership until then.

## Direct source transfer status

The 51 manifest-listed Triangle CSS/JS files, nine markup fragments, manifest, shell, both component adapters, shared diagram validator, public-only Companion renderer, Triangle-only Companion data and sanitised visual data have been copied directly into `staged/` on this branch. This avoids a new private checkout credential for the initial transfer. The copy is **not yet a verified independent runtime**: local build and browser qualification remain outstanding. Do not deploy or cut over based on file presence alone.

## Verification record: 2026-12-31

GitHub-source static audit: **passed**. All 51 manifest-listed CSS/JS paths, all nine markup fragments, and the manifest, shell, component adapters, visual data, public Companion data, read-only Companion renderer and diagram validator were fetched and inspected on this migration branch. No checked file contained `publisher-mcp`, `edit-content` or `Limits-of-Justification`; JavaScript and inline JSON did not contain a closing `</script` boundary; visual data contained no `github.com/` research link. The shell has exactly one occurrence of each of the 11 Triangle template slots, and the builder's expected shell replacement boundaries exist.

**Not verified:** execution of `tools/build.py`, JavaScript parsing, actual browser rendering, navigation, animations, OBS behaviour, component embedding and regression tests. No Actions run was observed for the previous execution-request commit. Static inspection is not a substitute for a successful independent build or browser smoke test. Do not merge or deploy until these remaining checks pass.

## Verification workflow simplification

The earlier copy-and-commit workflow was replaced by read-only verification of the already transferred files. The candidate remains isolated; the workflow does not publish or merge. Browser interaction remains a separate required qualification. The workflow run is not yet confirmed.

# Connector-triggered validation

**For agents entering through this document:**

## Navigation

Use a single inert JSON request file under this directory on main when manual Actions dispatch is unavailable. These existing workflows run on standard GitHub-hosted Ubuntu in this public repository; verify public visibility and free execution eligibility first. No private inputs, credentials, paths, commands, or user content belong in a public request or log.

| Request filename | Existing workflow | Scope |
|---|---|---|
| `verify-library-docs.json` | [verify-library-docs](../workflows/verify-library-docs.yml) | Documentation links and navigation |
| `drawing-library-integrity.json` | [drawing-library-integrity](../workflows/drawing-library-integrity.yml) | Artwork/catalogue integrity and migration utilities |
| `regression-library.json` | [regression-library](../workflows/regression-library.yml) | Local UI and saved-edit contracts; live comparison stays manual |
| `verify-artwork-mirror.json` | [verify-artwork-mirror](../workflows/verify-artwork-mirror.yml) | SVG mirror validation |
| `verify-library-layout.json` | [verify-library-layout](../workflows/verify-library-layout.yml) | Runtime compatibility layout |
| `verify-library-sources.json` | [verify-library-sources](../workflows/verify-library-sources.yml) | Canonical source-only and stale-copy rejection |
| `browser-library.json` | [browser-library](../workflows/browser-library.yml) | Deployed Drawing Library and native Triangles browser regression |
| `verify-library-live.json` | [verify-library-live](../workflows/verify-library-live.yml) | Deployed Pages asset comparison |
| `goal-frame-tests.json` | [goal-frame-tests](../workflows/goal-frame-tests.yml) | Native tool regression suite |

Create the selected file if absent, or replace its request identifier with a fresh unique string if present. Example: `{"request_id":"2026-12-30-001","note":"Validate current public source"}`. The contents are not read by the workflow; the path alone selects it. Commit only the selected request file. Inspect the exact commit's push run and conclusion, and retrieve job evidence. A queued run does not establish a pass. No site deployment, branch deletion, or new PR is triggered by these request paths. Do not change workflow files just to trigger execution.

Use the narrowest relevant check. Retain publisher serialization and native state-store serialization because they guard shared state; Goal Frame supersedes obsolete runs on the same branch. Existing dependency-audit, source-export and batch artifact routes have their own storage/authorization boundaries; no new route is added for them. Site publication remains governed by the existing publisher and separate authorization.

#### Exact release evidence and independent integration checks

For automatic post-publication validation, [live asset verification](../workflows/verify-library-live.yml) and [browser regression](../workflows/browser-library.yml) check out the successful publishing workflow's exact head SHA, not the current default-branch tip. Direct requests check their own event SHA and compare the served bytes with that source. A newer concurrently published release can supersede the checked revision: inspect the successful newer publication and its own verification rather than interpreting a stale run as a release regression. The Drawing Library browser checks are independent of the separate Study Guide service; its read-only cross-origin integration check is available via the explicit browser-workflow manual input. Pull requests check candidate test syntax, not a future live release. Normal site-source changes are verified after the Pages workflow instead of launching a duplicate browser job before Pages finishes.

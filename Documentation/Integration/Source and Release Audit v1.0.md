# Source and Release Audit v1.0

## Purpose
Trace why edits to My Drawing Library can fail to appear in the expected Study Guide or live website, after ICC-System was consolidated to one branch. This is an evidence-based preliminary architecture audit, not a release or a mandate to delete branches.

## Confirmed source boundaries
- **Drawing Library**: `Personal-Tools` `main:/docs`; canonical SVGs in `docs/Drawings/` and `docs/Feedback/`; catalogue and application source at the legacy `docs/` paths. `docs/Artwork/` is a generated, read-only organized SVG mirror. `docs/App/`, `docs/Catalogues/` and several other organized paths are compatibility mirrors, not independently editable owners.
- **Preparation**: `docs/Prepare Library v1.py --write` runs the canonical-to-organized sync and checks; `--check` validates without editing. The optional local pre-commit hook is not installed by GitHub website edits, connector writes or on other machines.
- **Publication**: GitHub Pages for `Personal-Tools` and ChatGPT Sites for `ICC-System` are distinct. A commit to either repository, an SVG mirror sync or a Pages deployment does not automatically update the other site's bundled content.
- **Study Guide**: `ICC-System` `main:/Projects/Study Guide/Resources` and `Deployment/src` are canonical per `Deployment/tools/source_layout.py`. Its component-store release pointer and native Sites publishing process are separate from the Drawing Library's GitHub Pages pipeline.

## Newly visible operational hazards
1. **Cross-site update assumption**: A Drawing Library card can be corrected and published while a separately bundled Study Guide answer-linked diagram remains unchanged. Establish exact mappings and release admission before claiming parity. Both repositories' deployment READMEs now document this boundary.
2. **Mirror synchronization is conditional**: The organized `docs/Artwork/` and runtime mirrors are not live two-way views. The optional hook only protects local clones where installed. Connector or web edits can bypass it. The repository's parity workflows and `Prepare Library v1.py --check` are independent safeguards, not a substitute for the `--write` step.
3. **Large branch backlog**: On inspection, Personal-Tools had **40 remote branches**, including `main`. This is a separate repository from the now-single-branch ICC-System. Sample compare results demonstrate that some branches are fully contained and others have commits absent from `main`. For example, `claude/modest-brown-12rrmi` had zero ahead, while `combined-people-q2-timeline-artwork` had seven ahead, and `fix/drawing-library-asset-loading` had three ahead. Do not equate ahead commits with automatically valuable changes; inspect content, merge bases and active consumers first. Do not delete or merge branches blindly.
4. **Publication evidence is revision-specific**: Pages build runs were observed for Personal-Tools; latest documentation change triggered Pages run `52439868395`, which was still in progress at audit time. A queued or running deployment is not proof that the live site serves the changed revision.
5. **Unverified Study Guide ingestion**: The inspected Study Guide build uses its own source layout. No automatic, authoritative Personal-Tools-to-Study-Guide feedback import was established by this audit. Treat direct source-to-consumer parity as OPEN until actual mappings and the release path are traced.

## Branch consolidation inventory (39 non-main branches)

All 39 remote non-main branch refs were compared with `main` using GitHub commit ancestry comparison.

**Already contained, zero ahead (5):** `claude/fervent-galileo-982n2e`; `claude/lean-context`; `claude/modest-brown-12rrmi`; `claude/stoic-knuth-1yr9pn`; `drawing-library-phase7-safe-cleanup`. Their commit history is contained in `main` at the time of comparison. These are first-pass retirement candidates, pending checks for open PRs, external workflow consumers, release pointers and current branch identity.

**Divergent, commits ahead of main (33):**
- `audit/resource-monitor-review` (40)
- `claude/pensive-cori-jwgu7c` (8)
- `claude/pensive-goodall-l92off` (3)
- `claude/quirky-einstein-w8ueu7` (1)
- `cleanup/feedback-obsolete-filenames` (1)
- `codex/reorganize-claude-jobs` (16)
- `combined-people-q2-timeline-artwork` (7)
- `docs/drawing-library-asset-regression` (6)
- `drawing-library-physical-layout` (1)
- `feature/local-yaml-inventory` (5)
- `feature/persistent-execution-queue` (1)
- `fix/drawing-library-asset-loading` (3)
- `fix/goal-benchmark-open-conflict-status` (3)
- `fix/portable-export-benchmarks-v1.52` (1)
- `fix/q2-front-runner-catalogue-order` (2)
- `fix/q2-replace-v3-with-front-runner` (2)
- `goal/source-backed-domain-qualification-v1` (16)
- `goal-ai-capability-guide-2026-12-10` (3)
- `goal-semantic-evaluation-2026-12-10` (12)
- `maintenance/portable-source-export` (2)
- `pd-global-determination-candidate` (1)
- `plan-mathematical-model-v1` (25)
- `prose-load-bearing-recovery` (1)
- `qualification/desktop-quiet-window` (4)
- `release/controlled-pages-publishing` (1)
- `repair/drawing-library-publishing-reliability` (1)
- `repair/goal-inference-and-icc-no-reason` (24)
- `repair/library-publish-idempotency` (4)
- `repair/q2-front-runner-catalogue-id` (1)
- `research/goal-reconceptualization-candidate-v1` (53)
- `review/combined-people-three-compositions` (3)
- `runner-policy-self-hosted` (5)
- `svg-repair/etymology-component-ids` (4)

**Unrelated Git history (1):** `execution-state`. GitHub compare returned `404 No common ancestor between main and execution-state`. Do not treat this as a routine merge or delete; inspect its independent tree, role, consumers and preservation route.

Ahead counts describe Git commits, not unique surviving functionality. Divergent branches require per-file/content comparison, reconciliation and preservation decisions. No branch deletions or merges were performed in this inventory.

## Recommended investigation order
1. **Map one representative Feedback card end-to-end**, from canonical SVG through catalogue, organized mirror, Pages deployment, Study Guide question mapping, component admission and live Study Guide release. Record precise filenames, hashes and consumers. Do not modify artwork as part of tracing.
2. **Audit Personal-Tools branch divergence** by grouping zero-ahead branches, unique-change branches and active release/deployment work. Preserve all unique work. Do not import the old ICC-System cleanup mechanism blindly.
3. **Strengthen connector-edit synchronization** so every canonical artwork or catalogue change has an explicit mirror-generation and parity-verification path, even when local hooks cannot run.
4. **Reduce release ambiguity**: one concise operation per site, explicit source SHA and live revision evidence, no cross-site completion claims without separate verification.
5. **Only then** prioritize newly exposed application bugs or artwork inconsistencies.

## Boundaries
No branch was merged or deleted in this audit. No Study Guide site publication was performed. The Personal-Tools Pages publication of the documentation change was not verified as complete at the time of writing. The exact cross-site Feedback import or mapping remains unverified.

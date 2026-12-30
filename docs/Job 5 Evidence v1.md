# Job 5 Evidence v1

The [Job 5 checklist](../Documentation/Claude%20Jobs/CLAUDE%20Job%205.md#active-checklist) owns the eleven task checkboxes (5A–5I, 5K and 5L). This file records evidence, not a second task queue. Existing Triangle tabs, preview features and runtime integrations must be inspected before any completion claim.

## Owner-approved shared Display PAD contract (2026-12-29)

**Decision recorded, implementation not yet verified.** The Triangle section uses interactive Display PAD objects, **not canonical standalone SVG cards**. Both My Drawing Library and Study Guide/Triangle must use **the identical canonical renderer and Triangle imagery/assets** from ICC-System. A change to a canonical image, geometry, label, colour, glow or transition is authored once and propagated to both viewers through a single versioned shared runtime/asset pipeline. Cross-site cache invalidation, version identity and release steps must be tested; do not imply a GitHub commit automatically updates both live sites. See [Job 5 specification](../Documentation/Claude%20Jobs/CLAUDE%20Job%205.md#owner-decision-one-authoritative-triangle-display-pad-and-identical-imagery-2026-12-29) and [extended context](../Documentation/Claude%20Extended%20Context/CLAUDE%20Job%205%20Extended%20Context.md#current-owner-decision-identical-triangle-display-pad-in-both-locations-2026-12-29).

**Verification required:** canonical PAD source path/SHA; object ID and state contract; image/asset provenance; Library embedding and focus isolation; before/after same-image comparison in both viewers; release/cache propagation; no duplicate editable image or renderer; Original/Modified inspector isolation. Status: **OPEN**, no browser test or deployment claim.

## Completion register

**Job 5 status:** REVIEW REQUIRED (existing implementation not yet reconciled)  
**Verified task completion:** 0/11 in this register  
**Last verification:** Not performed  
**Canonical Personal-Tools SHA:** Not recorded  
**Authoritative ICC-System source SHA:** Not recorded  
**Publication state:** Not independently verified

| Task | Status | Verified source/output revision | Actual test evidence | Blocker |
| --- | --- | --- | --- | --- |
| 5A Object and tab inventory | REVIEW REQUIRED | | | |
| 5B Renderer classification | REVIEW REQUIRED | | | |
| 5C Catalogue and tabs | REVIEW REQUIRED | | | |
| 5D Faithful previews | REVIEW REQUIRED | | | |
| 5E Shared runtime/adapter | REVIEW REQUIRED | | | |
| 5F Browser and regressions | REVIEW REQUIRED | | | |
| 5G Performance and parity | REVIEW REQUIRED | | | |
| 5H Documentation and handoff | REVIEW REQUIRED | | | |
| 5I Transition inspector | REVIEW REQUIRED | | | |

Use NOT STARTED, IN PROGRESS, REVIEW REQUIRED, BLOCKED and DONE. Zero verified in this register is **not** a claim that no work exists. Record source SHAs, observed results and owner decisions before marking tasks DONE.

## 5A–5B. Object and renderer inventory

| Stable object ID | Actual tab/group | Source repository/path/SHA | SVG/Canvas/JS/3D/composite | State/data dependencies | Controls and lifecycle | Interactive/static/limited preview | Security and public/private boundary | Observed result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

Audit the four previously reported Triangle-related tabs and actual production sources. Do not count states or exported snapshots as distinct canonical objects without evidence.

## 5C–5E. Catalogue, preview and adapter compatibility

| Object ID | Catalogue/tab revision | Authoritative renderer and SHA | Adapter version/contract | Preview source revision | Supported controls | Intermediate-frame semantic parity | Actual browser result and fallback |
| --- | --- | --- | --- | --- | --- | --- | --- |

Record how source updates reach previews, source ID conflicts, private/public constraints, invalid revisions, keyboard isolation and whether a static thumbnail is explicitly labelled. Do not imply an unapproved experimental edit is an accepted production asset.

## 5F. Browser and educational verification

| Test case | Expected instructional/interaction behaviour | Actual browser/environment | Source SHA | Observed result | Repair and recheck |
| --- | --- | --- | --- | --- | --- |
| Find object by stable identity | | | | | |
| Open interactive preview | | | | | |
| Static fallback accurately labelled | | | | | |
| Keyboard focus isolation | | | | | |
| Resize and narrow/mobile view | | | | | |
| Multiple previews and repeated open/close | | | | | |
| Source update, stale revision and recovery | | | | | |
| Feedback, People and All Answers regressions | | | | | |
| Intermediate semantic identity and labels | | | | | |

**Pedagogy dimensions:** (1) learner objective and relevant Triangle concept, (2) relationship/axis/label meaning, (3) preview versus source semantic fidelity, (4) interaction affordance and cognitive load, (5) risk of mistaking a static capture or experiment for production, and (6) observable correction/retest. Record actual intermediate frames and source revisions. A technically functioning renderer can still misrepresent an educational relationship.

If native [Pedagogy](../Tools/pedagogy.py) `review_task` runs, record exact `basis`, `kind`, `full`, coverage, results and missing evidence. Otherwise label the review editorial/manual; do not claim a native pass or inferred learner comprehension.

## 5G. Performance and lifecycle

| Source before/after | Actual redundant work or leak | Comparable measurement/operation evidence | Visual and interaction parity | Hidden/idle/disposal behaviour | Result/limits |
| --- | --- | --- | --- | --- | --- |

Use practical evidence, not a mandatory FPS target or owner-hardware benchmark. Distinguish unavailable environment testing from passing results.

## 5I. Inspector transition and comparison matrix

| Actual transition/edge ID | Baseline source SHA | Modified/experimental SHA | Speed, pause and logical-clock test | Seek/frame-step determinism | Original/Modified synchronization | Element/anchor and intermediate-frame parity | Resource lifecycle result |
| --- | --- | --- | --- | --- | --- | --- | --- |

Record tests for 0.1×, 0.25×, 0.5×, 1×, 2×, pause/resume, restart, start/end, scrubbing and frame stepping. Include Feelings regular-to-full and reverse plus other inventoried transitions. Verify no duplicate loops, leaked contexts, keyboard conflicts or unintended production writes. Experimental edits remain isolated. A successful inspector demonstration does not complete Job 4's production transition acceptance.

## 5H. Handoff and final reconciliation

**Objects inventoried:** __; **interactive:** __; **static:** __; **limited/blocked:** __.  
**Transition inspector coverage:** __ / __ inventoried applicable transitions.  
**Verified tasks:** __ / 11; remaining IDs and blockers: __.  
**Canonical Library and adapter revisions:** __.  
**Authoritative Triangle source revision:** __.  
**Browser tests, source parity, performance and rollback:** __.  
**Mirror synchronization and catalogue checks:** __.  
**Release candidate and destination:** __.  
**Live publication/readback:** Owned and independently verified by [shared release](../Documentation/Integration/CLAUDE%20Release.md), not inferred from a source commit.

No GitHub-hosted Actions runner minutes without explicit task-specific permission. Do not copy private runtime source or credentials into public evidence.

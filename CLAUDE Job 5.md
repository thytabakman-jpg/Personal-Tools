# Job 5: Interactive visual library

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Once assigned, execute 5A–5H autonomously in order; no routine intermediate or final owner approval gate is required for documented in-scope work. Follow [CLAUDE.md](CLAUDE.md); no runner minutes, deployment or unrelated changes without applicable authorisation.

**Identity:** The Drawing Library catalogue and authoring/preview experience for interactive Triangle objects.

**Mission:** Make interactive visual objects discoverable and reusable without pretending they are static teaching cards.

**Vision:** One authoritative runtime implementation, discoverable in the library with faithful previews and explicit interaction support.

**Goal:** Inventory and organise the real objects, integrate source-linked interactive previews where feasible, and verify ownership and behaviour.

| Subjob | Deliverable |
|---|---|
| 5A | Inventory actual Triangle objects and dependencies |
| 5B | Classify SVG, Canvas, JavaScript, 3D and composite objects |
| 5C | Organise catalogue and tabs around actual objects |
| 5D | Integrate faithful interactive previews or labelled static previews |
| 5E | Establish shared renderer/reuse or explicit adapter contract |
| 5F | Verify functionality, source ownership, compatibility and regression safety |
| 5G | Profile and optimize preview resource usage without visual compromise |
| 5H | Complete documentation, check off verified work and return one consolidated report |

Four Triangle-related library tabs were reported in the earlier inspection; inventory their actual current content and behaviour before adding more. Job 4 owns production Triangle transitions, Job 5 owns library discovery/preview. Completion requires source-linked discoverability, documented preview limitations and verified interaction without a parallel drifting runtime. See [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md).


## Autonomous execution and binding acceptance criteria

Assignment of Job 5 authorizes routine in-scope catalogue implementation, testing, repairs and documentation without individual approvals. Existing deployment, private-source, runner and repository permissions remain binding. Do not use paid runner minutes. Escalate only genuine blockers, incompatible requirements or decisions outside the assigned scope; continue independent work where possible.

1. Inventory the four previously reported Triangle-related tabs and the authoritative ICC-System runtime. Enumerate actual objects and dependencies, including existing catalogue entries, stable IDs, renderer type, controls, state, source revision and ownership. Distinguish objects from states and exported variants; do not manufacture duplicate assets.
2. Classify each object and map it to a meaningful catalogue entry. Preserve unrelated library tabs and existing useful entries. Resolve duplicate references without deleting authoritative source assets or unrelated content.
3. Implement faithful previews using the authoritative renderer or a thin, versioned adapter. Preserve geometry, semantic colours, labels, transparency, per-object glow, state and supported interactions. Where a full interactive preview is infeasible, document the concrete technical/security constraint and label the fallback explicitly; never count a screenshot as interactive support. Keep private source and credentials out of public artifacts.
4. Establish a source ownership and synchronization contract: stable object ID, source revision, dependency/version requirements, adapter interface, update/invalidation procedure and compatibility checks. Demonstrate that a representative authoritative update can propagate without manually recreating the object. Do not claim automatic synchronization unless tested. Job 4 owns production animation changes; Job 5 owns catalogue integration.
5. Test actual browser rendering, supported input, focus/keyboard isolation, resizing, mobile/desktop layout, multiple previews, opening/closing/reopening and source revision consistency. Verify supported transitions against Job 4's element-level choreography requirements, not merely destination states. Record expected versus observed results and repair regressions. Check existing Feedback, People and All Answers functionality.
6. Profile preview performance (5G). Measure representative frame times, dropped frames, CPU/render cost and memory where available. Avoid starting a full active renderer for every catalogue thumbnail; use lazy initialization, visibility-aware scheduling, resource reuse, disposal and idle suspension where compatible with behaviour. Prevent duplicate animation loops and leaked listeners/contexts. Benchmark before/after and compare equivalent rendered frames; preserve visual quality and interaction. Target the owner's Intel i7-6700 / Intel HD 530 desktop where accessible; disclose if target hardware is untested.
7. Repeat repair and verification until all applicable criteria pass. Update catalogue inventory and documentation, mark verified subjobs complete, and return one consolidated report (5H) with object counts, interactive/static/blocked counts, source revisions, compatibility results, performance evidence, remaining limitations and deployment status. Do not report all clear if required coverage remains unverified. No routine approval gate; no unauthorized deployment or runner execution.

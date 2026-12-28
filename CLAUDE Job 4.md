# Job 4: Triangle experience

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Once Job 4 is explicitly assigned, execute 4A–4F autonomously in order, including in-scope repairs and regression testing. No intermediate owner approval or final visual approval gate is required for documented behaviour. Follow [CLAUDE.md](CLAUDE.md); no deployment or unrelated changes without applicable authorisation.

**Identity:** The existing Triangle navigation, spatial transitions and animation experience.

**Mission:** Enable smooth, meaningful exploration of related knowledge while preserving the distinctive existing interaction and aesthetic.

**Vision:** Every valid navigation action behaves consistently in both directions and at every level.

**Goal:** Audit the complete valid transition matrix, repair actual defects and verify the result without flattening the intended visual design.

| Subjob | Deliverable |
|---|---|
| 4A | Enumerate runtime states and valid transitions |
| 4B | Verify keys, alternate controls, repeated input, depth and wraparound |
| 4C | Review spatial orientation, continuity, timing, easing and glow |
| 4D | Fix verified functional and visual defects |
| 4E | Retest complete relevant transition matrix and add regressions |
| 4F | Profile and optimize animation/rendering cost without visual compromise; rerun the complete acceptance matrix |

## Autonomous execution and exit criteria

1. Enumerate the authoritative runtime graph and establish the expected transition contract from the extended context and working reference transitions.
2. Test every valid directed edge in the actual renderer, including reverse, repeated and rapid input.
3. Repair reproduced deviations from the contract without redesigning working behaviour.
4. Retest repaired edges, adjacent edges and the complete matrix; repeat repairs and tests until all pass.
5. Profile and optimize the verified animation implementation (4F), benchmark equivalent visuals and rerun the acceptance matrix.
6. Update the audit records and mark each completed subjob done. Return one completion report with coverage counts, repairs, regression evidence, exact revision and live deployment status. Report “all clear” only when every applicable check passes; otherwise identify the remaining blocker and unverified coverage.

Do not pause for routine implementation choices, defect confirmation, previews or individual approvals. Escalate only genuine blockers, conflicting design requirements that cannot be resolved from authoritative evidence, or actions outside granted permissions. Do not silently expand scope or claim publication without verification.

Existing tests are a starting point, not evidence of complete transition coverage. Source is in private ICC-System, not the Drawing Library. Completion requires documented expected/observed results for every valid edge, visual inspection of the actual renderer, regression checks and exact source/release identity. See [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md).

**Mandatory element-level gate:** The transition matrix must include a complete source-to-destination correspondence for every line, vertex, marker and label, with intentional paths, anchors, pivots, length constraints and reverse mappings. Apply the extended context's mandatory choreography specification to every valid directed edge. Smoothness and correct destination alone do not pass. No line fades or identity-breaking swaps. Verify intermediate renderer frames and include the element-level evidence in the final report.


## 4F: Performance optimization without visual compromise

Identify unnecessarily expensive computations and replace them with computationally cheaper, visually equivalent implementations. Preserve geometry, timing, continuity, colours, transparency, glow and interaction behaviour. Verify the affected transitions and retain only changes with a defensible computational benefit and no visual regression. The owner's older desktop hardware is background context only; no hardware-specific testing, FPS targets, OBS benchmarking or device qualification is required. Report the optimizations briefly in the consolidated completion report.

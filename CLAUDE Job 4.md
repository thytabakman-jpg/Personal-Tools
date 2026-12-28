# Job 4: Triangle experience

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Once Job 4 is explicitly assigned, execute 4A–4F autonomously in order, including in-scope repairs and regression testing. No intermediate owner approval or final visual approval gate is required for documented behaviour. Follow [CLAUDE.md](CLAUDE.md); no deployment or unrelated changes without applicable authorisation.

## Current owner direction (read first)

This section overrides the older text below and in the extended context where they differ.

- **Arrow keys work. Do not change them or audit them again.** Left and Right go around the triangle in a full circle. Up goes in. Down goes out. Older material may show a different mapping; do not use it.
- **The work wanted:** make sure the transitions between views look good and are smooth.
- **Example of success:** the transition from the three-part triangle (Thoughts, Feelings, Behaviours) into the Full Triangle. Use it as the standard. Do not redesign it.
- **Do not guess.** Before you change a transition, the owner must have named it, or it must show a clear break (a jump, a swap, a fade or a lost line). If you cannot tell what it must look like, ask. Do not risk working animation.
- **Still needed:** the answers in `For Tzvi` below. Do not change animation before the problem transitions are named.

## For Tzvi: how to complete Job 4

Claude cannot do Job 4 safely until these questions have answers. No coding is necessary.

### What to do

1. Open the Triangles website. Go through the transitions, in and out, in both directions.
2. For each transition that looks wrong, write one line: **start view → end view, the key you pressed, what you saw, what you want to see.**
   Example: `Feelings → Valence, Up, the line jumps, I want it to slide into its new place.`
3. If it is difficult to describe, record your screen. Give the recording to Claude in the chat. Do not put it in this public repository.
4. Answer the questions below. A short answer or "I don't know" is fine.
5. Put the answers in this file, or give them to Claude in the chat. If ChatGPT helps you, tell it to keep your words and not to add requirements that you did not say.

### Questions

**The problem**
1. Which transitions look wrong now? If none, is Job 4 still necessary?
2. Which transitions look very good and must not change?
3. In the Thoughts, Feelings and Behaviours → Full Triangle transition, what makes it good? For example: speed, lines that grow, shapes that stay visible.
4. Must all other transitions work like that one? Name any that must be different.

**Older requirements in the extended context**
5. Are these still wanted: Valence moves to Energy, Dominance moves to Tension, Neural and Felt come from underneath? Do they work now?
6. In some transitions, a shape turns flat (edge-on) and then opens again. Is that correct?
7. Do you have `Review Triangle Transitions (Partial).md`? If yes, is it still correct?
8. Do you still want every line, point and label of every transition checked, or only the transitions that you name?

**Where it must work**
9. Where do you see the problem: the website, OBS, or both? Which computer and browser?
10. Is slow or uneven movement a problem? If not, can the speed work (4F) wait?
11. Is the live website up to date with what you want to keep? Are there changes in ChatGPT that are not yet in ICC-System?

**Permission and release**
12. May Claude push changes to a new branch in ICC-System?
13. Who publishes the finished version to the live website, and how do you approve it first?
14. Some old tests fail now. One still expects the Left arrow to go back. May Claude repair old tests?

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
6. Update the audit records and mark each completed subjob done. Return one completion report with coverage counts, repairs, regression evidence, exact revision and release issue number. Report “all clear” only when every applicable implementation check passes; otherwise identify the remaining blocker and unverified coverage. Live publication is a separate handoff, not an implementation acceptance gate.

Do not pause for routine implementation choices, defect confirmation, previews or individual approvals. Escalate only genuine blockers, conflicting design requirements that cannot be resolved from authoritative evidence, or actions outside granted permissions. Do not silently expand scope or claim publication without verification.

Existing tests are a starting point, not evidence of complete transition coverage. Source is in private ICC-System, not the Drawing Library. Completion requires documented expected/observed results for every valid edge, visual inspection of the actual renderer, regression checks and exact source/release identity. Job 4 assignment authorizes preparing and pushing the in-scope implementation to its appropriate working branch and creating a release issue in ICC-System with exact revision, changes, verification evidence and deployment instructions. Do not publish the live site; return the issue number to the owner for publication. See [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md).

**Mandatory element-level gate:** The transition matrix must include a complete source-to-destination correspondence for every line, vertex, marker and label, with intentional paths, anchors, pivots, length constraints and reverse mappings. Apply the extended context's mandatory choreography specification to every valid directed edge. Smoothness and correct destination alone do not pass. No line fades or identity-breaking swaps. Verify intermediate renderer frames and include the element-level evidence in the final report.


## 4F: Performance optimization without visual compromise

### Purpose and decision context

The owner experiences occasional computationally heavy animations on an older Windows desktop (Intel i7-6700, Intel HD 530, 16 GB RAM). The purpose is to make the existing experience smoother by doing less unnecessary work, not to redesign it or qualify a particular machine. These specifications explain why efficiency matters; they are not test targets or acceptance requirements. OBS transparency and per-object glow explain the visual environment that existing behaviour must preserve.

### Work to perform

1. Inspect the actual animation/rendering implementation and identify avoidable work. Consider redundant geometry and trigonometry, repeated projections and matrix calculations, expensive shadows/glow/blur, overdraw, unchanged layers, redundant Canvas state changes, allocations and garbage collection, competing animation loops, layout reads and idle redraws. These are investigative leads, not a checklist of presumed defects.
2. Determine which opportunities offer meaningful benefit with low risk. Consider mathematically equivalent algorithms, cached invariant geometry and transforms, reusable buffers, compatible draw batching, cached glow or static layers where equivalent, and synchronized requestAnimationFrame scheduling. Choose techniques based on the actual implementation; no particular optimization is mandatory.
3. Preserve correct invalidation, transparency, z-order, blending, line identity, anchors, pivots, lengths, semantic labels, colours, timing and interruption/reversal behaviour. Do not trade away visual fidelity, resolution or choreography for efficiency.
4. Verify the computational benefit using proportionate evidence appropriate to the change, such as operation counts, code analysis or lightweight measurements in the available environment. Compare affected rendered transitions, including intermediate frames and reversals, against the intended geometry. Revert regressions and rerun relevant regression checks.
5. Integrate the improvements into the overall Job 4 repair and verification loop. Briefly summarize what was changed, why it is cheaper and how equivalence was verified in the consolidated completion report.

Use judgment about the depth of investigation and testing. No owner-hardware access, device qualification, FPS target, OBS benchmark, exhaustive performance metrics or separate performance report is part of this assignment.

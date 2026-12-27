# Job 4 extended context: Transition audit

[Job 4](CLAUDE%20Job%204.md) · [Shared context](CLAUDE%20Extended%20Context.md)

Read only the sections needed for an assigned task. Historical findings are not approval or a current audit; refresh the affected records before changing them.

## Preserved transition requirements

**Goal:** Systematically verify the transition experience for every valid combination of Triangle states and navigation actions, then repair defects without destroying the intentional animation, visual character or interaction model. This is an **assigned-workstream description, not permission to start a scan, edit, deploy or test on entry**.

- **Build the transition matrix when assigned:** Identify the actual state graph and all permitted state-to-state transitions, including navigation between levels, movement among Thoughts/Feelings/Behaviours, Is/Ought/Want, other nested axes or concepts, forward/back depth, rotation, wraparound and direct selection where implemented. Do not assume a simple Cartesian product if some transitions are intentionally disallowed. Include reversals, repeated commands, fast input, starting and ending states, and alternate keyboard shortcuts where applicable.
- **Check function and feel separately:** Verify the correct destination, state consistency, key mapping, uninterrupted navigation, reversibility and infinite wrap where specified. Also inspect continuity, orientation, spatial movement, easing, timing, camera behaviour, object glow, labels and the distinctive animation quality the user values. A transition that merely reaches the correct state is not automatically acceptable.
- **Preserve intentional effects:** Existing 3D movement, spatial staging and per-object glow are design features, not technical debt to flatten, simplify or remove. Avoid full-screen blur, background panels or replacing 3D transitions with abrupt static swaps unless the user explicitly requests such a change.
- **Verify real rendering:** Test the actual Triangle renderer and its keyboard interactions rather than judging solely from static SVGs or code inspection. Record each tested transition, expected versus observed behaviour, visual issues and the exact source/release verified. Distinguish defects from intentional restrictions; do not claim complete coverage without enumerating and checking the full valid matrix.
- **Source boundaries:** The combined Triangle/Study Guide application's active source is in the private ICC-System `study-guide-source-recovery` branch; the Drawing Library and teleprompter have separate editing and rendering contracts. Changes to one do not imply synchronisation to another.

**Optional reference pointers:** [Triangle visual editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/TRIANGLE_VISUAL_EDITING.md), [Triangle source overview](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/src/triangle/README.md), and [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md).


## Audit record

Track origin, action, target, reverse action, expected/observed state, repeat/rapid input behaviour, visual continuity, renderer version, test result and repair status. Separate functional failures from aesthetic concerns and intentional restrictions. Verify known arrow and alternate keyboard behaviour against current authoritative source; do not treat a previous fix as proof of current live behaviour.

## Execution checklist and evidence

Begin with the actual authoritative ICC-System Triangle runtime and current deployed version. Enumerate states and transitions, including Thoughts/Feelings/Behaviours, Is/Ought/Want, Intentional/Reactive/Habitual, depth changes, reverse traversal, wraparound, rapid repeated keys, and alternative hotkeys. Record expected versus observed results; distinguish a design choice from a defect. Preserve Canvas rendering and per-object holographic glow, transparent OBS presentation and the existing visual character. Verify keyboard controls in the real application rather than inferring behaviour from test names. Fix only reproduced defects, then recheck the same transition and adjacent/reverse transitions. Document exact source revision and deployment identity; do not infer live publication from a commit.

## Conversation reconciliation: distinctive behaviour to preserve

The Triangle's holographic, transparent, per-object glow is a desired feature, not a technical defect to remove. Avoid full-screen blur, opaque backgrounds and unwanted boxes. For OBS, preserve the possibility of a transparent Browser Source and a mirror/navigation view without replacing the primary Browser Source + Interact workflow.

Keyboard intent includes Up deeper, Down back, Left/Right rotation within the level, repeatable wraparound and alternate Ctrl+Alt+W/A/S/D controls without losing arrow keys. Audit the known Thoughts/Feelings/Behaviours wraparound concern and distinguish it from the Intentional/Reactive/Habitual ring, previously reported to work. Verify against current code and actual browser input.

A separate transition review requested avoiding fade-in/fade-out, preserving line continuity, morphing Valence→Energy and Dominance→Tension, bringing Neural/Felt from underneath and rotating about a moving midpoint where required to preserve line length. Treat these as design requirements to reconcile with the current renderer, not proof they have been implemented. Record reverse and rapid-transition behaviour and do not casually simplify the animation.

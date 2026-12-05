# GOAL

Purpose: recover the governing goal from admitted control evidence; distinguish the goal object from protected constraints, preserve disagreement and incomplete evidence.

Native mathematics: G = (X, T, I, Sigma). Admissibility requires grounded, authority-typed, sufficiently determinate candidates with evidence. Distinct admissible goals remain OPEN rather than being silently ranked. Conflicting reuse of a candidate ID yields CONFLICT.

Entry points: `recover_goal(candidates)` for the native core; `recover_goal_configured(candidates, mt_receipt)` for its MT-gated boundary. A real robust-MT execution witness is required for a configured claim; the function does not manufacture a receipt.

Inputs: structured GoalCandidate records, prepared by the host from evidence. Output: GoalRecoveryResult including status, admitted and rejected candidates, goal, evidence and blocker. Depends on Core.core. No network needed.

Source: [goal.py](https://github.com/thytabakman-jpg/Take-5/blob/27edda4e1308fb85b4a7cd5d4c128ad34f19488f/runtime/goal.py), Git blob `0d3df4ace948ad179da5079e56e553271b44e32b`.

Status: candidate native-core port with import path adapted. Full configured execution, real MT prerequisite, semantic extraction and host integration remain unqualified. Initial test: no-candidate OPEN and missing-MT OPEN. Do not treat a core-only result as a full configured GOAL run.

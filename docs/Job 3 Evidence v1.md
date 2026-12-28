# Job 3 Evidence v1

The authoritative [Job 3 checklist](../CLAUDE%20Job%203.md#active-checklist) owns the three task checkboxes. This file records observed implementation and target evidence, not a second work queue.

## Completion register

**Job 3 status:** REVIEW REQUIRED (existing implementation requires reconciliation)  
**Verified completion:** 0/3 tasks verified in this register  
**Last verification:** Not performed  
**Target revision:** Not recorded  
**Publication state:** Not assessed separately

| Task | Status | Verified evidence | Blocker |
| --- | --- | --- | --- |
| 3A Variation-aware selection | REVIEW REQUIRED | Pending source and target identity tests | |
| 3B Adaptive Companion width | REVIEW REQUIRED | Pending wide/narrow target render tests | |
| 3C Accepted card updates | REVIEW REQUIRED | Pending accepted source-to-target propagation tests | |

Zero verified tasks **does not mean** no implementation exists. Inspect existing work first; record exact source and target revisions and count a task only after its acceptance tests pass. Use NOT STARTED, IN PROGRESS, REVIEW REQUIRED, BLOCKED or DONE; mark overall DONE only when all three checklist boxes and evidence statuses agree.

## 3A. Selection and identity matrix

| Original question ID | Variation / original answer stable identity | Job 2-approved composition ID and SHA | Study Guide target ID/revision | Expected selection and fallback | Observed target result | Test evidence |
| --- | --- | --- | --- | --- | --- | --- |
| 1046 | | | | | | |
| 169 | | | | | | |
| 361 | | | | | | |
| 679 | | | | | | |
| 1051 | | | | | | |
| 1095 | | | | | | |

Add separate rows for actual available variations and shuffled answers. Include negative cases: missing approval, missing source, ambiguous mapping, stale target, tab switching, reload and collision. Do not copy private question text into this public file. Reference private source by path/ID and SHA only.

## 3B. Adaptive width and instructional legibility

| Composition/target | Source and target SHA | Viewport and tab | Question readable | Visual relationship and labels readable | Clipping/scroll/aspect | Before/after evidence |
| --- | --- | --- | --- | --- | --- | --- |
| First-six wide People composition | | | | | | |
| First-six All Answers composition | | | | | | |
| Ordinary tab after switch | | | | | | |
| Narrow/mobile tab and resize | | | | | | |

A width pass requires real target rendering, not merely a CSS assertion. Preserve the question alongside the visual and verify that placement, chronology and relationship labels still communicate the intended teaching meaning.

## 3C. Accepted-card update propagation

| Accepted asset/source SHA | Approval reference | Target kind/ID and revision before | Transfer mode and trigger | Target revision after and readback | Reload/redeploy behaviour | Conflict/rollback evidence |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

Record distinct cases for accepted source update, unapproved Library experiment, browser-only edit, missing asset, stale cache, target override, concurrent target edit, repeated no-op update and redeploy. Distinguish immediate live-slot resolution, refresh-triggered reconciliation and deployment-only snapshot/native paths. Never infer a live result from a Git commit.

## Pedagogy and verification

For each target, record **learner objective**, **approved composition identity**, **intended visual relationship**, **actual rendered meaning**, **misconception or confusion risk**, **observed correction**, and **revision-pinned evidence**. Compare source and target before/after; a structurally valid SVG can still display the wrong answer or unreadable teaching relationship.

If native Pedagogy is executed, record its exact revision-bound input, `review_task` result and missing-evidence dispositions. Otherwise label the review as editorial/manual; do not claim a native run or mark missing target checks as complete.

## Handoff

**Job 2:** Record missing or unapproved compositions and route design decisions to [Job 2 Evidence](Job%202%20Evidence%20v1.md).  
**Job 5:** Route shared interactive runtime/adapter changes to Job 5, preserving Job 3 interface expectations.  
**Shared release:** Provide exact qualified source/target SHAs, observed tests, independent rollback, publication needs and live verification plan to [CLAUDE Release](../CLAUDE%20Release.md). No GitHub-hosted runner minutes without explicit task-specific permission.

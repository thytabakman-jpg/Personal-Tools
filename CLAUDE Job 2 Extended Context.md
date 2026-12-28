# Job 2 extended context: SVG infrastructure

[Job 2](CLAUDE%20Job%202.md) · [Shared context](CLAUDE%20Extended%20Context.md)

Read only the sections needed for an assigned task. Historical findings are not approval or a current audit; refresh the affected records before changing them.


### Separate Study Guide Triangle performance deployment (v43)

**Cross-project status only; not a Job 2A–2J deliverable.** On 2026-12-28 the owner supplied Dot's final live-verification receipt for the existing Study Guide website: native Sites **Route B release v43** from `ICC-System/study-guide-source-recovery` commit `30eaa47fd63d2e793ee90772e421fdfb17dc82a2`. Dot reported all **119 live component hashes** verified, with exactly five changed (`triangle/components/map/camera.js`, `triangle/components/runtime/animation.js`, `triangle/components/runtime/geometry.js`, `triangle/components/runtime/semantic-geometry.js`, `triangle/components/runtime/state.js`) and **114 unchanged**. Live Feelings regular/full/regular transitions and Arousal navigation passed; the previous release was retained for rollback and no paid runner minutes were used. Physical-PC frame-rate benchmarking was not performed; it may be useful if the computer is accessible, but it is not required for Job 4 completion. Evidence is the owner's pasted Dot receipt, not an independent repeat of the final v43 inspection here.

The authoritative deployment entry is [Study Guide Deployment README](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/README.md#triangle-performance-release-v43-december-28-2026). **Do not reopen Claude Job 2** for this unrelated performance release: its own 2A–2J SVG infrastructure acceptance remains complete under the existing live-link verification.

## Agent operational map and single-source-of-truth rules

This section is the **operational index**. The original 2A experimental report below remains historical evidence. Other historical descriptions and previous-job migration notes are context, not a fresh mandate. Do not repeat the architecture contract in new sections; link to this index and the implementation handoff.

| Source or owner | Purpose | Edit boundary |
|---|---|---|
| [Library App](docs/Library%20App%20v1.js), `fillSlots` | Library-only runtime slot resolution | Job 2 implementation; verify current code |
| [Library Catalogue](docs/Library%20Catalogue%20v1.js), [People Catalogue](docs/People%20Catalogue%20v1.js), [Feedback Catalogue](docs/Feedback%20Catalogue%20v1.js) | Registered canonical artwork paths | Preserve IDs and references; migration requires reverse dependency scan |
| [Feedback SVGs](docs/Feedback/), [Drawings](docs/Drawings/) | Individual canonical artwork and compositions | Job 1 approves originals; Job 1B approves composition layouts |
| [Reuse Example](docs/Composition%20Templates/Reuse%20Example%20v1.svg) | Technical source-slot fixture | Not an approved teaching composition |
| [Library validator](docs/Check%20Library%20v1.py) | Catalogue, SVG syntax and non-nested slot validation | Existing check, not a cross-repo test |
| [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md) | Private target navigation | Verify current authoritative branch; no private data in this public repo |
| [Content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md) | Original-answer rich SVG and question-family batches | Exact original answer identity, revisioned native edit |
| [Companion editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md) | Authored tabs and independent blocks | Select `replace_tab_svg`, `replace_tab_content` or `set_tab_svg` by target |
| [Companion source](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/shared/data/companion-tabs.json) | Deployable Companion default/override state | Reconcile exact target, never overwrite unrelated entries |
| [Static resources](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md) | Static SVG literals owned by modules | Staging/export path, not native Companion or Feedback editor |

### Status and evidence register
Use `[CLAUDE Job 2.md](CLAUDE%20Job%202.md)` as the persistent checklist. On completing an acceptance test, record `subjob | test | source commit | target revision | runtime | observed result | evidence path | verified date | remaining limitations` here, then check the corresponding box in Job 2. Never replace a prior passing result with an unqualified claim. Re-run only when the relevant source, renderer, contract or deployment changed, or a regression was observed.

**Historical baseline:** the initial 2A local Chromium slot comparison and source-change reload had no recorded exact source commit. At that point other subjobs were open or partial. The later dated live check below and the Job 2 checklist record subsequent completion within the tested scope.

### Study Guide capability and local pilot (tested 2026-12-27)

This is the pre-live-link snapshot; its renderer limitations and branch statuses describe that test, not the later live-link implementation.

Sources: Library `b3e7dbc`; Study Guide `study-guide-source-recovery` at `128f349`. The Study Guide was built in a scratch copy and run with its own test harness: real server code, isolated storage, Chromium. **No live write, no deployment, no change in `ICC-System`.** The live connector was not available in that session, so the live content and revision were not read.

**What each Study Guide target supports**

| Target | Live source slot | Revisioned native edit | What it stores |
|---|---|---|---|
| Original-answer Feedback | No | Yes: `content_batch.mjs`, then `batch_update` | Exact copy |
| Companion tab (All Answers, Etymology, Theory & Concepts, People) | No | Yes: `replace_tab_svg`, or `replace_tab_content` for a tab with several blocks | Exact copy |
| Independent SVG block | No | Yes: `set_tab_svg` | Exact copy |
| Static SVG in a module | No | No: staged file, then a software release | Exact copy |

Each drawing shows in a sandboxed frame that blocks network access, so a link inside an SVG cannot load. The app has no `data-source` support. A composed drawing must be sent in its filled form (Download SVG).

**Library files against the Study Guide validator**
- 863 of 875 cards pass as they are. The other 12 fail only because of XML comments, which the validator refuses. They are the six All Answers files and six `-knowledge.svg` files.
- The three filled Combined People drawings pass.

**What is out of date in the Study Guide source** (compared by content; the live site can differ)
- Companion tabs: 983 stored drawings. 946 match a current library file (spaces and comments ignored). 35 match by title only, so the library version changed: 34 Theory & Concepts drawings and the All Answers drawing for question 169. 2 have no library match by title (questions 1046 and 1095).
- Feedback, first six questions: 24 stored cards. 2 have the same art; 22 differ from the library. The answer positions agree with the library for all 24.
- One library file can have many targets: `counselling-etymology.svg` is stored 358 times.

**Pilot on Purple Book 1046:** four Feedback cards, one Theory & Concepts drawing (block 4 of 7) and one filled Combined People drawing.

| Check | Result |
|---|---|
| Write and read back | Confirmed for all three types; the other tabs did not change |
| Same write again | `NO_CHANGE` / `UNCHANGED` |
| Write with an old revision | Refused |
| SVG with a comment | Refused (`invalid_native_svg`) |
| Real page, correct and incorrect answer, two loads | New drawings shown; the unedited build did not show them |
| Reconcile to source, rebuild, load again | Feedback reconciliation `EXACT`; new drawings kept after the rebuild |

**Two points for the Study Guide documentation (2J):** `CONTENT_EDITING.md` says in one place that the bundled first-six Feedback overlay overrides `learning.json`; the current startup code and its test do the opposite (a direct edit wins). Its `CLAUDE.md` still says that the "Change SVG 1" demo is not found.

**Route for 2F/2G:** the owner chose the live link, see the next section.

### Live link (2D to 2G; built and tested locally 2026-12-27)

The owner chose the live link. A Study Guide drawing with `data-library-source="Drawings/Card.svg"` (or `Feedback/Card.svg`) shows its stored copy, then the current card from the published library. One function does this for all tabs: `sgNativeSvgFrame` in the Study Guide file `Deployment/src/shared/diagram-spec.js`.

| Case (`Deployment/tests/test_library_link.mjs`) | Result |
|---|---|
| Changed card, composed drawing with slots, same card used twice, forwarding file, XML comment | Current card shows; IDs stay unique |
| Library offline, file missing, unsafe file, web page in place of a card, nested composition | Stored copy stays |
| Requests | One for each file in one page load |

**Branches in `ICC-System`**
1. `claude/live-library-cards`, `b2142e2`: the link, and links for the drawings that the Study Guide already had. Merged into `study-guide-source-recovery`; publication not confirmed here.
2. `claude/library-feedback-120`, `4ff6590`: contains branch 1. Not released; see ICC-System issue 44. It adds library Feedback cards for 114 more questions (120 in total), refreshes the stored copies, links the last two drawings (questions 1046 and 1095) and keeps the answer explanation in All Answers. All 480 answers were checked in the built page against the library files. An answer with more than one concept shows its cards one below the other.

**Mapping rule (2C):** the original answer position in the card (`data-answer-index`), checked against the original answer text. Ten questions have answers with more than one card, or cards that name no answer; their list is in `Deployment/tools/link_library_sources.py`. A combined answer shows one card for each concept. An answer that can never be right shows a stop sign card (example: question 666, "Aptitude Twice").

**Variations (owner's rule, 2026-12-27):** the purpose is that the learner can understand and use the idea of the Purple Book question. The normal form keeps the four answers and changes the question, so that a different answer is correct. For a paired answer, the order can be reversed. An answer that can never be right gets no variation. A new real-life question with the same correct answer is good if it adds quality. Every variation must come from its Purple Book question.

- 114 variations have the original answers and show the original cards and tabs. 35 of them have the same correct answer; 8 weak ones have new wording.
- 50 variations have other answers. Each answer shows the library card for its concept or person. `VARIATION_CARDS` in the link tool connects the text to the card. 33 cards were made for them; they have no `data-answer-index`.
- In the learning data of question 985, one variation that is not in the question bank has two answers without a card.
- The owner approved the 80 draft questions on 2026-12-27. They are on `claude/library-variations-80` (`34fa0eb`), with `study-guide-source-recovery` at `deaba6e` merged in. Release: ICC-System issue 45 (private). Ten library cards got new wording, so that they fit the original question and its variation.

**After new cards are added to the library:** a change to an existing card needs nothing. A *new* card or question needs one run of `link_library_sources.py --feedback --write` in the Study Guide source, and one release.

**Live check (2C to 2G), 2026-12-28:** done on the live Study Guide site, read-only, with a browser that blocked every write.
- **Same as the source:** the live page and a build of `f897ea6` gave the same result in 5,188 companion panels and dialogs.
- **Live link:** 14 linked People cards had changed in the library after the release. Brill and Chodorow were opened in a variation on the live site: both showed the current library card, not the stored copy.
- **Addresses:** all 640 linked card files load from the published library.
- **Question 816, answer A:** shows "Is sadness the only concern?". This no longer proves the live link, because release 2 also stores that text. Use a card that changed after the last release.
- **Release 3 (`550baf3`) is live:** checked later on 2026-12-28. The live data has 456 `Knowledge` and 10 `Etymology` drawings and none of the removed groups. The 5,188 checks were repeated and match the source build. The changed People cards still show their current version.
- **Method:** load the live page, count `PB.raw.learning[*].companion_development.diagrams`, compare every panel through `developedLearningPanel` with a local build, then compare linked stored copies with the published library to find a changed card. The session needs the live site in its allowed network hosts.

**ICC-System branches, 2026-12-28:** 7 remain after the clean-up (issue 47): `main`, `study-guide-source-recovery`, `claude/library-variations-80` (release 2, now live: can be deleted), `claude/remove-old-drawings` (release 3, now live: can be deleted), `fix/companion-effective-content` (owner decides later), `persistent-host-releases`, `historical-capability-recovery`.

**Old drawings (2H):** `550baf3` on `study-guide-source-recovery` removes 552 unused drawings from `companion_development.diagrams`: 480 `Decisive Wording`, 24 `Feedback`, 24 `All Answers` and the 24 `Knowledge` drawings of the six openers. It also removes the two `NCE Inline SVG Source Patch` files and `apply_nce_svg_patch.mjs`. **Keep the other 456 `Knowledge` drawings:** Theory & Concepts shows them for 114 questions. The first version (`4d28f9c`) removed them by mistake, and ChatGPT put them back. Cause: the test called `PB.review.learningPanel`, but the page uses `PB.companionDevelopment.developedLearningPanel`, which adds these drawings. Always test Companion tabs through `developedLearningPanel`. Repeated test on 2026-12-28: 5,188 checks, no difference; 194 variations with the original answers match their original question on every tab except Compare, which changes with the correct answer. Keep the stored copies in `feedback-rich-answers.json`: they are the offline fallback.

### Card addresses, renames and replacement (2B; done 2026-12-27)
- **The path of a card is its permanent address.** No separate ID or registry is needed. The catalogue holds the card, and Git holds its history.
- Do not rename or delete a card by hand. Use `docs/Card Links v1.py`: `uses` lists the drawings that show the card; `rename` and `replace` update the catalogue, the live slots and the saved status in the browser.
- The old path becomes a small forwarding drawing that shows the current card. So a Study Guide link to an old path continues to work without a release. A second rename also updates the first forwarding file.
- The tool refuses a rename that changes the tab, a target that does not exist, and a composed drawing. For a card with no replacement, ask the owner: the Study Guide would continue to show its stored copy.
- Tested on a full copy of the library: two renames of a card in a composed drawing, one replacement and three refused cases. The library check passed, and the page kept the saved status and showed all slots.

### Worked-example templates (2C/2E; NOT yet proven end to end)
These are **starting records, not claims of a successful transfer**. Fill exact destination ID, source SHA, approved state, revision and visual evidence only after inspection:
1. **Feedback:** `docs/Feedback/Purple Book 679 - Norm Sample - Feedback.svg` appears as the existing `data-source` fixture. Inspect the original Purple Book 679 answer text in the private Study Guide, map the correct original answer identity to its rich-answer destination, then dry-run `update_content` or validated `content_batch.mjs`. Do not assume the source card is approved or the target mapping is correct.
2. **People:** choose one of the three currently registered Combined People compositions; enumerate its actual People slots, inspect each catalogue source, and identify the matching Companion/People target. Do not fabricate a missing person's portrait or substitute a placeholder for approved artwork.
3. **Theory & Concepts:** choose an existing approved concept SVG from the catalogue; inspect whether its intended target is an original-answer Feedback tile, authored Companion tab or static module. Use the route dictated by the actual target. No verified source/target pair is recorded yet.

For each example retain: source path and SHA; asset approval; composition path and slots; exact question/answer/variation mapping; destination kind/ID; read revision; planned operation; no-change/conflict result; actual readback; rendered result; reconciled Git SHA; rollback state. A template is not a completed acceptance test.

### Reconciliation information already present in private Study Guide docs (2F/2G/2H)
**Verified as documented procedures, not verified as a deployed automatic bridge.** `CONTENT_EDITING.md` describes preparing `content_batch.mjs` plans, `NO_CHANGE` and `READY`, up to 120 changed families per validated batch, sequential writes against a shared revision, receipt plus family readback, and `get_content_delta` pagination before source reconciliation. `COMPANION_TAB_EDITING.md` describes exact target readback, revision and component-hash comparison, and a three-way source check: if Git source equals `previous_tabs`, apply confirmed `tabs`; if Git already equals `tabs`, no-op; otherwise halt with conflict. It identifies `Resources/shared/data/companion-tabs.json` as Companion source. The content-editing guide also warns that bundled opener Feedback must fill missing rich answers only, never overwrite newer revisioned edits during startup. `SVG_RESOURCES.md` stages candidate module changes and receipts without publishing them.

**Historical investigation list, written before the later live-link check:** confirm current authoritative branch, live connector availability and permissions, exact content-delta reconciliation helper and its coverage, which targets require snapshots, precedence on actual deployment, and whether a single source-change trigger can safely regenerate and propagate affected targets. The later dated live check and Job 2 checklist supersede this earlier status; verify current behaviour for any new task.

**Proposed recovery contract:** keep pre-write target revision, original payload/hash, source SHA and native receipt; if write outcome is uncertain, read current target before retry; if current content matches desired payload, record no-op/readback; if it matches previous payload, reprepare at current revision; otherwise stop and report conflict. For partial batches, verify each changed family independently, resume only pending IDs against fresh revision, and reconcile Git only from confirmed receipts. Never automatically roll back over newer third-party edits.

### Historical acceptance matrix by subjob

The matrix records the original evidence targets, not the current completion status; consult the Job 2 checklist and dated evidence.
| Subjob | Evidence required before marking done |
|---|---|
| 2A | Local Library slot source change/reload (already evidenced); separate published/Study Guide parity evidence remains open |
| 2B | Stable ID lookup, duplicate slot, rename alias, tombstone and reverse dependency tests |
| 2C | Correct original answer and variation mapping, missing/ambiguous-target rejection, target inventory |
| 2D | Actual Library and Study Guide render comparison, snapshot behaviour, colour/font/clipping/ID/accessibility |
| 2E | Approved native transfer, expected revision, receipt, exact readback and visual verification |
| 2F | Dependency change propagation, unchanged-repeat no-op, conflicting revision and partial retry |
| 2G | Confirmed live update without routine redeploy, Git reconciliation and later reload safety |
| 2H | Complete incoming dependency scan, no stale active override or fallback, rebuild/redeploy evidence |
| 2I | All applicable regression matrix cases with evidence and negative-case results |
| 2J | Current file links, branch/commit inventory, documentation ownership and dated handoff verified |

## 2A. Verify reusable SVG embedding

**Outcome:** Establish how canonical People, Feedback and Theory & Concepts SVGs can be assembled as reusable components in question-specific presentations.

1. Find and examine the earlier Claude-created example containing “Change SVG 1” (done; see the result below).
2. Test the relevant embedding or composition approach in the actual Drawing Library and, when separately authorised and accessible, the Study Guide. Check sizing, rendering, clipping, colour, editable structure and accessibility.
3. Change a representative source and verify what appears in the composition. Record whether the relationship is live, build-time or manually updated; record limitations and fallback behaviour.
4. Keep source identities and revision relationships traceable. Test more than one reused component and avoid assuming that an approach valid in one renderer works in another.

### 2A result (tested 27 December 2026)

**Method: live source slots.** A composed drawing names each card in a slot, and the library page fills the slots with the current cards when it loads (`fillSlots` in `docs/Library App v1.js`):

`<svg id="norm-sample" data-source="Feedback/Purple Book 679 - Norm Sample - Feedback.svg" x="0" y="0" width="180" height="190"/>`

Optional: `data-view` shows part of a tall card (a viewBox), and `data-label` replaces the accessible name. The example is `docs/Composition Templates/Reuse Example v1.svg`: a technical example, not a teaching layout, and not shown on the site.

**The relationship is live.** Change a card once; every drawing that uses it shows the change at the next page load, after GitHub Pages has published the commit. No command is necessary. A card edited only in the browser also shows in that browser's composed drawings. `docs/Check Library v1.py` fails if a slot names a card that is not in a catalogue.

The "Change SVG 1" example is a private Claude design of the owner, named "Linked SVG demo". It links cards with `<image href>`, and its own text says that it is a simulation. In the library, `<image href>` and `<use href>` links to other files are blank, because browsers block external files inside an `<img>`. Slots give the same live result without that problem.

Tested in Chromium with a local copy of the library:

- **Source change:** after a card file changed, an ordinary reload showed the change in both places that used it.
- **Fidelity:** all 874 authored cards were put in a slot and compared by pixels with their files. 871 matched. The two Purple Book 1095 cards (Reality Therapy, REBT) differ because slots also use the site's concept colours. `demandingness-structure-comparison.svg` names no font, so it takes the font of the composed drawing.
- **IDs:** 278 cards use the same ID, `title`. The page adds the slot name to each ID, so one card can appear more than once.
- **Limits:** a composed drawing cannot be a source for another one. The file itself has empty slots, so it is blank outside the library page. Download SVG and Copy SVG give the complete drawing; use one of them for the Study Guide. That copy does not update. Inside an `<img>`, assistive technology gets only the card title.
- **Not tested:** the Study Guide (needs authorised `ICC-System` access), the published site, and browsers other than Chromium.

This technical capability supports the All Answers and People layouts in Job 1B. A successful experiment is not evidence that all layouts or destinations are already converted.


## System lifecycle and ownership

| Object | Authority | Minimum traceability |
|---|---|---|
| Canonical artwork | Committed Drawing Library SVG and catalogue; Job 1 approval | Stable asset ID/path, type, revision, approval |
| Composition | Drawing Library composition SVG/manifest; Job 1B approval | Ordered source slots, placement and labels, dependency IDs |
| Question/answer mapping | Existing Study Guide original dataset and mapping records | Original question ID, exact original answer identity, concept, variation, destination |
| Target content | Study Guide native revisioned editor or documented static source | Target type/ID, stored revision, last source revision, effective precedence |
| Sync evidence | Small tracking ledger linked to existing source, not competing content | Last verified source/target, result, conflict, render and reconciliation state |

Resolve rename/deletion dependencies, repeated slots, ID collisions, nested references (currently unsupported), accessibility, colour/fidelity, viewBox and clipping before promising generality. Test local browser source edits separately from published revisions. A downloadable flattened SVG can be a valid transport but is not a live dependency; record it as materialised and regenerate deterministically on approved source changes.

## Historical contracts proposed before Job 2 closeout (2B, 2D–2F, 2H, 2J)

The following describes the prior implementation plan and is not an open work list. The live link and dated verification above supersede its earlier assumptions.

- **2B canonical identity and dependencies: DONE, see "Card addresses, renames and replacement" above. The earlier request was:** Define an immutable logical asset ID independent of filename, canonical path and catalogue record; source revision/hash, rename aliases, deletion/tombstone policy, reverse dependency lookup, duplicate references and safe migration checks. Existing path-based references are not proof this contract exists. Confirm all consumers before retirement.
- **2D–2F live reference versus snapshot:** A Library `data-source` slot resolves at Library page load. Download/Copy SVG materialises an assembled snapshot; a Study Guide upload of that markup has no automatic live link. Investigate destination renderer support for direct references; otherwise specify deterministic re-materialisation, revision-aware transfer, source-to-target ledger, verification and reconciliation after each approved source change. Never describe automatic cross-site synchronization as implemented without a tested bridge.
- **2H legacy component documentation:** The six standalone All Answers files contain reusable internal `<g>` groups, but copying groups is not a live dependency. Keep the older README instructions clearly marked as standalone/historical, distinguish them from source slots, and retire stale guidance only after confirming the current SVGs and consumers. Do not discard useful art solely because it predates slots.
- **2J documentation reconciliation:** Once implementation and source inventories are verified, update Job 2, its extended context, `docs/README.md`, `docs/AGENTS.md`, cross-job navigation and the Study Guide Knowledge Web as appropriate. The Study Guide Knowledge Web currently labels its navigation inventory as verified on 2026-12-24 against a particular commit; re-inventory the current authoritative branch, record revision/date and repair stale links or descriptions. Do not silently convert historical test evidence into a current claim. The Study Guide is privately owned: make its documentation edits only through an authorised route in its repository.

## Historical workflow design under evaluation

1. Select approved source and canonical revision; resolve affected compositions and targets.
2. Prepare dry-run delta using original answer text rather than shuffle position, target kind, source/destination revisions and existing renderer constraints. Permit one concept to serve several options, and one option to use several concepts. Report unmapped or ambiguous targets instead of guessing.
3. Validate SVG, catalogue, dependencies, batch size and destination revision. Skip unchanged targets; stop on conflicts; preserve prior revision for recovery.
4. Apply via current native editor, only with authorisation. Read back exact target and revision, verify displayed rendering on reload and shuffled/variation views, reconcile to Git-tracked deployment source.
5. Audit stale fallback/legacy references, retire only proven unused resources, verify subsequent reload/rebuild cannot restore them. Record each stage separately and make failed or partial batches resumable.

Pilot representative correct and incorrect options, paired concepts, repeated source slots, a Companion composition, no-change repeat, source revision change, failure/conflict, rename and fallback cases. Check fidelity including the documented colour/font discrepancies, repeated IDs, accessibility and unsupported nesting. Keep user approval distinct from technical validation; do not create duplicate stores or assume a Git commit activates live content. Fast publishing is a user-experience goal, not evidence that an automatic bridge exists.

## Historical transfer requirements (formerly Job 3)

**Goal:** Make the Drawing Library the canonical authoring source for educational SVG artwork used by the Study Guide, with a reliable, traceable transfer process and a clean Study Guide that does not accumulate obsolete outlines, duplicate cards, stale catalogue entries or superseded SVG copies. This is the historical workstream description, not a current open assignment or authorisation to execute it. Do not inspect links, transfer assets, delete files, deploy or run workflows merely because this guide was opened.

**2B–2C. Identify and map approved assets.** Select the latest approved, quality-checked canonical SVG from the Drawing Library; exclude unfinished blank placeholders, obsolete revisions and unapproved artwork. Map its stable identity to the original Purple Book question, **exact original answer text** (not shuffled A/B/C/D display position), underlying concept(s), destination and source revision. Paired or combined-answer concepts can legitimately reuse the same accurate individual cards while the question-level composition conveys ordering, relationship and option correctness. Identify whether the target is an original-answer Feedback tile, an All Answers/Companion tab, or a separately owned static SVG resource; these have different editing routes.

**2E–2F. Transfer and maintain synchronisation.** Reuse exact SVG markup rather than redrawing it. Prefer the existing Study Guide native rich-answer and Companion editing routes, their revision checks and validated batch preparation where applicable; do not invent a second competing content store. Maintain a small mapping/status record of canonical asset, target, last transferred source revision, destination revision and verification state, so approved changes can be detected and propagated without blind overwrites. Treat automatic synchronisation as a design goal to evaluate, not an existing verified capability.

**2G. Fast, deployment-free SVG updates through connected tools.** The intended user experience is to select an approved Drawing Library SVG and update its exact Study Guide destination with very little manual effort, ideally using the existing GitHub connection as the familiar entry point. **A GitHub commit alone does not update the live Study Guide**: use the existing revision-aware live content-editing API/connector for supported SVG and rich-answer changes, then reconcile the confirmed live state into authoritative Git-tracked source so a later deployment cannot restore an older copy. Where direct GitHub-triggered editing is technically supported, design a safe bridge that uses the same validated live editor and explicit target mapping, rather than relying on a routine website redeployment or creating a competing data store. Respect the current editing tool's revision checks, exact original answer text, source ownership and renderer restrictions. A change is complete only after live read-back, actual visible rendering and Git reconciliation are verified; never equate a successful GitHub write with live activation. Assess whether a one-click or batch transfer interface is feasible, but do not describe one as already implemented. Do not run GitHub Actions, deploy, or initiate updates without a specific user instruction and the applicable runner authorisation.

**2H. Replace and remove old garbage, not stack copies.** Before writing, inventory the **effective live Study Guide content and the Git-tracked source** for the target, including legacy outlines, bundled fallback artwork, duplicate assets, catalogue/index references and historical overrides. After a replacement is verified, remove or retire superseded active entries, unused old SVG files and stale references so a reload, fallback, rebuild or redeploy cannot resurrect them. Do not merely hide duplicates or leave old garbage active underneath a newer layer. Delete only after a dependency/reference check confirms the material is no longer needed by another question, variation, view or application; preserve protected original questions, assessment data, valid shared resources and necessary provenance. Where a runtime fallback is required, make its precedence explicit and ensure it cannot overwrite newer revisioned content.

**2I. Verify end to end and reconcile.** Check correct question-family and answer-text matching, original-versus-shuffled option behaviour, correct and incorrect Feedback rendering, SVG fidelity, educational content, and Companion layout where applicable. Confirm stored revision/read-back, actual visible rendering after reload, absence of obsolete material in the effective view, and reconciliation back into the authoritative Git source. Verify that the deployment/source path cannot reintroduce retired artwork. Record independently what is storage-verified, visually verified, source-reconciled and still pending; a successful write or Git commit alone does not prove the live study session is current.

**Relevant reference routes (optional, not startup instructions):**
- [Drawing Library Feedback SVGs](docs/Feedback/) and [authored catalogue](docs/Feedback%20Catalogue%20v1.js).
- [Study Guide question/answer editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), including rich-answer overrides and validated batch updates.
- [Study Guide Companion tab editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md).
- [Study Guide static SVG resource editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md).
- [Study Guide existing rich-answer source](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/feedback-rich-answers.json).

**Definition of done for an assigned transfer:** The approved artwork appears in the intended study-session location with correct mapping and rendering; obsolete replaced material is absent from both effective live content and authoritative deployable source, with no dangling references or reintroduction path; verification results are recorded. No blanket deletion or automatic work is authorised by this definition.


## Existing implementation references

- [Library app](docs/Library%20App%20v1.js): search for `fillSlots`; [Library README](docs/README.md) and [local catalogue/SVG check](docs/Check%20Library%20v1.py).
- [Technical reuse example](docs/Composition%20Templates/Reuse%20Example%20v1.svg).
- [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md) points to the actual owning paths. Verify exact branch, revision-aware endpoints, batch limits and reconciliation contract before implementation. Previous inspection noted validated batches of up to 120 changed question families; confirm against current native tools before use.
- The Study Guide is private. Never transfer its private dataset, payloads, credentials or private source into this public repository.

## Historical status and unresolved decisions

Library-side reuse is tested; three Combined People examples use slots per prior inspection, while six existing All Answers examples were standalone at that baseline. Recheck current source because design work is ongoing. Study Guide compatibility, stable ID strategy, mapping persistence, sync trigger, snapshot versus direct reference, conflict/recovery policy and live publishing UX remain to be verified. Existing capabilities are building blocks, not proof of an integrated system.

## Historical implementation handoff: boundaries, contracts and acceptance tests

This handoff predates the live-link and completion evidence above; use it as background, not as a statement of current implementation status.

**Architecture boundary:** Job 1 owns the original card; Job 1B owns the arrangement of cards; Job 2 owns IDs, source-slot resolution, target mapping, transfer, revision checks and reconciliation. Source-slot SVG composition in `docs/Library App v1.js` is a library runtime feature, **not** native SVG nesting, and not automatic cross-repository synchronization. An exported/flattened SVG is a snapshot. Keep these three states separate in the UI, ledger and tests.

**Current authoritative references:** [Library App](docs/Library%20App%20v1.js), [library guidance](docs/README.md), [library validator](docs/Check%20Library%20v1.py), [composition example](docs/Composition%20Templates/Reuse%20Example%20v1.svg), [Study Guide content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), [Companion editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), [SVG resources](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md), and [question packages](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md). Check current source before selecting an editor route or interpreting revision precedence.

**Minimum transfer record:** `canonical_asset_id | canonical_path | source_sha | approved_state | composition_id | original_question_id | original_answer_text_or_concept_id | target_kind | target_id | target_revision_before | target_revision_after | transfer_mode(live-slot/snapshot/native) | validation_state | live_readback_state | visual_state | git_reconciled_sha | failure_or_conflict`. One source may feed many targets; one target may depend on multiple sources. Never use displayed answer letter as a durable key.

**Dry-run-first protocol:** enumerate dependencies and affected targets; identify blanks, missing catalogue records, ambiguous mappings, unsupported nested slots, name collisions, target edit permissions, and current target revisions. Show exact intended replacements and deletions. A failed check blocks the affected target without overwriting it. On apply, use the documented native Study Guide editor for the target type; read back the resulting revision, reload the actual view, check shuffled answers and variations, and reconcile to deployable source. Retain rollback metadata. A repeated operation on the same source/target revision is a no-op.

**Regression matrix:** (1) one source in two compositions; (2) one composition with multiple sources; (3) same source repeated in a composition; (4) source changed after publication; (5) browser-only unsaved edit; (6) exported snapshot remains unchanged; (7) invalid/missing source; (8) rename/delete; (9) colour and inherited font fidelity; (10) ID collisions; (11) original versus shuffled answer; (12) original versus variation; (13) conflict/partial failure; (14) stale fallback after reload and subsequent deployment. Record source commit, target revision, browser/runtime and expected/observed results. Do not call the entire bridge complete based on the existing Chromium library-only test.

**Decision register to resolve before broad implementation:** canonical stable ID versus filename; rename migration and dependency graph; approved versus browser-local edits; slot/snapshot/native representation per target; sync trigger and authorisation; Git/source-of-truth reconciliation; collision handling; deployment fallback precedence; failure retry/rollback; visibility of sync status to the owner. Resolve these against existing Study Guide tools, not by creating a parallel database. No paid Actions runners or deployment without specific permission.

## Conversation reconciliation: architecture decisions not to lose

**The real objective is one authoritative drawing, many uses.** The owner wants a changed People, Feedback or Theory & Concepts card to propagate into its dependent All Answers and Combined People compositions and then to the correct Study Guide targets, with as little manual transfer or redeployment as technically feasible. Keep the existing Drawing Library v2 and Study Guide architecture; improve the bridge rather than rebuilding either application.

**Clarify the overloaded word “embedded”:** library source slots resolve canonical SVGs at runtime in the library; an SVG file containing an ordinary external `<image>` or `<use>` reference is not the same implementation. A downloaded or copied composite may be flattened and cease to update. The final system needs an explicit contract for what remains linked, what is a snapshot, and how a source revision reaches every target. The existing library slot feature is a proof of capability, not proof of a working Study Guide bridge.

**Source ownership:** the canonical individual artwork lives in My Drawing Library. Question text, answer identity, variations and Study Guide content state belong to the private Study Guide. Do not copy private question data into the public repository or create a competing data store. Use exact original answer identity, not A/B/C/D position, when mapping. Preserve existing cards and do not manufacture new People or Feedback copies just to fill compositions.

**Fast transfer and deployment-free editing are core requirements, not optional polish.** Identify which Study Guide destinations already support revision-aware native updates, how an approved source is transferred, how changed dependencies are detected, and how the confirmed live edit is reconciled with deployable Git source. Explicitly verify the old fallback cannot resurrect on redeployment. Never equate a GitHub commit, a successful API response, live rendering and a durable deployment with one another.

**Multi-object contract:** one person may appear in several question compositions; one concept may teach several answers; one question may need several distinct concept cards; a paired comparison can be one reusable teaching object; and variations may select different subsets. Record source IDs, target IDs, relationship kind and revision for every edge. Verify repeated slots, SVG ID collision protection, nested-composition limits, colour inheritance, clipping, fonts and accessibility.

**Non-destructive cleanup:** inventory all old Feedback and companion resources, old names, old catalogue references, overrides and deployable fallbacks. Delete only after checking every incoming dependency. No duplicate or obsolete art may remain active underneath a new replacement. Maintain a small traceability ledger, not another master artwork repository.

**Prioritised next experiment:** select one already-approved Feedback source, one People source and one Theory & Concepts source; compose/reuse each in the Drawing Library; change a source and verify update-on-reload; map to exact Study Guide destinations; dry-run transfer; with separate authorisation perform a native live edit; verify readback, visible rendering, source reconciliation and no stale fallback after rebuild. Include unchanged-repeat and conflict cases. Distinguish tests performed from plans. Do not consume paid GitHub Actions runner minutes without explicit task-specific permission.

**Open design decisions requiring explicit recorded resolution:** stable IDs and rename migration, approved-versus-local edit states, source-slot versus flattened target format, update trigger, source/target revision authority, reconciliation mechanism, error rollback, nested composition support and owner-visible sync status.

## Earlier-job migration map and source discovery

The original job numbering changed. **Old Job 2A** reusable SVG embedding is **new Job 2A** infrastructure. **Old Job 2B-A** All Answers and **old Job 2B-B** Combined People are **current Job 1B.1/1B.2**, not new Job 2 design deliverables. **Old Job 3A** identify/map approved assets, **3B** transfer/sync, **3C** retire superseded art, **3D** end-to-end verify and **3E** fast deployment-free update all moved to **new Job 2**. Old Jobs 4 and 5 remain Triangle transition and interactive visual library jobs. Read historical issue or commit instructions by their *meaning*, not by job number.

**Where to begin:** inspect [Drawing Library App](docs/Library%20App%20v1.js) for `fillSlots`, [catalogue](docs/Library%20Catalogue%20v1.js), [Feedback catalogue](docs/Feedback%20Catalogue%20v1.js), [reuse example](docs/Composition%20Templates/Reuse%20Example%20v1.svg), and [validator](docs/Check%20Library%20v1.py). For private Study Guide destinations, start at [Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md), then [content editing](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/CONTENT_EDITING.md), [Companion tabs](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/COMPANION_TAB_EDITING.md), [SVG resources](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/SVG_RESOURCES.md) and [question packages](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Deployment/tools/QUESTION_PACKAGES.md). These are entry points, not permission to edit private data.

**Question/tab mapping:** the Study Guide's relevant conceptual order is Feedback → All Answers → Etymology → Compare → Theory & Concepts → People. The Triangle's Learn → Explore → Compare → Etymology → People is a distinct navigation context. Do not infer the correct destination solely from a matching title. Original answers may be shuffled, so match source text and stable question/answer identity. Missing visuals remain missing; do not substitute unrelated artwork to fill a tab.

**Definition of an agent-ready technical handoff:** precise source path and ref, destination kind and ID, mapping rule, supported editing route, prerequisite approvals, known tested/untested capabilities, failure modes, acceptance test and next unresolved decision. Do not describe proposed automation as deployed.

## New scope: 2K variation-aware composition selection (assigned 2026-12-28)

Formerly Job 3D's technical portion. Inspect actual original/variation question data, stable question and answer IDs, existing 2C destination mapping and available composition source slots. Implement deterministic selection of the appropriate **approved** composition or reusable parts for the current original or variation context; preserve identity when answers are shuffled and do not map by A/B/C/D. Distinguish technical selection from Job 1B's educational decision about what a variation teaches. If a variant has no approved composition, use an explicit documented missing/unavailable state rather than unrelated artwork. Test all six flagship original families (1046, 169, 361, 679, 1051, 1095) and representative available variations, including reordered answers, missing assets, tab switching, reload and source revisions. Verify both Library and Study Guide display where supported. Record mappings, exceptions, tested revisions, live state and regression evidence; do not infer automatic variation support from existing 2C completion.

## New scope: 2L adaptive Learning Companion width (assigned 2026-12-28)

Formerly Job 3B's technical layout requirement. Inspect actual Study Guide panel CSS, container dimensions, SVG sizing, selected-tab state and breakpoints before editing. Provide additional usable width when a wide educational composition needs it, especially Combined People; restore normal width for ordinary tabs. Preserve readable question area, keyboard/tab behaviour, narrow-screen layout, aspect ratios and existing visuals. Prefer simple tab/content-aware sizing without continuous measurement loops. Test representative first-six questions, switching People/Combined People and ordinary tabs, wide and narrow compositions, desktop/mobile viewports, clipping, distortion, scroll and resize. Coordinate composition-specific width needs with Job 1B, but retain implementation and regression ownership here. Record source revision, screenshots or measured evidence, deployment status and unresolved limits. Do not treat documentation as implementation or authorization to publish.


## Current Job 2 → Job 6 handoff (2026-12-28)

Preserve all detailed historical implementation, architecture, mappings, test procedures, 2K variation-aware composition selection and 2L adaptive width requirements above. **Job 2 finishes source implementation, integration and tests; Job 6 alone owns ChatGPT Sites release and live verification.** Historical references to Job 2 publication, release creation or live-deployment gates are source evidence and background, not active Job 2 assignments. Mark implementation complete with exact authoritative integrated SHA, changed files, test results, known limitations and the target site; hand the manifest to [Job 6](CLAUDE%20Job%206.md). A release may be queued while Job 2 remains unfinished, provided a subset passes the early-release gate. Existing verified 2A–2J remain complete; 2K and 2L remain open until their own tests pass.


## 2M. Shared interactive visual infrastructure (OPEN)

Transferred technical ownership from Job 5D–5F. Inventory authoritative ICC-System runtime dependencies with Job 5A–5B; establish a shared renderer or thin versioned adapter, stable object identity, source revisions, dependency/version requirements, update/invalidation and compatibility contract. Verify actual source-update propagation, rendering fidelity, geometry, semantic colours, transparency, glow, labels, state, supported input and revision consistency. Preserve private/public boundaries; no private source or credentials in public artifacts. Where runtime reuse is infeasible, document the exact constraint and supported fallback. Test shared renderer compatibility, resource lifecycle and regressions; do not create a parallel drifting engine. Job 4 owns production choreography; Job 5 owns catalogue, preview UI, inspector, library-specific profiling and end-user acceptance. Provide Job 5 with a tested interface and limitations. Existing static SVG infrastructure remains complete; do not redo it merely because interactive support is new.

### Retired static infrastructure checklist (historical evidence only)

| Subjob | Outcome | Evidence/status |
|---|---|---|
| ~~2A Live SVG references~~ | ~~Establish and test reusable source slots~~ | **DONE (Library scope)**: source-slot implementation, reusable fixture and Chromium evidence verified. Cross-application parity belongs to 2D–2G. |
| ~~2B Asset identity/dependencies~~ | ~~Resolve stable card addresses, renames and dependencies~~ | **DONE**: the card path is the permanent address; `docs/Card Links v1.py` finds uses, renames and replaces |
| ~~2C Destination mapping~~ | ~~Connect original question/answer/concept/variation to exact tab or resource~~ | **DONE** 2026-12-28: 120 of 120 questions and all variations mapped and live |
| ~~2D Renderer compatibility~~ | ~~Verify fidelity and source-slot/export behaviour across Library and Study Guide~~ | **DONE** 2026-12-28: the live site matches the source build |
| ~~2E Transfer~~ | ~~Put library cards in the Study Guide~~ | **DONE** 2026-12-28: releases 1 and 2 are live |
| ~~2F Synchronisation~~ | ~~A changed card shows in every place that uses it~~ | **DONE** 2026-12-28: changed People cards show their new version on the live site |
| ~~2G Fast publishing~~ | ~~Minimal-step live updates without ordinary site redeployment~~ | **DONE** 2026-12-28: a library change needs no Study Guide release |
| ~~2H Legacy retirement~~ | ~~Replace superseded art; eliminate stale active references and reintroduction paths~~ | **DONE** 2026-12-28 |
| ~~2I Verification~~ | ~~Automated checks and end-to-end readback/render/reconciliation~~ | **DONE** 2026-12-28 |
| ~~2J Documentation reconciliation~~ | ~~Refresh dated inventories, links, technical contracts and ownership after verified infrastructure changes~~ | **DONE** 2026-12-28 |

## Persistent progress and evidence (update after every assigned task)
A checked box means the **specified acceptance evidence** exists, not merely that code was written. Keep completed boxes checked across agent sessions; re-open only when a regression, changed contract, or failed verification is documented. Record the evidence URL/path, tested source SHA, destination revision, date, and remaining scope in the extended context. `[~]` is not a Markdown checkbox: use `[ ]` with **PARTIAL** or **BLOCKED** in the status text.

| Subjob | Done | Status at documentation review (2026-12-28) | Evidence needed to check off |
|---|---|---|---|
| ~~2A Library source slots~~ | [x] | **DONE**, Library scope; implementation and local Chromium evidence verified | Existing 874-card comparison and source-change reload evidence in extended context |
| ~~2D Published Library / Study Guide parity~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2B Identity and dependencies~~ | [x] | **DONE** 2026-12-27 | Rename, second rename, replace, refused cases and reverse lookup tested on a full copy of the library |
| ~~2C Destination crosswalk~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2D Renderer compatibility~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2E Transfer~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2F Synchronisation~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2G Fast publishing~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2H Legacy retirement~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2I Integrated verification~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |
| ~~2J Documentation reconciliation~~ | [x] | **DONE** 2026-12-28 | [extended context](CLAUDE%20Job%202%20Extended%20Context.md): "Live check" |

## Current status
The owner chose the **live link** on 2026-12-27. It is built. Details and the dated live check are in "Live link" in the extended context.

**Original Job 2 scope (2A–2J) is complete (2026-12-28).** Releases 1, 2 and 3 (ICC-System issues 44, 45 and 46) are live and checked. A changed library card shows in the Study Guide without a release. Do Job 2 work again only for a new kind of link, or if a live check fails.

**Stop condition:** stop before a live edit, deletion, deployment, paid runner, or private-data transfer unless separately authorised. An unavailable permission, ambiguous mapping or revision conflict is a blocker, not permission to improvise.

## End-of-session handoff (maintain, do not reset)
- Last review: 2026-12-28. **All of 2A to 2J are done; 2K–2M are open.**
- Study Guide source and release: resolve the current authoritative branch and inspect the live release for any new task. The dated release 3 check is recorded in the extended context; it does not establish the current live state.
- At handoff, append: completed subjob IDs; checked acceptance criteria; evidence links/SHAs; blocked decisions; exact next action; and whether live, Git, and rendered states match.

## Historical implementation sequence and continuing safeguards

The sequence below describes how the completed Job 2 work was planned. Treat pilots, expansion and documentation refresh as historical steps, not outstanding assignments. Apply the safeguards to new work when relevant.
- **2A DONE for Library reusable source slots.** Do not redo the known reference-slot demo. Carry published parity, Study Guide renderer compatibility and exported-snapshot limitations into 2D–2G.
- Job 1 approves assets; Job 1B approves teaching compositions. Both may develop in parallel.
- In 2D–2F, distinguish a live Library slot from a flattened/exported SVG snapshot: an exported Study Guide copy does not automatically inherit source changes; design and verify explicit regeneration, transfer and reconciliation.
- In 2H, separate historical copied `<g>` components and obsolete All Answers documentation from live-slot composition; preserve useful existing standalone artwork until verified replacement, and update README guidance without implying conversion is already complete.
- Pilot 2E–2G on a small representative approved set, including Feedback, All Answers/Companion and a combined People composition. Determine whether live references or deterministic materialised snapshots are supported at each destination. Do not promise automatic sync unless demonstrated.
- Apply 2H only after replacement readback, dependency checks and safe retirement planning. 2I is a gate on every stage, not just the last step.
- As part of 2J, refresh the Study Guide Knowledge Web's dated inventory against its current authoritative branch, reconcile cross-repository documentation links and examples, and record the exact verified revision and remaining unknowns. Documentation updates follow verified implementation, not assumed success.
- Expand from first-six pilots to the priority 120, then in bounded changed-family batches as mapping and approval allow. Respect existing API/batch limits, revision conflicts, private-source boundaries and budget.

## Definition of done
Given an approved canonical change, the system identifies precisely affected destinations, validates their mapping and revisions, uses the correct documented route, verifies visible rendering and stored revision, reconciles deployable source, and prevents stale fallback resurrection. Repeating the same update is a no-op; conflicts halt safely; failure is recorded and recoverable. Completion must be evidenced by actual tests and readback, not a document or commit. See [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md) for test results, architecture requirements and existing tool references.



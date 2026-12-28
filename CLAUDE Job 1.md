# Job 1: Educational content

[Shared context](CLAUDE%20Extended%20Context.md) · [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md)

This is a workstream plan, not a startup instruction. Execute only the work explicitly assigned by the owner. Follow [CLAUDE.md](CLAUDE.md); no runner minutes, deployment or unrelated changes without applicable authorisation.

**Identity:** Canonical People, Feedback and Theory & Concepts card authoring in My Drawing Library v2.

**Mission:** Teach accurate counselling knowledge visually, including distinctions and applications.

**Vision:** A reusable, complete source library covering all 1,100 original question families, without duplicate art.

**Goal:** Finish and quality-check the priority 120 question families, then establish complete coverage mappings and progressively expand the canonical cards.

| Subjob | Deliverable | Current status |
|---|---|---|
| 1A People | Verify existing canonical person cards; repair only confirmed defects | All 40 priority identities have matching individual SVG files on main (including shortened/alternate filenames). All 40 priority People SVGs passed an individual source-structure audit for portrait, three concepts and defining contribution; semantic, rendering and approval QA remain. Historical 39-empty-shell queue is stale. |
| 1B Feedback | Complete and validate answer/concept cards | All 120 priority families have catalogue records and matching SVG filenames (524/524); artwork/answer/rendering QA and approval remain |
| 1C Theory & Concepts | Complete and improve concept art | All 1,100 questions have a card in the library (2026-12-28); the 285 newest require a Study Guide release through Job 6 after Job 2 integration |
| 1D Coverage mapping | Map People, Feedback and Theory & Concepts for all 1,100 original questions | Done 2026-12-28: `docs/Question Card Map v1.json` |
| 1E Expansion | Finish remaining missing or weak cards in manageable batches | Future work after priority 120 and mapping |

## Execution order
1. Do not recreate any of the 40 priority People cards solely because the extended-context queue calls them incomplete. The repository inventory confirms matching files for all 40, and direct inspection confirmed populated sections for Diana Baumrind, Eric Berne, Albert Ellis and Carl Rogers. Audit the remaining 36 before assigning repairs. Select 1A, 1B or 1C according to the assigned task; use the exact existing priority list and two-group queues in [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md). Recheck statuses against current source rather than trust historical counts.
2. For each card verify facts, educational purpose, visual quality, approved colours, editable SVG, catalogue placement and displayed rendering. An empty frame, title or SVG file alone is not completion. Record missing, artwork present/recheck, ready for review, approved, or blocked.
3. Once 1A–1C are verified for the priority 120, proceed to 1D within the assigned Job 1 scope: produce a coverage ledger for all 1,100 original question IDs, including relevant people, underlying concepts, exact answer mapping references, canonical asset IDs, existing reusable cards, missing cards, duplicates and explicit not-applicable/uncertain statuses. Preserve private question text within its owning repository. Mapping is not art creation.
4. If the priority work and mapping are complete and the current Job 1 assignment has spare time/token budget, continue 1E in small batches; stop before exhaustion, record verified results and the next unfinished item. Do not spend runner minutes or start unrelated work. No automatic execution at startup.

## Completion gate
The priority 120 are complete only when the People, Feedback and Theory & Concepts coverage of every relevant family is explicitly reviewed, gaps resolved or documented, and artwork verified. Full Job 1 completion requires the same evidence for all 1,100 families. Job 2 owns technical reference/sync; Job 3 owns compositions. Do not redraw canonical artwork to solve a layout problem.

## Documentation reconciliation (2026-12-28)

The extended-context People Group 2 list is historical and no longer a reliable list of missing cards. Repository `main` contains individual SVG files corresponding to all 40 mapped priority identities, allowing for shorter names and variant spellings (e.g., Christiana Morgan, Harry Gelatt, Virginia Axline, Allen Ivey). All 40 SVGs have now been individually inspected for populated portrait, three concept elements, and defining contribution; all 40 passed this structural check. This does **not** establish rendered visual quality, educational accuracy, or owner approval. Do not commission 39 new cards. Next work: inspect the other 36 SVGs, then perform factual, pedagogical, visual and rendering QA; record only concrete defects. 1B remains a review/approval queue, 1C has library coverage but 285 newer cards require a Job 2 release, 1D is complete, and 1E is gap-driven future work. Do not equate deployment with Job 1 artwork completion.

## Complete priority People SVG source audit (2026-12-28)

**Verified on repository main: 40/40 priority People SVG files exist and all 40 contain a populated portrait group (`id="portrait"`), Theory & Concepts group (`id="theory-and-concepts"`), three concept elements (`concept-1` through `concept-3`), and defining-contribution group (`id="defining-contribution"`).** All 40 have multiple text nodes; none matched the audited TODO/TBD/placeholder markers. This is an individual source-structure inspection of all 40 files, superseding the earlier four-card sample and the historical claim that 39 were empty. **People card creation and content-population work for the priority 40 is complete.**

**Not yet verified:** browser/SVG rendering, text clipping and layout, portrait likeness, historical and counselling accuracy, educational completeness, catalogue display, and owner approval. These are remaining QA tasks, not evidence of missing artwork. Record concrete defects before assigning fixes. Do not regenerate the 39 historical Group 2 cards.

**Remaining Job 1:** 1A People QA/approval only; 1B Feedback priority-120 artwork QA and approvals; 1C Theory & Concepts educational/rendering QA (1,100 library cards exist; integration of 285 newer cards is Job 2; publication is Job 6); 1D coverage mapping complete; 1E expand only where verified gaps exist. Historical queue descriptions remain for provenance, not current completion counts.

## Feedback inventory reconciliation (2026-12-28)

A fresh comparison of the **canonical 120-question priority list** against `docs/Feedback Catalogue v1.js` and the Git-tracked `docs/Feedback/` SVG tree found **524 catalogue records across all 120 selected question families, with 524/524 corresponding SVG filenames present**. The current catalogue contains 1,600 parsed Feedback records across 848 distinct question IDs, and the repository tree contains many more Feedback SVG files; these are inventory counts, not approvals. The older **491-card** count and **22 complete / 98 missing-artwork** grouping are historical classifications and must not be used as a current creation queue. No missing SVG filenames were detected in the current 524-record priority set.

Five priority SVGs were directly inspected for content (Purple Book 827 Accreditation, 978 David Epston, 1046 Crisis Intervention, 707 Dependent Variable, 825 Revoke State Licence). All five contain actual concept artwork and no explicit placeholder marker; these samples include previously classified Group 2 items. This is evidence that the historical missing-artwork classification is stale, **not** proof that all 524 have adequate artwork. File size, SVG existence and a nonempty file do not establish quality or approval. Fifteen of the 524 SVGs are below 2,000 bytes, but short files can still contain meaningful illustrations.

**Next Feedback task:** Audit each of the 524 priority SVGs for meaningful artwork, title/takeaway, correct answer and question mapping, SVG rendering, colour/geometry and educational accuracy; record exact defective filenames and review status. Repair only verified gaps. Do not recreate files merely because they appear in historical Group 2. Reconcile the catalogue and question mappings before treating the priority 120 as approved. No deployment or GitHub-hosted runner usage is authorised by this audit.

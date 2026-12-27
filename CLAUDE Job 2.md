# Job 2: Compose reusable educational visuals

This document describes the intended work. It is not an instruction to start implementation, create a tab, modify cards, deploy, or run workflows. Apply repository guidance in [CLAUDE.md](CLAUDE.md) and [Drawing Library guidance](docs/AGENTS.md) when a specific task is assigned.

## Foundation

**Identity:** A composition workstream within the existing My Drawing Library v2. The library, its cards and several question-specific drawings already exist; inspect and improve them rather than build the library again.

**Mission:** Help learners see relationships among answers, concepts and people by arranging existing educational visuals into clear, reusable teaching presentations.

**Vision:** A flexible Study Guide where a concept or person can be taught in multiple question contexts and variations without independently redrawing the same source artwork. The wider learning outcome depends on content quality and the Study Guide's actual capabilities.

**Goal:** Establish and verify a practical way to reuse canonical visuals, and design question-specific People and All Answers layouts that communicate the relevant relationships. Work begins with the first 120 selected question families in the working order in [CLAUDE Job 1.md](CLAUDE%20Job%201.md); exact expansion, sequencing and completion targets remain open.

**For the learner:** Make it easier to recognise individual ideas, understand how they relate, and apply those distinctions in a question or variation. Treat demonstrated learning as an outcome to evaluate, not something a completed SVG proves.

## Success evidence

- A tested reuse method places source visuals correctly in each relevant environment. Record whether source changes propagate automatically, through a build, or through an explicit update; verify the actual result rather than assume synchronisation.
- People-by-question layouts use relevant canonical person cards and make meaningful connections or comparisons clear.
- All Answers layouts show the relevant concepts and relationships, using appropriate Feedback and Theory & Concepts visuals without requiring one card per answer.
- Representative original questions and variations render correctly; explain how different combinations of reusable pieces are selected. Do not claim automatic variation selection unless demonstrated.
- A reviewer can distinguish visually reviewed work, technical checks, outstanding gaps and proposed features. Finished source files alone do not prove the Study Guide or live site has updated.

## Boundaries and dependencies

Job 1 creates, completes and repairs canonical People, Feedback and Theory & Concepts cards. Job 2 reuses and composes them; a missing, incomplete or unsuitable source is a Job 1 gap, not permission to silently recreate it. Job 3 covers separately authorised transfer and reconciliation into the Study Guide.

Preserve accurate educational meaning, editable source artwork, card ownership and existing functional layouts. Use the [Study Guide Card Colour System v1.1](Study%20Guide%20Card%20Colour%20System%20v1.1.md), the Triangle palette it references, and the pedagogy guidance linked in [CLAUDE Extended Context.md](CLAUDE%20Extended%20Context.md). Treat proposed colour choices as proposals where that document leaves them open. Do not use colour alone to communicate meaning.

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

This technical capability supports the All Answers and People layouts in 2B. A successful experiment is not evidence that all layouts or destinations are already converted.

## 2B. Design layouts using reusable components

**Outcome:** Develop and test visual structures that arrange existing source pieces into clear, useful teaching presentations. Design All Answers first, then People by Question.

The Drawing Library and existing drawings already exist. Inspect them, preserve useful ideas and improve what is weak. There is no approved ideal model yet: use representative examples and iterative review to discover effective layouts rather than assume the existing compositions are final templates. The technical work in 2A and the design work here support each other; a working embedding method alone does not establish an effective educational layout.

### 2B-A. All Answers layouts

**Outcome:** Create question-specific visual teaching presentations that group relevant concepts in a useful and flexible way.

- Choose Feedback cards when they clearly teach an individual concept; choose Theory & Concepts visuals when an integrated comparison, relationship, process or matrix teaches it better. Combine them when each contributes. Do not force every answer into its own card.
- Feedback continues to explain an individual answer when selected, even when its visual is not displayed in All Answers. Match answer identities to original answer text rather than shuffled positions.
- Organise pieces around the concepts being taught. Keep related context with its concept as a movable or reusable piece; do not attach a fixed generic Key Context or Deciding Distinction section to every layout.
- Allow different questions and variations to use different combinations of concepts. Verify actual behaviour rather than implying this is already automatic.
- Preserve useful existing layouts, and improve the teaching design rather than mechanically fitting all subjects into one template.

#### Examples

**Kinds of Information, Purple Book 679:** Explore grouping the relevant Feedback pieces under measurement, validity and sampling. Remove the separate Deciding Distinction block in this proposed layout and present Social Loafing as a separate conceptual piece. A Social Loafing Feedback card exists; check whether a suitable Theory & Concepts source exists before creating one.

**Parenting Styles, Purple Book 1051:** Explore a composition with a parenting styles matrix and a discipline methods visual sourced from appropriate Theory & Concepts artwork. Individual Feedback cards remain available when an answer is selected; they do not all need to appear in All Answers. Review existing source boundaries before selecting or splitting artwork.

### 2B-B. People by Question layouts

**Outcome:** Create question-specific teaching layouts that assemble relevant canonical People cards and communicate useful relationships, contrasts or context.

- Select people based on the question and its teaching context; use source evidence and flag uncertain links.
- Reuse canonical individual People visuals. Arrange them around the relationship being taught, without duplicating source artwork or displaying the entire People library for every question.
- Choose layouts to suit the people and relationship involved. Add context as a movable, reusable piece where useful.
- People by Question is a proposed Drawing Library view; do not describe it as implemented without verification.
- Examine [Professional Boundaries and Related Theorists](docs/Drawings/professional-boundaries-people.svg) for useful ideas, without treating it as an ideal template. The current Question 3, 4 and 5 people examples also contain ideas worth examining, but the owner considers the current results poor overall. Identify useful elements and opportunities to improve them.\n- Demonstrate the design on representative questions and record where a People card is missing or unfinished.

## Reference points

- [Kinds of Information All Answers](docs/Drawings/all-answers-q4-kinds-of-information.svg)
- [Parenting Styles All Answers](docs/Drawings/all-answers-q5-parenting-styles.svg)
- [Parenting styles resource](docs/Drawings/parenting-styles-matrix-knowledge.svg)
- [Theory & Concepts drawings](docs/Drawings/)
- [Feedback assets](docs/Feedback/)
- [Professional Boundaries and Related Theorists](docs/Drawings/professional-boundaries-people.svg)\n- [People catalogue](docs/People%20Catalogue%20v1.js)
- [Library application](docs/Library%20App%20v1.js)
- [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md)

## Open decisions

The precise initial batch, composition format, whether updates can propagate to the Study Guide, the People-by-question interface, and any automated variation selection remain to be decided and tested. Do not equate this design document with a completed implementation.

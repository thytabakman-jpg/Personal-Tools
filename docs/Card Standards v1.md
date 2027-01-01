# Card Standards v1

## Purpose and authority

This is the shared **Drawing Library card-production and verification reference**, subordinate to the [Study Guide Learning Companion Educational Specification](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md) for educational role and content selection. It is not a replacement for that existing authority. This is the shared design and review reference for the **three individual educational card families** in [My Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/): Theory & Concepts, People and Feedback. [Job 1](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md) defines execution order, measurable completion and status. This document explains the deliverable for each card family, what evidence is required and how to apply Pedagogy consistently. Preserve approved existing designs and meaningful family-specific differences.

## Source map

| Source | Role |
|---|---|
| [Learning Companion Educational Specification](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md) | **Authoritative educational roles, question-corpus selection, transferable depth and non-duplication across tabs** |
| [Purple Book Pedagogy Profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md) | Existing Study Guide-specific visual teaching preferences and examples |
| [Canonical Drawings](Drawings/) | Editable People and Theory & Concepts SVGs |
| [People catalogue](People%20Catalogue%20v1.js) | Existing People records and stable identities |
| [Feedback SVGs](Feedback/) | Editable Feedback artwork |
| [Feedback catalogue](Feedback%20Catalogue%20v1.js) | Existing Feedback records, original question and answer associations |
| [Library catalogue](Library%20Catalogue%20v1.js) | Other registered educational visuals |
| [Question Card Map](Question%20Card%20Map%20v1.json) | Existing question-to-asset links |
| [Original 1,100 questions](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json) | Private canonical question/answer source; do not copy into this public repository |
| [Card colour system](../Applications/Drawing%20Library/Study%20Guide%20Card%20Colour%20System%20v1.1.md) | Cross-family colour proposals and approved Triangle-colour references |
| [Triangle colour contract](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md) | Authoritative named Triangle semantic colours |
| [Pedagogy specification](../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) | Review contract and limitations |
| [Pedagogy implementation](../Reasoning/Tools/pedagogy.py) | Native review entry points |
| [Card-making skill](../.claude/skills/make-cards/SKILL.md) | Existing card authoring, rendering and catalogue workflow |
| [Card drawing brief](../.claude/skills/make-cards/drawing-brief.md) | Detailed visual authoring guidance |
| [Independent review brief](../.claude/skills/make-cards/review-brief.md) | Independent content and render review |
| [Job 1 detailed procedures](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md) | Family-specific review and examples |

## Shared definition of a completed card

A completed card is a **real, editable, registered educational SVG**, not a placeholder or a title-only frame. The three card families are distinct educational roles, not interchangeable artwork categories; All Answers and Combined People are compositions owned by Job 2, while cross-family Pedagogy is a review gate, not a fourth card family. It communicates a defensible learning objective through accurate text and meaningful visuals. Its title, subtitle, names, dates, axes, labels and metadata are correct; it renders legibly in the actual Library; its source identity and mappings resolve; applicable Pedagogy reviews have been documented, with native operations used where required by the assigned workflow or useful to resolve a concrete issue; actionable recommendations have been evaluated, implemented where warranted and rechecked. A native tool result alone does not certify factual accuracy, learning gains or rendered quality. Record the revision, render evidence and reviewer status. Mark **DONE** only after those checks pass. Distinguish technical verification from owner approval and measured learner outcomes.

## Theory & Concepts

**Deliverable:** One appropriate reusable visual for each distinct theory, concept or meaningful comparison required by the 1,100 Purple Book questions, allowing a single card to serve multiple questions and intentional paired or multi-object designs.

**Procedure:** Follow the [educational specification's content-selection procedure](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md): inspect the complete relevant question corpus, including stems, choices and explanations; count distinct question IDs, resolve compressed shared strings, distinguish essentials from adjacent transfer concepts and record justified exclusions. Read all 1,100 original questions, identify every theory/concept/contrast/application, compare against existing [Drawings](Drawings/) and [Question Card Map](Question%20Card%20Map%20v1.json), then research and repair genuinely missing or inaccurate material. Verify definitions, examples, stages, sequences, differences, application, diagrams, annotations and learning relevance. Use a shared width and legible hierarchy where established; allow height and internal visual structure to fit the idea. The [Job 1 concept procedures](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#1a3-theory--concepts-card-review) include stage-system examples and special considerations.

**Evidence:** 1,100-question coverage ledger, distinct concept IDs, mapped SVG paths, gaps/exception decisions, Pedagogy result per relevant card, rendered checks and revision-pinned repairs.

## People

**Educational boundary:** Follow the [Study Guide's People tab definition](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md): teach contributors and their actual contributions, keeping biography proportionate; transferable theory belongs in Theory & Concepts.

**Deliverable:** Accurate individual thinker/person cards for every relevant person represented by the original questions, linked to the existing [People catalogue](People%20Catalogue%20v1.js).

**Procedure:** Work through the existing catalogue and SVGs; cross-check original questions for missing people. Verify identity, dates, historical contributions, theory attribution, defining concepts, portraits, template, labels, aliases and question associations. Avoid invented relationships or unsupported portraits. Use the [People template](Drawings/People%20-%20Thinker%20Template%20v1.svg), [card colour system](../Applications/Drawing%20Library/Study%20Guide%20Card%20Colour%20System%20v1.1.md) and [Job 1 People review](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#1a1-people-card-review).

**Evidence:** Every existing relevant People record reviewed; missing person decisions, corrected SVGs, updated catalogue and aliases, Pedagogy and rendered evidence per card.

## Feedback

**Educational boundary:** Follow the [Study Guide's Feedback tab definition](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md): explain correctness in the selected question context, preserve original answer identity and avoid duplicating the transferable concept lesson.

**Deliverable:** Accurate individual educational Feedback cards for the relevant original question answers, with meaningful explanatory artwork and correct associations.

**Procedure:** Work through existing [Feedback catalogue](Feedback%20Catalogue%20v1.js) and [Feedback SVGs](Feedback/). Distinguish authored cards from blank Option A–D placeholders. Verify why an option or concept is correct or incorrect in the question context. Reuse concept cards when options pair, reorder or combine concepts; correctness of an answer is distinct from truth of a reusable concept. Preserve the ordinary 163 × 204 template and approved [always-wrong stop-sign exception](Feedback%20Templates/Stop%20Sign%20Template%20v1.svg). Follow the [Job 1 Feedback review](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#1a2-feedback-card-review) and [Feedback decisions](../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%201%20Extended%20Context.md#feedback-card-design-decisions).

**Evidence:** Every applicable Feedback record reviewed, answer and variation IDs verified, authored-versus-placeholder status, repaired SVGs, catalogue links, Pedagogy and rendered checks per card.

## Evaluation methods and integration gates (not card families)

For **each individual family**, perform the required Pedagogy review using revision-bound inputs, invoking applicable native [Pedagogy](../Reasoning/Tools/pedagogy.py) operations when the task requires them or they materially improve the review; inspect learning objectives, instructional alignment, representation, conceptual distinctions, SVG/layout and accessibility as supported by the actual input. Record tool output and implement actionable recommendations; independently check factual accuracy and actual browser rendering.

**Phase 2, after all three family reviews:** Perform a separate **cross-family** evaluation: test whether the same concept uses consistent colour meaning, whether visual hierarchy and terms transfer effectively, whether similar teaching tasks benefit from a shared grammar, and whether family-specific exceptions remain useful. Implement beneficial repairs across all affected families, then re-run relevant checks. The [card colour proposal](../Applications/Drawing%20Library/Study%20Guide%20Card%20Colour%20System%20v1.1.md) does not independently prove owner approval for universal recolouring; use the [Triangle colour contract](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md) for defined concepts.

## Educational authority and exception handling

The [Study Guide Learning Companion Educational Specification](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md) owns educational tab roles and source selection. The [Purple Book Pedagogy Profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md) supplies site-specific teaching preferences; the [general Pedagogy specification](../Reasoning/Documentation/Tool%20Specifications/Pedagogy%20Specification.md) supplies optional review operations and their limits. The [card colour system](../Applications/Drawing%20Library/Study%20Guide%20Card%20Colour%20System%20v1.1.md) is a proposal for future card design, not approval to recolour existing cards. Preserve approved artwork and owner decisions; record exceptions and evidence instead of imposing uniformity where the teaching roles differ. A source check, native tool report, visual render and learner outcome are separate kinds of evidence.

## Completion tracking and destination

Record each task's concrete source-file output and verification in the [Job 1 Evidence register](Job%201%20Evidence%20v1.md). Use the [19-item Job 1 checklist (17 production tasks plus 2 gates)](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%201.md#phase-1-produce-and-verify-the-three-card-families) as the single task-status authority: 7 Theory & Concepts, 5 People and 5 Feedback boxes. Cross-family Pedagogy and GitHub alignment are separate phase gates. Do not create a competing checklist in this standards document. Mark a box only after its stated evidence and acceptance criteria are met; per-card coverage remains in canonical records and supporting evidence. A verified no-change outcome requires a recorded source SHA and inspection result, not an empty evidence table. Complete the five stage statuses and final Job 1 status in the [evidence completion register](Job%201%20Evidence%20v1.md#completion-register).

The only card-family rows are **Theory & Concepts, People and Feedback**. Individual Pedagogy is a required verification step within each family; cross-family Pedagogy is a separate system-wide improvement gate; GitHub alignment is the final integration gate. Track those gates separately from card counts.

Use one row per reviewed card/concept or question mapping: `family | question_id | concept_or_person_or_answer_id | canonical_svg | catalogue_id | source_sha | facts_checked | labels_checked | rendered | pedagogy_checked | repairs_verified | owner_review | status | evidence_link`. Status values: **NOT STARTED**, **IN PROGRESS**, **BLOCKED**, **REVIEW REQUIRED**, **DONE**. Count DONE only with recorded evidence. The Job 1 task-level status is DONE only when its entire applicable scope meets the task's measurable acceptance criteria.

Commit canonical edits to [Drawings](Drawings/) or [Feedback](Feedback/), update canonical root-level [Library catalogue](Library%20Catalogue%20v1.js), [People catalogue](People%20Catalogue%20v1.js), [Feedback catalogue](Feedback%20Catalogue%20v1.js) as applicable and the [question map](Question%20Card%20Map%20v1.json), synchronise organised mirrors with [Sync Library](Sync%20Library%20v1.py) and [Sync Artwork](Sync%20Artwork%20v1.py), check with [Check Library](Check%20Library%20v1.py), and verify publication through [shared release](../Infrastructure/Visual%20Operations/CLAUDE%20Release.md). [Job 3](../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%203.md) owns Study Guide native integration and reconciliation.

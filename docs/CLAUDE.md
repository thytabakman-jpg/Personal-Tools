# NCE Visual Learning System: Project Orientation

This file is a **context map**, not an active task request, implementation plan, or instruction to read every linked file. It helps Claude understand the project when entering the Drawing Library directory. Read a linked source only when the user's **specific next task** requires it. Do not launch audits, bulk generation, tests, or GitHub Actions merely because this file exists.

## Where this fits

- [Live Drawing Library](https://thytabakman-jpg.github.io/Personal-Tools/)
- [Repository-wide CLAUDE.md](../CLAUDE.md) and [Drawing Library AGENTS.md](AGENTS.md) contain existing operating context.
- [Drawing Library Knowledge Web](../Documentation/Knowledge%20Web.md) and [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md) locate ownership and relationships.

**Core distinction:** Job 1 creates canonical educational content. Job 2 composes that existing content into question-specific presentations. These are independent jobs; no task is assigned by this file.

## Job 1: Populate canonical educational cards

### 1A. People

Existing People cards include completed, partial, and template-only profiles. Future work selects relevant facts about thinkers, theorists, researchers, concepts and contributions from the existing Purple Book question context and verified sources. A person has one canonical card, not one duplicated profile per question. Do not invent information to fill space.

**Reference pointers, not a reading list:**
- [People catalogue](People%20Catalogue%20v1.js)
- [People SVG drawings](Drawings/)
- [Existing thinker template](Drawings/People%20-%20Thinker%20Template%20v1.svg)
- [Original Purple Book questions (1,100), JSON](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)

### 1B. Feedback

Existing authored Feedback SVGs coexist with **3,920 intentionally blank** answer-option SVGs covering 980 additional question families. Blank files are not completed artwork. Future work fills them with accurate explanations and teaching visuals grounded in the existing question, correct answer, and distractors. Preserve established templates and completed artwork.

**Reference pointers:**
- [Feedback SVG directory](Feedback/)
- [Authored Feedback catalogue](Feedback%20Catalogue%20v1.js)
- [Blank Feedback catalogue](Blank%20Feedback%20Catalogue%20v1.js)
- [Drawing Library instructions](AGENTS.md)
- [Original Purple Book JSON](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/purple-book/data/book.json)

The question bank and its mapping already exist. Do not regenerate them as an onboarding step.

## Job 2: Compose canonical SVGs into question-specific presentations

### 2A. Feedback / Theory & Concepts → All Answers

All Answers assembles relevant source visuals into a question-level teaching display. The appropriate sources may be Feedback cards or Theory & Concepts drawings. Preserve the quality of existing layouts: some ideas benefit from four separate answer cards; others from one integrated conceptual diagram. The existing six All Answers SVGs are standalone compositions; do not assume they already use live linked assets.

**Reference pointers:**
- [Q4: Kinds of Information](Drawings/all-answers-q4-kinds-of-information.svg)
- [Q5: Parenting Styles](Drawings/all-answers-q5-parenting-styles.svg)
- [Drawings including Theory & Concepts](Drawings/)
- [Feedback assets](Feedback/)
- [Library application](Library%20App%20v1.js)

An existing Claude-created **linked SVG demo** reportedly contains **“Change SVG 1”** and demonstrates nested/linked SVG reuse. Its exact path remains **unverified**. Recover that prior work when a future task requires embedding; do not automatically rebuild the proof of concept.

### 2B. People → People by Question

The intended Drawing Library has two different People views:
- **People:** canonical individual person cards.
- **People by Question:** a **proposed new tab** for question-specific presentations that reuse canonical People SVGs, adding comparisons, relationships, and context without duplicating the source artwork.

The full standalone People library is not intended to appear wholesale in the Study Guide. Do not describe the proposed tab as implemented until verified.

**Reference pointers:**
- [People catalogue](People%20Catalogue%20v1.js)
- [People template](Drawings/People%20-%20Thinker%20Template%20v1.svg)
- [Library application](Library%20App%20v1.js)
- [Study Guide Knowledge Web](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Knowledge%20Web.md)

## Shared visual design authority

Consult only when the assigned task involves educational content or visual design:
- [Pedagogy Specification](../Documentation/Tool%20Specifications/Pedagogy%20Specification.md)
- [Study Guide pedagogy profile](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/pedagogy-profile.md)
- [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md)

The first six Study Guide questions are particularly important polished teaching examples. Preserve canonical art and established semantic colours.

## On entry

This document supplies vocabulary and file locations only. **No work is requested by reading it.** Do not scan the 1,100-question JSON, enumerate thousands of SVGs, audit the repositories, plan every workstream, or modify files just to onboard. Wait for the user's specific task, then open the smallest relevant set of linked sources. Do not consume GitHub Actions runner minutes without explicit, task-specific permission.

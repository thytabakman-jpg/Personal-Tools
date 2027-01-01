# Study Guide Card Colour System v1.1

## Status and purpose

Working design for discussion, based on the owner's direction that People card borders carry the main colour and the existing bullet points can share it. The examples and remaining decisions below are proposals, not evidence of approval or a completed recolouring. Applies to future Drawing Library People, Feedback and Theory and Concepts card work, and to Study Guide copies when separately synchronised. Preserve existing artwork until a specific card change is requested.

## Source of colours

The [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md) and [runtime palette](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/palettes.js) define concept colours. Do not invent alternatives for Triangle concepts. The core colours are Thoughts `#B38FE5`, Feelings `#00BCAA`, Behaviours `#DB9046`. Use a more specific named token only when that specific concept is actually being taught. Other material need not be forced into the Triangle.

## General rule

Colour communicates what a visible element represents. Choose one primary concept only where the card really centres that concept. Use a restrained accent, readable neutral text, and clear labels. Do not rely on colour alone. Keep the existing template and its normal background treatment; do not add decorative backgrounds or broad colour fills. Recheck contrast at the actual display size and background.

## People cards

- The thin outer border is the primary location for a card's concept colour. Small existing bullet markers may use the same accent, as in the current thinker template. Avoid making the portrait, headings, body text, dividers and background all the same saturated colour.
- Use one concept colour when the card's teaching focus has a clear, defensible connection. The colour describes the card's focus, not a complete classification of the person or everything they believed.
- If the person spans several concepts without a clear primary focus, or the connection is unclear, use the existing neutral template border and bullets. Do not assign colours merely because the person worked in psychology. Multiple colours can appear in a labelled teaching diagram when they clarify a real distinction; do not split or gradient the outer border by default.
- Example for review: an Ellis card specifically teaching beliefs may use the Thoughts border and matching bullets; REBT also addresses feelings and behaviour, so avoid presenting purple as his entire theory. A person card centred on research statistics may stay neutral.
- Preserve the name, dates, portrait, theory, concepts and contribution. Do not invent facts or portray a placeholder as complete. Template: [People - Thinker Template v1.svg](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/Drawings/People%20-%20Thinker%20Template%20v1.svg).

## Feedback cards

- One card teaches one concept. Where it directly teaches a Triangle concept, use its exact colour on the thin outer border and, when useful, small matching accents. Keep titles, subtitles and explanations legible and restrained. When the artwork compares labelled concepts, colour the relevant objects to identify each concept, while keeping the frame neutral if no one concept dominates.
- When a card concerns another subject, use the established neutral card style. Correct and incorrect answer status is independent of Triangle colours; do not use green, red or any Triangle token as a substitute for a written answer status.
- Retain the ordinary 163 × 204 card frame and established title, subtitle and footer style. Reuse paired concept cards side by side; the combined answer's correctness belongs to the answer, not either concept card.
- Exception: the established always-wrong practice card uses the red stop-sign shape and white border. Its warning meaning takes priority over the Triangle frame rule. Use this only for genuinely always-wrong practices, not all incorrect answers. [Stop sign template](https://github.com/thytabakman-jpg/Personal-Tools/blob/main/docs/Feedback%20Templates/Stop%20Sign%20Template%20v1.svg).
- Example for review: a card explicitly explaining behavioural rehearsal may use the Behaviours accent; an independent versus dependent variables comparison can remain neutral unless a different meaningful visual encoding is explicitly defined.

## Theory and Concepts cards

These rules are a proposed extension for review. Each card teaches a theory, concept or meaningful comparison; its content determines the colour. Use the standard shared card width and outline; allow height to fit the material. Preserve existing layouts and finished artwork until a specific change is requested.

### Border and title

- **One clear Triangle concept:** use the approved colour of that concept for the thin outer border. For a specific named sub-concept, use its approved token when it is the actual topic. Keep the title in the established readable title colour; a coloured border does not require a coloured title.
- **Several equally important Triangle concepts:** keep the outer border neutral. Use the separate concept colours inside the visual only where they identify labelled concepts. Do not divide the border into segments or apply a gradient by default.
- **Unrelated or uncertain topic:** use the established neutral border and title treatment. Do not categorise a theory as Thoughts, Feelings or Behaviours simply because it belongs to psychology.

### Bullets, artwork and diagrams

- For a single-concept card, small bullet markers may match its border. Keep bullet text neutral and legible. Do not colour the whole paragraph, every divider and every illustration simply to repeat the accent.
- For a comparison, a bullet marker may use a concept colour when the adjacent label explicitly identifies that concept. Use neutral bullets for general statements. Keep each colour tied to the same meaning throughout the card.
- In a diagram, colour only the labelled objects or relationships that benefit from the distinction. Keep neutral connecting lines unless a line itself has a defined meaning. Words, shapes or position also convey the distinction, so the visual remains understandable without colour.
- Select the diagram for the lesson: a spectrum for a continuum, a table for aligned comparisons, or an appropriate relationship diagram. Do not imply causation, stages or a Triangle structure without support.

### Examples for review

| Card focus | Border | Interior treatment |
|---|---|---|
| Thoughts: a card explicitly explaining the Thoughts concept | Thoughts purple | Neutral title and text; small purple bullets or a purple labelled concept object. |
| Thoughts, Feelings and Behaviours: their relationship | Neutral | Label each concept and use its own approved colour on its corresponding object. Show a relationship only as supported by the lesson. |
| Reliability versus validity | Neutral | Label each side; a restrained comparison scheme may distinguish them, without implying they are Triangle concepts. |
| A named sub-concept such as Want | Want token | Use the specific approved colour when the card actually explains Want; a general goal or preference alone is not enough to establish the mapping. |

Check colours and contrast against the actual surface. Reuse an existing canonical card and its meaning where appropriate. Unclear classifications remain neutral until reviewed. These examples do not represent an audit or approval of existing cards.

## Authority and educational boundaries

This document proposes card-level accent treatments; it does not supersede the [Study Guide Learning Companion Educational Specification](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Learning%20Companion%20Educational%20Specification%20v1.md), [Card Standards](../../docs/Card%20Standards%20v1.md), or the approved [Triangle Colour System](https://github.com/thytabakman-jpg/ICC-System/blob/study-guide-source-recovery/Projects/Study%20Guide/Resources/triangle/components/model/Triangle%20Colour%20System%20v1.md). People, Feedback and Theory & Concepts remain distinct card families; All Answers and Combined People are compositions, not additional individual card families. Colour represents an identified concept, not answer correctness or a person's permanent classification. Keep unapproved colour proposals separate from existing approved card appearance.

## Card review

1. Identify the actual concept and educational purpose. Verify whether the Triangle mapping is direct and specific.
2. Select the approved token, or retain the neutral style. For mixed or uncertain cases, do not guess.
3. Check the border and bullet accents are restrained; confirm labels remain understandable without colour.
4. Inspect the SVG in the actual Library and Study Guide contexts at phone and desktop sizes for legibility, contrast, clipping and visual weight. Preserve editable objects and existing source references.
5. Record exceptions and unresolved classifications. Reuse the same canonical card where applicable. Library changes do not automatically update the separate Study Guide or Teleprompter.

## Open design decisions

- Whether border and bullets always match, or individual bullet markers may identify different labelled concepts in a multi-concept People card.
- Which existing cards have a sufficiently clear primary concept, and which stay neutral. Determine this card by card with the owner, not by blanket recolouring.
- Whether approved finished cards retain established colours when they differ from this proposal. Preserve them pending an explicit review.

## Related teaching guidance

[Purple Book Pedagogy Profile](https://github.com/thytabakman-jpg/Reaserch/blob/main/Projects/Education/Study%20Guide%20History/Purple%20Book/Library%20Archive/Purple%20Book%20Pedagogy%20Profile%20v1.md): meaningful colour, readable visuals, and visual forms that match the material. This is an archived profile, not evidence of a currently loaded tool. The current People template already uses one accent on its frame and bullets; the proposal narrows other uses to avoid visual overload.
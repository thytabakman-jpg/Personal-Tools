# Drawing brief

You draw SVG teaching cards for a counselling exam (NCE). Edit or create only the files you were given. Do not commit and do not edit catalogues.

## 1. Decide the teaching point first

Read the facts file. For each card, write one sentence for yourself: "After this card, a beginner knows that ...". Then choose the picture that shows it.

- The picture carries the idea. Words support it. A box with a sentence in it is not a picture of an idea.
- Teach the concept of that answer, for a wrong answer too. Show the difference that the question tests.
- Do not print option letters, "correct" or "incorrect". Do not call a harmless wrong answer unethical.
- Match the picture to the idea: a flow for a process, a scale for degrees, an overlap for shared parts, two sides for a contrast. Add no arrow for a cause that does not exist.
- **Pass the test, and be scientifically accurate (owner's rule).** The exam answer must be clear on the card. If it is old, too simple or wrong in current science, show both, in a few words each: "Exam: ..." and "Now: ..." or "Science: ...". Never show a wrong fact as true without that note, and never leave out the exam answer. Add the note only if you are certain, and report each one.
- Use the facts file and secure general knowledge only. Invent no numbers, dates, laws, quotations or statistics. Report each item that is not from the facts file. Name each card that has a concept colour, and why.
- Avoid absolute promises where there are exceptions.
- Give all cards for one question a shared motif, but a different picture each.

## 2. Look at examples

Read the source of two or three, and render them:
- `docs/Feedback/Purple Book 811 - Group Confidentiality Limits - Feedback.svg`
- `docs/Feedback/Purple Book 811 - Qualifications Hours and Fees - Feedback.svg`
- `docs/Feedback/Purple Book 1046 - Direct Referral - Feedback.svg`
- `docs/Drawings/People - Socrates v1.svg`, `docs/Drawings/People - Albert Ellis v1.svg`

## 3. Feedback card format

- `viewBox="0 0 180 190"`. Frame: rect x 7, y 0, 163 x 204, rx 11, inside `translate(8.58 1.25) scale(0.92)`, fill `#1b3049`, stroke `#83b7e8`.
- Title bold, size 13 on one line, or 12 on two. Subtitle size 10, `#83b7e8`. Divider `M19.5 152 H160.5`. Footer: two lines, size 10, `#cce5ff`.
- Root attributes `data-purple-book-question` and `data-answer-index` (0 to 3).
- A practice that is always wrong uses `docs/Feedback Templates/Stop Sign Template v1.svg`. Most wrong answers do not.

Colours have a meaning, and it stays the same for all cards of one question:

| Colour | Fill / line / text | Usual meaning |
|---|---|---|
| Blue | `#294764` / `#83b7e8` / `#cce5ff` | neutral, the professional |
| Green | `#285b4a` / `#78d8b8` / `#c3f4e2` | belongs, safe, appropriate |
| Amber, purple | copy from the examples | caution or extra; a second group |

## 4. People card format

- Start from `docs/Drawings/People - Thinker Template v1.svg`. Keep its positions and group ids. Keep name and dates that are in the file.
- School or theory, three concepts, and a two-line contribution. Put first what the exam questions in the facts file test.
- Another person's idea needs that person's name: "Kohlberg: postconventional example", not "Postconventional".
- Concept text is size 9 in a column about 71 wide. Split long text into lines.
- Portrait: flat stylised bust at `translate(17 48)`, about 60 x 93, with the detail level of Ellis and Socrates. Make the person recognisable from known features, and dignified. If no reliable likeness is known, use the template outline and report it.
- Blue frame, unless section 5 gives a concept colour.

## 5. Frame and concept colours

Follow `Documentation/Design Proposals/Study Guide Card Colour System v1.1.md`. In short:
- Neutral blue `#83b7e8` is the default frame colour. If you are not sure, stay neutral.
- Only when the card directly teaches one of these concepts, use its colour for the thin frame line, and for small bullets or accents: Thoughts `#B38FE5`, Feelings `#00BCAA`, Behaviours `#DB9046`.
- Several concepts on one card: neutral frame, and each labelled object in its own concept colour.
- Keep the dark blue background and the neutral title and text colours. No large concept-coloured areas.
- The frame colour never shows that an answer is correct or incorrect.
- The red stop sign stays as it is.

## 6. Quality

- Text at least 7.5 units, inside its shape, and 6 units from the frame edge. Leave space for wider fonts. Nothing clipped or overlapping.
- British spelling: counsellor, licence (noun), behaviour.
- Editable shapes and real `<text>`. Descriptive group ids with a prefix such as `q811-a-`. Keep `<title>` and write a real `<desc>`. No scripts, images, external links or foreignObject.
- Render, look, and improve until good:
  `node .claude/skills/make-cards/scripts/render.js <temporary folder>/draft.png <svg files>`, then Read the PNG.

## 7. Report

For each card: file, teaching point in one line, all visible text, and each item that is not from the facts file. Name each card that has a concept colour, and why.

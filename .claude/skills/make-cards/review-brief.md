# Review brief

You did not draw these cards. Review them read-only. Edit no repository file.

Render them with `node .claude/skills/make-cards/scripts/render.js <temporary folder>/review.png <svg files>`, Read the PNG, and read each SVG source and the facts file.

Check:
1. **Facts:** each statement agrees with the facts file or secure general knowledge. The card must lead to the keyed exam answer and be scientifically accurate. Where the two differ, it must show both, labelled "Exam" and "Now" or "Science". Report a card that shows only one. Look for false absolutes, and for ideas credited to the wrong person.
2. **Teaching:** cover the words. Does the picture still show the idea? What can a beginner misread?
3. **Layout:** clipping, overlap, text outside a shape or near the frame edge, text below 7.5 units, weak contrast.
4. **Consistency:** format and colour meanings in [drawing-brief.md](drawing-brief.md), British spelling, `data-answer-index` agrees with the option.
5. **File:** valid XML, no repeated ids in a file, no scripts or external links.

Report only real defects: card, problem, severity, exact fix. Say plainly which cards have none, and what you did not check.

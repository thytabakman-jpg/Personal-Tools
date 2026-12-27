---
name: make-cards
description: Make or finish teaching cards for My Drawing Library - Feedback cards for Purple Book questions and People cards for thinkers - then check them, commit to main and list what was done. Use when the owner asks to make, roll out, fill in, draw or repair cards, names a Purple Book question number for cards, or names a person for a People card. Not for All Answers compositions, Triangle work or the Study Guide.
---

# Make cards

The owner's standing rule: no progress feedback. Ask only a question that blocks the work. Do the work, commit to `main`, then list what was done.

## Who does what

The owner has approved these models for this skill. Pass `model` explicitly.

| Step | Model |
|---|---|
| Find, catalogue, check, commit | The main chat, whatever model it is on |
| Decide the teaching point and draw | One `opus` subagent for each batch of up to 8 cards |
| Independent review | One `sonnet` subagent for the whole request |

Do not write your own drawing instructions. The drawing agent reads [drawing-brief.md](drawing-brief.md), and the review agent reads [review-brief.md](review-brief.md).
For a wording or colour fix on a finished card, use no subagent: edit, render, look, and go to step 5.

## Steps

Run commands from the repository root. `T` is a temporary folder outside the repository.

1. **Get the facts.**
   - Question: `python3 .claude/skills/make-cards/scripts/question.py 811 --cache "$T" > "$T/facts.txt"`. Several numbers are allowed.
   - Person: `python3 .claude/skills/make-cards/scripts/question.py --person Plato --cache "$T" > "$T/facts.txt"` finds each question that names them.
   - The source is the private `ICC-System` repository. If access fails, add that repository with read access and try again. Never copy its question text into this public repository. If access is not possible, stop and tell the owner. Do not guess a question from its filename.
2. **Find the files.** `git -c core.quotepath=false ls-files docs | grep -E 'Purple Book 811 |People - Plato '`, and grep the catalogues for the same names.
   - Named file with a frame only ("Illustration to be added", "Blank thinker card"): fill in that file.
   - Finished artwork: do not redraw it unless the owner asked. Report it as already done.
   - Only `Option A` to `Option D` files: these are hidden blanks. Leave them. Create `docs/Feedback/Purple Book N - Concept Name - Feedback.svg` for each concept.
   - Same concept already has a card, a paired option ("A and B"), or a practice that is always wrong: follow "Feedback card rules in short" in `CLAUDE.md`. Search titles before you create a card.
3. **Draw.** Start the Opus agent. Its prompt needs only: "Read .claude/skills/make-cards/drawing-brief.md and follow it", the path of `facts.txt`, the exact list of files to edit or create with the option index of each, and the temporary folder.
4. **Look and review.** Render the cards and look at them yourself:
   `node .claude/skills/make-cards/scripts/render.js "$T/cards.png" <svg files>`
   Then start the Sonnet agent with review-brief.md, `facts.txt` and the file list. Fix each real defect. Send a drawing defect back to the same Opus agent; fix wording yourself. Render again after a fix.
5. **Update the catalogue.** Set `words` to the question or person name plus all visible text on the card.
   - Feedback: `docs/Feedback Catalogue v1.js`. A new card needs a new record at the end of `LIBRARY_FEEDBACK`, in the same form as its neighbours, with `bookQuestion` and `optionIndex` (0 to 3).
   - People: `docs/People Catalogue v1.js`. Keep the position number of an existing record. A new person needs the next unused number.
6. **Check.** Both must pass:
   - `python3 "docs/Check Library v1.py"`
   - `node .claude/skills/make-cards/scripts/check-page.js "Feedback|811|Graduate Course List" "People|Plato|Plato"`. Each item is tab, search text, and expected card title.
7. **Commit to `main`.** Stage only the card files and catalogues. Run `git fetch origin main`. If `main` moved, merge it and repeat step 6. Then `git push origin HEAD:main`. Never force. Changes in `docs/` start no workflow; if you changed anything else, read hard rule 1 in `CLAUDE.md` first. If the push is refused, say so.

## Final message

Short and in simple English:
- one line for each card: name, and new, filled in or repaired
- anything that is not from the book, or that you could not check
- "Done, and on `main`."

No process report, no praise, no offer of more work.

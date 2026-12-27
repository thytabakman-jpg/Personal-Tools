# How to use make-cards

You do not write drawing instructions, and you do not choose models. The skill does both.

## Do this

1. Start a **new chat** on this repository, on **Sonnet**. One chat for each batch of cards is best.
2. Type one line:
   - `/make-cards 707`
   - `/make-cards 811, 813 and 816`
   - `/make-cards Jean Piaget and Carl Rogers`
3. Wait for the list of finished cards. They are then on `main`, and the live site updates from there.

If a message asks for access to `ICC-System`, allow it. The question texts are there.

## Add one more line only when you want something special

- **A teaching point:** "707: people mix up which variable you change."
- **A look:** "Use a scale, not boxes."
- **A redraw:** "Redraw Direct Referral." Without this, finished cards are not changed.

## Good to know

- **Batch size:** about two questions (8 cards) at a time. Bigger batches are harder for you to check.
- **Cost:** each batch uses one Opus agent to draw and one Sonnet agent to review. For a small wording fix, say only what to change. The skill then uses no agents.
- **Your check:** look at each card for five seconds. Is the idea clear without the words? If not, say which card and what is unclear.
- **The same complaint two times?** Say "add this to the card rules". It then goes into `drawing-brief.md`, and all future cards follow it. This is how the cards get better.
- **Undo:** say "undo the last cards". Nothing is lost, because Git keeps each version.
- **Not in this skill:** All Answers, Triangles and the Study Guide.

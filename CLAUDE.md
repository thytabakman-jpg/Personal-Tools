# Claude Code repository guide

Short guide, loaded in every session. The full background is in [CLAUDE Extended Context.md](CLAUDE%20Extended%20Context.md). **This file is orientation, not a task.** Wait for the user's request, then open only what that request needs. Do not open links just because they are listed here.

## Messages to the owner

Applies to all work, in every session. Send only (1) a question that needs an answer, or (2) finished work. No progress, no "still working", no notes on what was checked. If there is neither, say nothing.

## What this repository is

- **My Drawing Library** (`docs/`): SVG teaching cards for the NCE exam, tied to the 1,100 Purple Book questions. This is the usual work area. [Live site](https://thytabakman-jpg.github.io/Personal-Tools/), published from `main`, folder `/docs`.
- **Python tool system** (`Tools/`, `Core/`, `ICC/`, `Tests/`, `Maintenance/`, `Documentation/`): a separate system that the owner runs with ChatGPT and GitHub Actions. Leave it alone unless the task names it.
- **Not here:** the Study Guide and Triangles app is in the private `ICC-System` repository, branch `study-guide-source-recovery`. The Ma Tovu Teleprompter is a separate live system. Do not assume automatic synchronization between them; Job 3 defines accepted-card integration; Job 5 defines interactive renderer reuse.

## Hard rules

1. Runner options: use suitable local checks or a verified self-hosted runner, including the owner's computer when available. Standard GitHub-hosted runners in public repositories are free for Actions compute; private hosted runners draw from included usage and may incur charges, while larger runners and storage may cost extra. GitHub-hosted runner minutes require explicit permission for the specific task. Before a push, pull request or dispatch, inspect workflow triggers, `runs-on`, permissions, side effects and applicable costs. For an authorized manual run, open Actions, select a workflow with `workflow_dispatch`, choose the branch and inputs, run it, then inspect the actual job and logs. Do not expose private files or secrets to public repositories. See https://docs.github.com/en/actions/concepts/billing-and-usage and https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow. On `main`, changes to `Documentation/`, `Tools/`, `Core/`, `ICC/`, `Tests/`, `Benchmarks/`, `Maintenance/`, `README.md`, `README GitHub Integration.md`, `Public Batch v1.json` or `.github/workflows/` can start workflows.
2. Do not deploy or publish only because a file changed. Drawing Library GitHub Pages publication and Study Guide ChatGPT Sites publication are separate; a repository commit alone does not prove either site updated.
3. Do not rename, move or restructure existing files unless asked. The owner's ChatGPT setup and saved browser data depend on current paths.
4. This repository is public. Do not copy `ICC-System` content, personal data or secrets into it.
5. Do not invent facts, dates, answers, decisions or test results. Report what you checked and what you did not.
6. Preserve completed artwork, editable SVG structure, colours and catalogue references unless the task changes them.

## Active workstreams

Jobs 1–6 are active, with current ownership defined by the navigation below. Historical assignments in extended context are reference material, not current instructions. Job 2 owns educational compositions; Job 3 owns Study Guide integration and accepted-card updates; Job 6 owns dinosaur visuals. Publication is governed by the separate [shared release process](CLAUDE%20Release.md).

## Where to look

"Context" means `CLAUDE Extended Context.md`. Run `grep -n '^#'` on it, then read only the named section.

| Task | Open |
|---|---|
| Make, fill in or repair cards | The `make-cards` skill (`.claude/skills/make-cards/`) |
| Edit or add any card | [docs/AGENTS.md](docs/AGENTS.md) (short), then the one SVG and its catalogue record |
| People cards | [Job 1](CLAUDE%20Job%201.md): `1A.1 People`; detailed current QA requirements in its linked extended context; historical queues are non-operative. Template: `docs/Drawings/People - Thinker Template v1.svg` |
| Feedback cards, new or repair | [Job 1](CLAUDE%20Job%201.md): `1A.2 Feedback`; [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md): Feedback card design decisions |
| Theory & Concepts cards | [Job 1](CLAUDE%20Job%201.md): `1A.3 Theory & Concepts` |
| Shared static/interactive renderer, references, mapping, synchronization and verification | [Job 3](CLAUDE%20Job%203.md) (active 3A–3C), with Job 5 for interactive library runtime; [Job 2 extended context](CLAUDE%20Job%202%20Extended%20Context.md) for tests and tool contracts |
| All Answers, Combined People, question/variation compositions | [Job 2](CLAUDE%20Job%202.md): `2A.1–2A.5`; [Job 1 extended context](CLAUDE%20Job%201%20Extended%20Context.md) |
| Triangle transitions | [Job 4](CLAUDE%20Job%204.md); [Job 4 extended context](CLAUDE%20Job%204%20Extended%20Context.md); needs ICC-System access |
| Interactive Triangle catalogue, inspector, dinosaur SVGs and library workspace | [Job 5](CLAUDE%20Job%205.md); [Job 5 extended context](CLAUDE%20Job%205%20Extended%20Context.md) |
| Teaching quality or visual design | Context: `Shared visual design authority` |
| Site behaviour, tabs, filters | `docs/Library App v1.js`, by function name |
| Python tools | [Knowledge Web](Documentation/Knowledge%20Web.md): search for the tool name |
| What a linked file or another repository is for | Context: search for its name |

Open the assigned job's short plan first, then only the relevant section of its linked extended context. No job is assigned by this guide.

## Find things without loading large files

Never read these whole: the three catalogues in `docs/` (76 to 200 KB), `docs/Library App v1.js`, `docs/Exposure Therapy Workshop v1.2.html` (1.1 MB), `README.md`, `Documentation/README.md`, `Documentation/Knowledge Web.md`, or anything in `Documentation/Tool Specifications/`. Search first, then read a line range. Do not list `docs/Feedback/` without a filter: it has more than 4,400 files.

```bash
# Files for a Purple Book question (keep the space after the number)
git -c core.quotepath=false ls-files docs/Feedback | grep 'Purple Book 707 '

# Catalogue record for a question or a person
grep -n -A14 '"file": "Purple Book 707 ' "docs/Feedback Catalogue v1.js"
grep -n -A8 '"file": "People - Jay Haley' "docs/People Catalogue v1.js"

# Functions in the site code
grep -n -E '^(async )?function ' "docs/Library App v1.js" | cut -c1-120
```

A single card SVG is small (about 1 to 2 KB), so read it directly. In a partial clone, use `git show "HEAD:<path>"` for a file that is not on disk.

## Traps

- **Two numbering systems.** Library tabs "Question 1" to "Question 6" are Purple Book 1046, 169, 361, 679, 1051 and 1095, in that order. Ask if "question 4" is unclear.
- **The filename selects the tab.** The app looks for words such as `feedback`, `all-answers`, `etymology`, `knowledge` and `people` in the filename. A rename can move a card to a different tab.
- **Blank is not done.** `Purple Book N - Option A` to `Option D` files are empty frames, hidden from the site on purpose. An authored card has a concept name in its filename. A People card can also be only a template.
- **Browser edits are not saved work.** Only committed files in `docs/` are source.
- **A new SVG needs a catalogue record**, or the site does not show it.

## Feedback card rules in short

- One canonical card for each concept. No duplicates, and no leftover old version after a verified replacement.
- Practices that are always wrong use `docs/Feedback Templates/Stop Sign Template v1.svg`. Not every incorrect option is in this group.
- For paired or combined options ("A and B", IV and DV in either order), reuse the single concept cards side by side. Correctness belongs to the option, not to the concept card.
- Ordinary cards keep the 163 × 204 frame and the title, subtitle and footer style.

## Check and finish

- After a change in `docs/`: run `python3 "docs/Check Library v1.py"` (needs Node.js and a full checkout), then look at the card in the page through a local web server.
- Python tools: use Python 3.12, as the workflows do, and run only the related tests in `Tests/`.
- **Card rollouts (owner's standing instruction):** when the owner asks for cards, do the work, run the checks, commit to `main`, then reply with a short list of what was done.
- Other work: use a branch and inspect the diff. When the user's assigned task explicitly includes committing, pushing, integrating, or merging into the documented authoritative target (`main` for this Drawing Library), that instruction is authorization to complete those Git steps without a second confirmation. Verify checks, branch target, conflicts, and workflow triggers, then merge and report the resulting commit. Ask only when the requested Git operation was not authorized, scope materially changes, a protected action requires distinct authorization, or a genuine safety blocker remains. A request to do a job does not automatically authorize website publication or GitHub-hosted runner minutes; those retain their separate requirements. Do not stop at a PR or handoff when merging is part of the assignment.

## Upkeep

Keep this file under about 8 KB, because every session pays for it. Put job-specific details and queues in each linked job extended-context file, shared details in `CLAUDE Extended Context.md`, and add a line here only if every session needs it.


## Deployment owner

[Shared release and deployment](CLAUDE%20Release.md) owns release preparation, publication and live verification for Jobs 1–6. Implementations close on verified source integration; publication is a separate release gate, with a qualified early-release option. Never consume GitHub-hosted runner minutes without explicit task-specific permission.

## Current six-job navigation (authoritative)

1. [Job 1 — Individual study cards](CLAUDE%20Job%201.md)
2. [Job 2 — Study compositions](CLAUDE%20Job%202.md)
3. [Job 3 — Study Guide integration and accepted-card updates](CLAUDE%20Job%203.md)
4. [Job 4 — Triangle experience](CLAUDE%20Job%204.md)
5. [Job 5 — Interactive visual library](CLAUDE%20Job%205.md)
6. [Job 6 — Dinosaur visual library](CLAUDE%20Job%206.md)

[Shared release and deployment](CLAUDE%20Release.md) is a process, not a numbered job. Each job has an independent implementation completion and may be released alone or batched. Historical numbering and cross-references in preserved extended context are provenance, not current ownership. Job 2's composition details remain in the preserved Job 1 extended context; Job 3's technical details originate in the former Job 2 context; Job 6 anatomy details originate in former Job 5J. No automatic promotion of experimental library artwork into the Study Guide.

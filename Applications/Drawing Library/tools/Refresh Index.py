#!/usr/bin/env python3
"""Refresh browse-only indexes from canonical filenames; no SVGs are changed."""
from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path
import os
import re
from urllib.parse import quote


# Curated pedagogical guidance is owned here so regeneration preserves it.
PEOPLE_GUIDE = "**Finding the right person:** Search this alphabetical list by name, then confirm the intended concept, catalogue entry and actual consuming view before editing. These are source paths, not proof that a card is published, complete or pedagogically approved. Preserve distinct versions until their consumers have been traced."
COMBINED_PEOPLE_GUIDE = "**Selection guide:** These filenames include questions, candidate picks and versioned variants. A higher `v` number is not evidence of approval or current publication. Identify the intended question and catalogue record, inspect the actual SVG and its consuming page, and verify which version is selected before editing or replacing anything. Do not delete alternate versions merely because they have similar names."

ALL_ANSWERS_GUIDE = "\n## Operating Instructions\n\n### Reusable All Answers composition (design target)\n\nThe six indexed SVGs are standalone canonical drawings, not live embedded compositions. The Library has a source-slot reuse mechanism, but these six drawings have not been converted to use it. The [Job 2 extended context](../../../Infrastructure/Visual%20Operations/Claude%20Extended%20Context/CLAUDE%20Job%202%20Extended%20Context.md#operational-source-map) owns the technical implementation and limitations; the [Job 2 plan](../../../Infrastructure/Visual%20Operations/Claude%20Jobs/CLAUDE%20Job%202.md) owns the proposed Q4 and Q5 demonstrations, source reuse, relationships and learning-sequence acceptance. Do not infer completion from the existence of the reuse mechanism.\n"

DOCS = Path(os.environ.get('DRAWING_LIBRARY_DOCS_ROOT', str(Path(__file__).resolve().parents[3] / 'docs'))).resolve()
INDEX = DOCS / 'Artwork Index'

def link(name, target):
    return f"- [{name.replace('[', '&#91;').replace(']', '&#93;')}]({quote(target, safe='/')})\n"

def page(title, rel, files, source):
    out = f"# {title}\n\n[Back to artwork index]({rel})\n\n{len(files)} canonical SVG paths. Links open editing sources, not mirrors.\n\n"
    return out + "".join(link(p.name, source + p.name) for p in files)

def build():
    drawings = sorted((DOCS / "Drawings").glob("*.svg"), key=lambda p:p.name.casefold())
    feedback = sorted((DOCS / "Feedback").glob("*.svg"), key=lambda p:p.name.casefold())
    if not drawings or not feedback:
        raise SystemExit('Complete Drawings/ and Feedback/ checkout required; index unchanged')
    cats = defaultdict(list)
    for p in drawings:
        n = p.name.lower()
        category = ("People" if n.startswith("people - ") else
                    "Combined People" if "combined-people" in n else
                    "All Answers" if "all-answers" in n else
                    "Etymology" if "etymology" in n else "Other")
        cats[category].append(p)
    out = {}
    root = "# Artwork navigation\n\nFind the canonical SVG to edit. These generated indexes link to `Drawings/` and `Feedback/`, never to the byte-identical `Artwork/` mirror. File counts describe paths, not completed teaching cards. To choose between similarly named or versioned SVGs, inspect the catalogue record and actual consuming page; filename order alone does not establish which version is active.\n\n"
    for category in ("People", "All Answers", "Combined People", "Etymology", "Other"):
        files = cats[category]
        if category == "Other":
            theory = [p for p in files if p.name.lower().startswith("knowledge-")]
            rest = [p for p in files if p not in theory]
            out["Other/README.md"] = (
                "# Other artwork\n\n"
                "**For agents entering through this document:** Use this index to locate candidate canonical drawings by filename group. It is not a catalogue of published or completed teaching cards.\n\n"
                "## Ownership and Authority\n\n"
                "The linked indexes identify source drawings under [canonical Drawings](../../Drawings/README.md). The [Drawing Library task router](../../README.md) owns editing and publication guidance; the [artwork index](../README.md) owns category navigation.\n\n"
                "## Navigation\n\n"
                + link(f"Knowledge-prefixed concepts ({len(theory)} paths)", "Knowledge.md")
                + link(f"Remaining drawings ({len(rest)} paths)", "Remaining.md")
                + link("Back to artwork index", "../README.md")
                + "\nThe numbers describe indexed paths, not approval or publication status.\n\n"
                "## Operating Instructions\n\n"
                "Find the candidate by filename, inspect its catalogue record and actual consuming view, then edit the canonical SVG rather than a generated mirror. Classification is filename-based, not catalogue membership. If a source is renamed or added, follow the [index refresh command](../README.md) and its existing check.\n\n"
                "## Verification and Completion\n\n"
                "Confirm the intended catalogue identity, source path and consumer before reporting a drawing updated. A valid index link does not establish that the artwork is live.\n"
            )
            out["Other/Knowledge.md"] = page("Knowledge-prefixed concepts", "README.md", theory, "../../Drawings/")
            out["Other/Remaining.md"] = page("Remaining drawings", "README.md", rest, "../../Drawings/")
        else:
            generated = page(category, "../README.md", files, "../../Drawings/")
            if category in ("People", "Combined People"):
                preface = PEOPLE_GUIDE if category == "People" else COMBINED_PEOPLE_GUIDE
                generated = generated.replace("Links open editing sources, not mirrors.\n\n", "Links open editing sources, not mirrors.\n\n" + preface + "\n\n", 1)
            if category == "All Answers":
                generated += ALL_ANSWERS_GUIDE
            out[f"{category}/README.md"] = generated
        root += link(f"{category} ({len(files)})", f"{category}/README.md")
    groups = defaultdict(list)
    def number(p):
        m = re.match(r"Purple Book (\d+) ", p.name)
        return int(m.group(1)) if m else None
    for p in feedback:
        n = number(p)
        start = ((n-1)//50)*50+1 if n is not None and n > 0 else None
        groups[start].append(p)
    root += link(f"Feedback by Purple Book question ({len(feedback)})", "Feedback/README.md")
    root += '\nRefresh after adding, removing or renaming artwork: `python3 "docs/Artwork Index/Refresh Index.py" --write`. Verify with `--check`. See the [folder guide](../Organized%20Folders%20v1.md).\n'
    out["README.md"] = root
    menu = "# Feedback by Purple Book question\n\n[Back to artwork index](../README.md)\n\nSelect a numeric range. These are original Purple Book numbers, not the Study Guide display order. Option A-D filenames are scaffolds, not completed teaching cards; other filenames still require catalogue and artwork review.\n\n"
    for start in sorted(groups, key=lambda n: (n is None, n or 0)):
        files = sorted(groups[start], key=lambda p: (number(p) or 0, p.name.casefold()))
        title = f"Questions {start}–{start+49}" if start is not None else "Unnumbered feedback"
        fname = f"Questions {start:04d}-{start+49:04d}.md" if start is not None else "Unnumbered.md"
        menu += link(f"{title} ({len(files)} paths)", fname)
        out["Feedback/"+fname] = page(title, "README.md", files, "../../Feedback/")
    menu += "\nAll original public SVG addresses remain unchanged.\n"
    out["Feedback/README.md"] = menu
    # These seven entry pages carry curated navigation. Generate it so that
    # refreshing filename indexes preserves the current documentation.
    for path in ("README.md", "Feedback/README.md",
                 "Combined People/README.md", "Etymology/README.md"):
        title, body = out[path].split("\n\n", 1)
        out[path] = title + "\n\n**For agents entering through this document:**\n\n## Navigation\n\n" + body
    for path in ("All Answers/README.md", "People/README.md"):
        title, body = out[path].split("\n\n", 1)
        out[path] = title + "\n\n**For agents entering through this document:**\n\n" + body
    people = cats["People"]
    groups_by_initial = {}
    for person in people:
        initial = person.name.removeprefix("People - ")[:1].upper() or "#"
        groups_by_initial.setdefault(initial, []).append(person)
    letters = " · ".join(f"[{initial}](#{initial.lower()})" for initial in groups_by_initial)
    nav = f"**Alphabetical navigation:** {letters}. Use the headings to jump to a surname or first-name initial; this index remains filename-based, not a catalogue of concepts.\n\n"
    text = out["People/README.md"].replace(PEOPLE_GUIDE, nav + PEOPLE_GUIDE, 1)
    text = text.replace(PEOPLE_GUIDE + "\n\n", PEOPLE_GUIDE + "\n\n\n## Navigation\n\n", 1)
    for initial, members in groups_by_initial.items():
        first = link(members[0].name, "../../Drawings/" + members[0].name)
        text = text.replace(first, f"### {initial}\n\n" + first, 1)
        if initial != next(iter(groups_by_initial)):
            text = text.replace(f"\n### {initial}\n", f"\n\n### {initial}\n", 1)
    out["People/README.md"] = text
    return out

def main():
    parser = ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = build()
    stale = []
    for rel, text in expected.items():
        path = INDEX / rel
        if not path.is_file() or path.read_bytes() != text.encode("utf-8"):
            stale.append(rel)
            if args.write:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(text.encode("utf-8"))
    # Only flag obsolete generated range pages; never delete unknown user files.
    extra = [p.relative_to(INDEX).as_posix() for p in (INDEX/"Feedback").glob("Questions *.md") if p.relative_to(INDEX).as_posix() not in expected]
    for rel in stale: print("Updated:" if args.write else "Stale:", rel)
    for rel in extra: print("Obsolete range (review):", rel)
    print(f"Index pages: {len(expected)}; stale: {len(stale)}; obsolete ranges: {len(extra)}")
    return int(bool(extra or (stale and args.check)))

if __name__ == "__main__":
    raise SystemExit(main())

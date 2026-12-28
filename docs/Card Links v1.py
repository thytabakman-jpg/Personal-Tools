#!/usr/bin/env python3
"""Find where a card is used, rename it, or replace it without breaking a link.

  python3 "docs/Card Links v1.py" uses    "Feedback/Card.svg"
  python3 "docs/Card Links v1.py" rename  "Feedback/Old name.svg" "Feedback/New name.svg"
  python3 "docs/Card Links v1.py" replace "Feedback/Old card.svg" "Feedback/Other card.svg"

The path of a card is its permanent address: composed drawings and the Study Guide link to it.
So an old path is never left empty. After a rename or a replacement, the old file is a small
forwarding drawing that shows the current card. Forwarding files are not in a catalogue.
"""
import html
import json
import pathlib
import re
import sys
import subprocess
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent
CATALOGUES = ('Library Catalogue v1.js', 'People Catalogue v1.js', 'Feedback Catalogue v1.js')
TAB_WORDS = ('feedback', 'all-answers', 'etymology', '2-term', 'knowledge', 'people', 'triangle')


def stop(message):
    raise SystemExit(f'Not changed: {message}')


def check(source):
    if not re.fullmatch(r'(Drawings|Feedback)/[^\\/?#%\x00-\x1f]+\.svg', source):
        stop(f'use a path such as Feedback/Card.svg, not {source}')


def record(source):
    """Return the catalogue, its text and the start and end of the record of a card."""
    for name in CATALOGUES:
        text = (ROOT / name).read_text(encoding='utf-8')
        for found in re.finditer(r'"sourceUrl":\s*("(?:[^"\\]|\\.)*")', text):
            if urllib.parse.unquote(json.loads(found[1]).split('?')[0]) == source:
                start = text.rindex('{', 0, found.start())
                item, length = json.JSONDecoder().raw_decode(text[start:])
                return name, text, start, start + length, item
    return None


def slot(source):
    return f'data-source="{html.escape(source)}"'


def users(source):
    """Return the drawings with a live slot for this card."""
    found = []
    for path in sorted(ROOT.rglob('*.svg')):
        text = path.read_text(encoding='utf-8')
        if 'data-source=' in text and source in map(html.unescape, re.findall(r'\sdata-source="([^"]*)"', text)):
            found.append(path)
    return found


def forward(source, svg):
    """Return a drawing that shows only the current card at another path."""
    root = re.search(r'<svg\b[^>]*>', svg)[0]
    box = re.search(r'\sviewBox="([^"]+)"', root)
    if not box:
        stop('the card has no viewBox')
    x, y, width, height = box[1].replace(',', ' ').split()
    label = re.search(r'\saria-label="([^"]*)"', root) or re.search(r'<title\b[^>]*>([^<]*)', svg)
    name = html.escape(html.unescape(label[1])) if label else html.escape(pathlib.Path(source).stem)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box[1]}" role="img" aria-label="{name}" data-moved="true">\n'
            f'  <svg id="card" {slot(source)} x="{x}" y="{y}" width="{width}" height="{height}"/>\n</svg>\n')


def move(old, new, replace):
    check(old), check(new)
    if old == new:
        stop('the two paths are the same')
    entry, target = record(old), record(new)
    if not entry:
        stop(f'{old} is not in a catalogue')
    svg = (ROOT / old).read_text(encoding='utf-8')
    if 'data-source=' in svg:
        stop(f'{old} is a composed drawing; a forwarding file cannot contain it')
    if replace:
        if not target:
            stop(f'{new} is not in a catalogue')
        current = (ROOT / new).read_text(encoding='utf-8')
        if 'data-source=' in current:
            stop(f'{new} is a composed drawing; a forwarding file cannot contain it')
    else:
        if (ROOT / new).exists():
            stop(f'{new} exists')
        kinds = [[word in path.lower() for word in TAB_WORDS] for path in (old, new)]
        if kinds[0] != kinds[1] or old.split('/')[0] != new.split('/')[0]:
            stop('the new name would move the card to a different tab')
        current = svg
    used = users(old)

    name, text, start, end, item = entry
    old_file, new_file = item['file'], target[4]['file'] if replace else pathlib.Path(new).name
    if replace:
        # Remove the record, and its [position, record] pair when it has one.
        pair = re.search(r'\[\s*\d+,\s*$', text[:start])
        if pair:
            start, end = pair.start(), end + re.match(r'\s*\]', text[end:]).end()
        comma = re.match(r'\s*,', text[end:])
        if comma:
            end += comma.end()
            start -= len(text[:start]) - len(text[:start].rstrip())
        else:
            start = len(text[:start].rstrip().rstrip(','))
        text = text[:start] + text[end:]
    else:
        body = text[start:end]
        address = re.search(r'"sourceUrl":\s*("(?:[^"\\]|\\.)*")', body)[1]
        version = json.loads(address).partition('?')
        body = body.replace(address, json.dumps(urllib.parse.quote(new, safe="/'(),&!") + version[1] + version[2], ensure_ascii=False))
        if old_file == pathlib.Path(old).name:
            body = body.replace(f'"file": {json.dumps(old_file, ensure_ascii=False)}', f'"file": {json.dumps(new_file, ensure_ascii=False)}')
        else:
            new_file = old_file
        text = text[:start] + body + text[end:]

    app_path = ROOT / 'Library App v1.js'
    app = app_path.read_text(encoding='utf-8')
    if new_file != old_file:
        # Keep each reader's saved status and edits when the name changes.
        quoted_old, quoted_new = (json.dumps(value, ensure_ascii=False) for value in (old_file, new_file))
        app = app.replace(quoted_old, quoted_new)
        if not replace:
            app = app.replace(f"'{old_file}'", f"'{new_file}'")
        marker = 'function loadRenamedStorage('
        if app.count(marker) != 1:
            stop('the rename list in Library App v1.js was not found')
        app = app.replace(marker, f'ID_RENAMES[{quoted_old}]={quoted_new};\n{marker}')

    if not replace:
        (ROOT / new).write_text(svg, encoding='utf-8')
    for path in used:
        content = path.read_text(encoding='utf-8')
        path.write_text(content.replace(slot(old), slot(new)), encoding='utf-8')
    (ROOT / old).write_text(forward(new, current), encoding='utf-8')
    (ROOT / name).write_text(text, encoding='utf-8')
    app_path.write_text(app, encoding='utf-8')
    # Keep organized copies in lockstep with canonical edits and forwarding SVGs.
    for command in (('Sync Library v1.py', '--write'), ('Sync Artwork v1.py', '--write')):
        subprocess.run([sys.executable, str(ROOT / command[0]), command[1]], check=True)
    print(f'{old} now shows {new}. Updated {len(used)} drawings that use it.')
    print('Next: run "docs/Check Library v1.py", then look at the card in the library page.')


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == 'uses':
        check(args[1])
        entry = record(args[1])
        print(f'In {entry[0]}.' if entry else 'Not in a catalogue.')
        for path in users(args[1]):
            print(path.relative_to(ROOT).as_posix())
    elif len(args) == 3 and args[0] in ('rename', 'replace'):
        move(args[1], args[2], args[0] == 'replace')
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Copy canonical cards into the source slots of composed SVGs.

A slot in a composition is a nested <svg> that names its source, relative to docs/:

  <svg data-source="Feedback/Purple Book 679 - Norm Sample - Feedback.svg" x="0" y="0" width="180" height="190"/>

Optional slot attributes:
  id          stable name of the slot; also the prefix for the IDs copied into it
  data-view   part of the source to show, as a viewBox ("0 0 360 245")
  data-label  accessible name to use instead of the source title

Run without arguments to refresh every composition, or with --check to only report
the compositions that do not match their sources. Everything outside the slots is
left as it is. Do not edit inside a slot: edit the source card and run this again.
"""
import hashlib
import html
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
END = '<!-- end source -->'
SLOT = re.compile(r'<svg\b(?=[^>]*\sdata-source=)([^>]*?)(?:/>|>.*?</svg>' + re.escape(END) + ')', re.S)
ATTRIBUTE = re.compile(r'([\w:.-]+)\s*=\s*("[^"]*"|\'[^\']*\')')
AUTHORED = ('id', 'data-source', 'data-view', 'data-label', 'x', 'y', 'width', 'height')
NOT_COPIED = {'xmlns', 'id', 'x', 'y', 'width', 'height', 'data-component'}


class ComposeError(Exception):
    pass


def attributes(text):
    return {name: html.unescape(value[1:-1]) for name, value in ATTRIBUTE.findall(text)}


def prefix_ids(text, prefix):
    """Make every ID, and every reference to it, unique to one slot."""
    ids = set(re.findall(r'\sid="([^"]+)"', text))
    text = re.sub(r'(\sid=")([^"]+)"', lambda m: f'{m[1]}{prefix}{m[2]}"', text)
    text = re.sub(r'(url\(#|href="#)([^)"]+)', lambda m: m[1] + (prefix if m[2] in ids else '') + m[2], text)
    return re.sub(
        r'(\saria-(?:labelledby|describedby)=")([^"]+)"',
        lambda m: m[1] + ' '.join(prefix + i if i in ids else i for i in m[2].split()) + '"', text)


def fill_slot(slot_text, number):
    slot = attributes(slot_text)
    name = slot['data-source']
    path = (ROOT / name).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ComposeError(f'source not found: {name}')
    missing = [key for key in ('x', 'y', 'width', 'height') if key not in slot]
    if missing:
        raise ComposeError(f'slot for {name} needs {", ".join(missing)}')
    raw = path.read_bytes()
    source = raw.decode('utf-8')
    if 'data-source=' in source:
        raise ComposeError(f'source is itself a composition: {name}')
    if re.search(r'<(?:style|script|foreignObject)\b', source):
        raise ComposeError(f'source has style, script or foreignObject, which would affect the whole drawing: {name}')
    prefix = slot.get('id', f'source-{number}') + '--'
    match = re.search(r'<svg\b([^>]*)>(.*)</svg>', prefix_ids(source, prefix), re.S)
    if not match:
        raise ComposeError(f'source has no SVG content: {name}')

    result = {key: slot[key] for key in AUTHORED if key in slot}
    # Git blob ID: "git log --find-object=<id>" finds the commit with this revision.
    result['data-source-revision'] = hashlib.sha1(b'blob %d\0' % len(raw) + raw).hexdigest()[:12]
    result.update((k, v) for k, v in attributes(match[1]).items() if k not in NOT_COPIED)
    if 'data-view' in slot:
        result['viewBox'] = slot['data-view']
    if 'data-label' in slot:
        result.pop('aria-labelledby', None)
        result['aria-label'] = slot['data-label']
    opening = ' '.join(f'{key}="{html.escape(value)}"' for key, value in result.items())
    return f'<svg {opening}>{match[2]}</svg>{END}'


def compose(text):
    numbers = iter(range(1, 10_000))
    text = SLOT.sub(lambda m: fill_slot(m[1], next(numbers)), text)
    ids = [node.get('id') for node in ET.fromstring(text).iter() if node.get('id')]
    repeated = sorted({i for i in ids if ids.count(i) > 1})
    if repeated:
        raise ComposeError(f'repeated IDs: {", ".join(repeated[:5])}')
    return text


def refresh(check=False):
    """Return (compositions found, names that were out of date, errors)."""
    found, stale, errors = 0, [], []
    for path in sorted(ROOT.rglob('*.svg')):
        with path.open(encoding='utf-8', newline='') as handle:
            old = handle.read()
        if 'data-source=' not in old:
            continue
        found += 1
        name = str(path.relative_to(ROOT))
        try:
            new = compose(old)
        except (ComposeError, ET.ParseError) as error:
            errors.append(f'{name}: {error}')
            continue
        if new != old:
            stale.append(name)
            if not check:
                with path.open('w', encoding='utf-8', newline='') as handle:
                    handle.write(new)
    return found, stale, errors


def main():
    check = '--check' in sys.argv[1:]
    found, stale, errors = refresh(check)
    print(f'{found} compositions, {len(stale)} {"out of date" if check else "updated"}.')
    for line in stale + errors:
        print(line)
    return 1 if errors or (check and stale) else 0


if __name__ == '__main__':
    raise SystemExit(main())

#!/usr/bin/env python3
"""Check catalogue references and SVG syntax from a complete repository checkout."""
import json
import pathlib
import os
import subprocess
import urllib.parse
import xml.etree.ElementTree as ET

root = pathlib.Path(os.environ.get('DRAWING_LIBRARY_DOCS_ROOT', str(pathlib.Path(__file__).resolve().parents[3] / 'docs'))).resolve()
catalogue_root = root if (root / 'Library Catalogue v1.js').exists() else root.parent / 'Applications' / 'Drawing Library' / 'catalogues'
catalogues = [catalogue_root / name for name in ('Library Catalogue v1.js', 'People Catalogue v1.js', 'Feedback Catalogue v1.js')]
code = "const fs=require('fs'),vm=require('vm');const c=vm.createContext({});for(const p of process.argv.slice(1))vm.runInContext(fs.readFileSync(p,'utf8'),c);vm.runInContext('globalThis.records=[...LIBRARY_OTHER_DRAWINGS,...LIBRARY_PEOPLE_DRAWINGS,...LIBRARY_FEEDBACK_DRAWINGS].sort((a,b)=>a[0]-b[0]).map(x=>x[1]).concat(LIBRARY_FEEDBACK)',c);console.log(JSON.stringify(c.records));"
records = json.loads(subprocess.check_output(['node', '-e', code, *map(str, catalogues)], text=True))
errors = []
paths = set()
seen = set()
for item in records:
    identifier = item.get('file')
    if identifier in seen:
        errors.append(f'Duplicate catalogue entry: {identifier}')
    seen.add(identifier)
    url = item.get('sourceUrl')
    if not url:
        continue
    name = urllib.parse.unquote(urllib.parse.urlsplit(url).path)
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        errors.append(f'Outside library: {name}')
    elif not path.is_file():
        errors.append(f'Missing: {name}')
    else:
        paths.add(path)
for path in sorted(paths):
    try:
        tree = ET.parse(path)
        if tree.getroot().tag != '{http://www.w3.org/2000/svg}svg':
            errors.append(f'Not an SVG root: {path.relative_to(root)}')
    except ET.ParseError as exc:
        errors.append(f'Invalid SVG {path.relative_to(root)}: {exc}')
sources = {urllib.parse.unquote(item['sourceUrl']) for item in records if item.get('sourceUrl')}
compositions = 0
for path in sorted(root.rglob('*.svg')):
    text = path.read_text(encoding='utf-8')
    if 'data-source=' not in text:
        continue
    compositions += 1
    try:
        slots = [node for node in ET.fromstring(text).iter() if node.get('data-source')]
    except ET.ParseError as exc:
        errors.append(f'Invalid SVG {path.relative_to(root)}: {exc}')
        continue
    for slot in slots:
        name = slot.get('data-source')
        if name not in sources:
            errors.append(f'{path.relative_to(root)}: slot source is not in a catalogue: {name}')
        elif 'data-source=' in (root / name).read_text(encoding='utf-8'):
            errors.append(f'{path.relative_to(root)}: slot source is itself a composed drawing: {name}')
        if any(slot.get(key) is None for key in ('x', 'y', 'width', 'height')):
            errors.append(f'{path.relative_to(root)}: slot needs x, y, width and height: {name}')
print(f'Checked {len(records)} catalogue entries and {len(paths)} distinct SVG files.')
print(f'Checked {compositions} composed drawings.')
for error in errors:
    print(error)
if errors:
    raise SystemExit(1)
print('All checked references and SVG files passed.')

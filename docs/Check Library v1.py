#!/usr/bin/env python3
"""Check catalogue references and SVG syntax from a complete repository checkout."""
import json
import pathlib
import subprocess
import urllib.parse
import xml.etree.ElementTree as ET

root = pathlib.Path(__file__).resolve().parent
catalogues = [root / name for name in ('Library Catalogue v1.js', 'People Catalogue v1.js', 'Feedback Catalogue v1.js')]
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
print(f'Checked {len(records)} catalogue entries and {len(paths)} distinct SVG files.')
for error in errors:
    print(error)
if errors:
    raise SystemExit(1)
print('All checked references and SVG files passed.')

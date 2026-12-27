#!/usr/bin/env python3
"""Print Purple Book questions from the private ICC-System repository.

question.py 811 707 --cache DIR      print questions by number
question.py --person Plato --cache DIR   print questions that name a person
The cache must be outside this public repository.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

BASE = 'repos/thytabakman-jpg/ICC-System/contents/Projects/Study%20Guide/Resources/purple-book/data/'
REF = '?ref=study-guide-source-recovery'
REPO = pathlib.Path(__file__).resolve().parents[4]


def load(name, cache):
    path = cache / name
    if not path.is_file():
        result = subprocess.run(['gh', 'api', '-H', 'Accept: application/vnd.github.raw', BASE + name + REF],
                                capture_output=True)
        if result.returncode:
            sys.exit(f'Cannot read {name} from ICC-System: {result.stderr.decode().strip()}')
        path.write_bytes(result.stdout)
    return json.loads(path.read_text(encoding='utf-8'))


def resolve(value, shared):
    """Replace {"$s": n} with shared text n."""
    if isinstance(value, dict):
        if set(value) == {'$s'}:
            return resolve(shared[value['$s']], shared)
        return {key: resolve(item, shared) for key, item in value.items()}
    if isinstance(value, list):
        return [resolve(item, shared) for item in value]
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('numbers', nargs='*', type=int)
    parser.add_argument('--person')
    parser.add_argument('--cache', required=True, type=pathlib.Path)
    args = parser.parse_args()
    if not args.numbers and not args.person:
        parser.error('give a question number or --person')
    cache = args.cache.resolve()
    if cache.is_relative_to(REPO):
        parser.error('the cache must be outside the repository')
    cache.mkdir(parents=True, exist_ok=True)
    questions = resolve(load('book.json', cache)['questions'], load('sharedText.json', cache))
    missing = set(args.numbers) - {q['id'] for q in questions}
    if missing:
        sys.exit(f'No such question: {sorted(missing)}')
    name = re.compile(rf'\b{re.escape(args.person)}', re.I) if args.person else None
    found = [q for q in questions if q['id'] in args.numbers
             or name and name.search(' '.join([q['stem'], *q['choices'], q['sourceNote'] or '']))]
    for q in found:
        print(f"## Purple Book {q['id']}\n{q['stem']}")
        for index, choice in enumerate(q['choices']):
            print(f"  {'ABCDEFGH'[index]} (index {index}){' [KEYED ANSWER]' if index == q['key'] else ''}: {choice}")
        print(f"Book note: {q['sourceNote']}\n")
    if not found:
        print(f'No question names {args.person}.')


if __name__ == '__main__':
    main()

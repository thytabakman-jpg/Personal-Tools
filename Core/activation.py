"""Verified portable startup and operation inventory; not semantic qualification."""
import argparse
import hashlib
import importlib
import inspect
import json
from pathlib import Path, PurePosixPath
import re
import sys


def verify_release(root, *, expected_commit=None, expected_manifest_sha256=None):
    root = Path(root).resolve()
    manifest = root / 'manifest.json'
    if not manifest.is_file():
        manifest = root / 'source-map.json'
    if manifest.is_symlink():
        raise ValueError('SYMLINK_MANIFEST')
    raw = manifest.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if expected_manifest_sha256 is not None and digest != expected_manifest_sha256:
        raise ValueError('MANIFEST_DIGEST_MISMATCH')
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('DUPLICATE_MANIFEST_KEY')
            result[key] = value
        return result
    data = json.loads(raw, object_pairs_hook=unique)
    commit = data['source_commit']
    if not isinstance(commit, str) or not re.fullmatch('[0-9a-f]{40}', commit):
        raise ValueError('INVALID_SOURCE_COMMIT')
    if expected_commit is not None and commit != expected_commit:
        raise ValueError('SOURCE_COMMIT_MISMATCH')
    python_files = data['python_files_git_blob_sha1']
    support = data.get('support_files_git_blob_sha1', {})
    if not isinstance(python_files, dict) or not python_files or not isinstance(support, dict) or set(python_files) & set(support):
        raise ValueError('INVALID_FILE_INVENTORY')
    declared = {**python_files, **support}
    if 'generated_readme_sha256' in data:
        if 'README.md' in declared:
            raise ValueError('AMBIGUOUS_README_IDENTITY')
        declared['README.md'] = data['generated_readme_sha256']
    for name, expected in declared.items():
        rel = PurePosixPath(name)
        if not name or rel.is_absolute() or rel.as_posix() != name or '..' in rel.parts or '\\' in name:
            raise ValueError('INVALID_RELEASE_PATH:' + name)
        p = root / name
        if any((root.joinpath(*rel.parts[:i])).is_symlink() for i in range(1, len(rel.parts)+1)) or not p.is_file():
            raise ValueError('MISSING_OR_SYMLINK_RELEASE_FILE:' + name)
        content = p.read_bytes()
        actual = (hashlib.sha256(content).hexdigest() if name == 'README.md' and 'generated_readme_sha256' in data
                  else hashlib.sha1(b'blob ' + str(len(content)).encode() + b'\0' + content).hexdigest())
        if actual != expected:
            raise ValueError('RELEASE_FILE_DIGEST_MISMATCH:' + name)
    # No undeclared executable modules, caches, or symlinked package directories.
    actual_python = set()
    for folder in ('Core', 'Tools', 'ICC', 'Tests'):
        for p in (root / folder).rglob('*'):
            if p.is_symlink() or p.suffix in ('.pyc', '.pyo', '.so', '.pyd'):
                raise ValueError('UNADMITTED_EXECUTABLE_OR_LINK:' + str(p.relative_to(root)))
            if p.is_file() and p.suffix == '.py':
                actual_python.add(p.relative_to(root).as_posix())
    if actual_python != set(python_files):
        raise ValueError('EXECUTABLE_INVENTORY_MISMATCH')
    return {'status':'VERIFIED_RELATIVE', 'source_commit':commit, 'manifest_sha256':digest,
            'manifest':manifest.name, 'verified_files':len(declared), 'python_files':sorted(python_files),
            'external_commit_checked':expected_commit is not None,
            'external_manifest_digest_checked':expected_manifest_sha256 is not None}


def discover_operations(root, receipt):
    """Call only in a fresh isolated Python process after trusted-source verification."""
    root = Path(root).resolve()
    if any(n == 'Tools' or n == 'ICC' or n == 'Core' or n.startswith(('Tools.', 'ICC.', 'Core.')) for n in sys.modules):
        raise ValueError('FRESH_PROCESS_REQUIRED')
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root))
    operations = {}
    try:
        for path in receipt['python_files']:
            if not path.startswith(('Tools/', 'ICC/')) or not path.endswith('.py'):
                continue
            module_name = path[:-3].replace('/', '.')
            m = importlib.import_module(module_name)
            if Path(m.__file__).resolve() != root / path:
                raise ValueError('IMPORTED_WRONG_SOURCE:' + module_name)
            operations[module_name] = sorted(n for n, value in vars(m).items()
                if not n.startswith('_') and inspect.isfunction(value) and value.__module__ == module_name)
    finally:
        sys.path.pop(0)
    return operations


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--expected-commit')
    parser.add_argument('--expected-manifest-sha256')
    parser.add_argument('--verify-only', action='store_true')
    a = parser.parse_args(argv)
    try:
        receipt = verify_release(a.root, expected_commit=a.expected_commit, expected_manifest_sha256=a.expected_manifest_sha256)
        if not a.verify_only:
            if not sys.flags.isolated:
                raise ValueError('USE_PYTHON_ISOLATED_MODE')
            receipt['operations'] = discover_operations(a.root, receipt)
        receipt['fresh_chat'] = 'OPEN'
        receipt['semantic_qualification'] = 'OPEN'
        receipt['user_intent_routes'] = {
            'Goal': 'Tools.goal.recover_goal_task',
            'Plan': 'Tools.plan.run_plan_grounded',
            'Verify': 'Tools.verify.verify_grounded',
            'ICC': 'ICC.icc.run_grounded',
            'host_binding': 'OPEN_UNTIL_ACTUAL_DISPATCH'}
        print(json.dumps(receipt, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        print(json.dumps({'status':'BLOCKED','reason':str(exc)}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())

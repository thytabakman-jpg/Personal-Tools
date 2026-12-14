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
    if not isinstance(python_files, dict) or not python_files or not isinstance(support, dict):
        raise ValueError('INVALID_FILE_INVENTORY')
    # The two file inventories must have disjoint path domains.
    if not set(python_files).isdisjoint(support):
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
    for folder in ('Core', 'Tools', 'ICC', 'Tests', 'Benchmarks'):
        for p in (root / folder).rglob('*'):
            if p.is_symlink() or p.suffix in ('.pyc', '.pyo', '.so', '.pyd'):
                raise ValueError('UNADMITTED_EXECUTABLE_OR_LINK:' + str(p.relative_to(root)))
            if p.is_file() and p.suffix == '.py':
                actual_python.add(p.relative_to(root).as_posix())
    if actual_python != set(python_files):
        raise ValueError('EXECUTABLE_INVENTORY_MISMATCH')
    return {'status':'VERIFIED_RELATIVE', 'source_commit':commit, 'manifest_sha256':digest,
            'manifest':manifest.name, 'verified_files':len(declared), 'python_files':sorted(python_files),
            'support_files':sorted(support), 'external_commit_checked':expected_commit is not None,
            'external_manifest_digest_checked':expected_manifest_sha256 is not None}


def discover_operations(root, receipt, *, modules=None):
    """Call only in a fresh isolated Python process after trusted-source verification."""
    root = Path(root).resolve()
    if any(n == 'Tools' or n == 'ICC' or n == 'Core' or n.startswith(('Tools.', 'ICC.', 'Core.')) for n in sys.modules):
        raise ValueError('FRESH_PROCESS_REQUIRED')
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root))
    operations = {}
    try:
        admitted = {p[:-3].replace('/', '.') for p in receipt['python_files']
                    if p.startswith(('Tools/', 'ICC/')) and p.endswith('.py')}
        selected = admitted if modules is None else set(modules)
        if not selected <= admitted:
            raise ValueError('MODULE_OUTSIDE_VERIFIED_INVENTORY')
        for path in receipt['python_files']:
            if not path.startswith(('Tools/', 'ICC/')) or not path.endswith('.py'):
                continue
            module_name = path[:-3].replace('/', '.')
            if module_name not in selected:
                continue
            m = importlib.import_module(module_name)
            if Path(m.__file__).resolve() != root / path:
                raise ValueError('IMPORTED_WRONG_SOURCE:' + module_name)
            operations[module_name] = sorted(n for n, value in vars(m).items()
                if not n.startswith('_') and inspect.isfunction(value) and value.__module__ == module_name)
    finally:
        sys.path.pop(0)
    return operations


def describe_operations(root, receipt, operations):
    """Optional source-relative orientation for already discovered operations.

    No callable is executed to obtain its description. Missing declarations
    or documentation remain explicit; signature text is not semantic proof.
    """
    import ast
    root = Path(root).resolve()
    admitted = {p[:-3].replace('/', '.'):p for p in receipt['python_files']
                if p.startswith(('Tools/', 'ICC/')) and p.endswith('.py')}
    if not isinstance(operations, dict) or set(operations) - set(admitted):
        raise ValueError('OPERATION_DESCRIPTION_OUTSIDE_VERIFIED_INVENTORY')
    result = {}
    for module, names in operations.items():
        if not isinstance(names, (list, tuple)) or any(not isinstance(n, str) or not n for n in names):
            raise ValueError('INVALID_OPERATION_DESCRIPTION_INVENTORY')
        path = admitted[module]
        tree = ast.parse((root / path).read_text(encoding='utf-8'), filename=path)
        declarations = {}
        for node in tree.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                declarations[node.name] = node
        def excerpt(node):
            doc = ast.get_docstring(node)
            if not doc:
                return None
            return doc.splitlines()[0].strip() or None
        rows = []
        for name in names:
            node = declarations.get(name)
            if node is None:
                rows.append({'name':name,'source_status':'OPEN','signature':None,
                             'summary':None,'source_line':None})
                continue
            signature = name + '(' + ast.unparse(node.args) + ')'
            if node.returns is not None:
                signature += ' -> ' + ast.unparse(node.returns)
            rows.append({'name':name,'source_status':'DECLARED_SOURCE',
                         'signature':signature,'summary':excerpt(node),
                         'source_line':node.lineno,
                         'async':isinstance(node,ast.AsyncFunctionDef)})
        result[module] = {'path':path,'module_summary':excerpt(tree),'operations':rows}
    return {'status':'SOURCE_RELATIVE','modules':result,
            'limitation':'Source declarations only; no automatic task fit, semantic qualification, or fresh-chat dispatch.'}


def learning_index(root, support_files, operations):
    """Expose practical orientation from verified specification files.

    The caller supplies the admitted support inventory and discovered operations.
    This is read-only source navigation, not task-fit inference or semantic proof.
    """
    root = Path(root).resolve()
    def normalize(name):
        return re.sub(r'[^a-z0-9]', '', name.casefold())
    specs = {}
    for path in support_files:
        if path == 'ICC/ICC Specification.md':
            key = 'icc'
        elif path.startswith('Documentation/Tool Specifications/') and path.endswith(' Specification.md'):
            key = normalize(PurePosixPath(path).name[:-len(' Specification.md')])
        else:
            continue
        specs.setdefault(key, []).append(path)
    rows = {}
    for module, names in sorted(operations.items()):
        key = normalize(module.rsplit('.', 1)[-1])
        paths = specs.get(key, [])
        if len(paths) != 1:
            rows[module] = {'status':'OPEN','reason':'MISSING_OR_AMBIGUOUS_SPECIFICATION',
                            'paths':paths,'operations':tuple(names)}
            continue
        path = paths[0]
        p = root / path
        if not p.resolve().is_relative_to(root) or not p.is_file():
            rows[module] = {'status':'OPEN','reason':'SPECIFICATION_UNAVAILABLE','path':path}
            continue
        source = p.read_text(encoding='utf-8')
        heading = re.search(r'^## (Practical orientation|Start here)[ \t]*$', source, re.M)
        if heading is None:
            rows[module] = {'status':'OPEN','reason':'ORIENTATION_SECTION_MISSING','path':path}
            continue
        tail = source[heading.end():]
        end = re.search(r'^##[ \t]+', tail, re.M)
        excerpt = tail[:end.start()].strip() if end else tail.strip()
        refs = tuple(dict.fromkeys(re.findall(
            r'\x60'+re.escape(module)+r'\.([A-Za-z_]\w*)\x60',excerpt)))
        missing = tuple(n for n in refs if n not in names)
        status = 'SOURCE_RELATIVE' if excerpt and not missing else 'OPEN'
        rows[module] = {'status':status,'path':path,'heading':heading[1],
                        'orientation':excerpt,'referenced_operations':refs,
                        'unresolved_operations':missing,'operations':tuple(names)}
    return {'status':'SOURCE_RELATIVE' if rows and all(r['status']=='SOURCE_RELATIVE' for r in rows.values()) else 'OPEN',
            'modules':rows,'limitation':'Source orientation only; actual learning, semantic fit and host activation remain open.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--expected-commit')
    parser.add_argument('--expected-manifest-sha256')
    parser.add_argument('--verify-only', action='store_true')
    parser.add_argument('--describe', action='store_true', help='include optional source-relative operation descriptions')
    parser.add_argument('--learn', action='store_true', help='include practical orientation from admitted specifications')
    parser.add_argument('--module', action='append', help='discover only the named verified tool module; repeat as needed')
    parser.add_argument('--compact', action='store_true', help='omit full file inventories from model-facing output')
    a = parser.parse_args(argv)
    if a.verify_only and (a.module or a.describe or a.learn):
        parser.error('--verify-only cannot be combined with discovery options')
    try:
        receipt = verify_release(a.root, expected_commit=a.expected_commit, expected_manifest_sha256=a.expected_manifest_sha256)
        if not a.verify_only:
            if not sys.flags.isolated:
                raise ValueError('USE_PYTHON_ISOLATED_MODE')
            receipt['operations'] = discover_operations(a.root, receipt, modules=a.module)
            if a.describe:
                receipt['operation_details'] = describe_operations(a.root, receipt, receipt['operations'])
            if a.learn:
                receipt['learning_index'] = learning_index(a.root, receipt['support_files'], receipt['operations'])
        receipt['fresh_chat'] = 'OPEN'
        receipt['semantic_qualification'] = 'OPEN'
        receipt['user_intent_routes'] = {
            'Goal': 'Tools.goal.recover_goal_task',
            'Plan': 'Tools.plan.run_plan_grounded',
            'Verify': 'Tools.verify.verify_grounded',
            'ICC': 'ICC.icc.run_grounded',
            'continuation': 'Recover project state and prior decisions through Goal context_provider before review; use grounded Plan dispositions and existing_route_options before escalation.',
            'bounded_file_review': 'Goal: use existing context_provider to recover the file role, governing outcome, actual consumers and necessary constraints before reviewing the target; Architect: pass the same context in FileReviewContext on the existing contract. Treat support work as instrumental; compare keep/simplify/remove before strengthening; no new gates without demonstrated necessity. Do not expand mutation scope.',
            'finding_policy': 'Grounded ICC defaults to outcome verification; optional recommendations do not block completion. Use finding_policy=audit only for explicit exhaustive finding accountability. Preserve full receipts and inspect material evidence; do not expand the task.',
            'host_binding': 'OPEN_UNTIL_ACTUAL_DISPATCH'}
        if a.compact:
            receipt['python_file_count'] = len(receipt.pop('python_files'))
            receipt['support_file_count'] = len(receipt.pop('support_files'))
        print(json.dumps(receipt, indent=None if a.compact else 2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        print(json.dumps({'status':'BLOCKED','reason':str(exc)}))
        return 1


if __name__ == '__main__':
    raise SystemExit(main())

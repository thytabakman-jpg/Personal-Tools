"""Bounded source intake for native reasoning tools.

This module extracts explicit source evidence. It never claims runtime resolution,
rendered appearance, instructional effectiveness, or mathematical correctness.
"""
from __future__ import annotations

import posixpath
import re
from collections.abc import Mapping

_JS_EXTENSIONS = (".js", ".mjs", ".cjs", ".jsx", ".ts", ".tsx")
_IMPORT = re.compile(
    r"""\b(?:import\s*(?:[\w*{},\s]+?\s+from\s*)?|export\s+(?:[\w*{},\s]+?\s+from\s*))['"]([^'"]+)['"]|\brequire\s*\(\s*['"]([^'"]+)['"]\s*\)|\bimport\s*\(\s*['"]([^'"]+)['"]\s*\)""",
    re.MULTILINE,
)

_NON_CODE = re.compile(r'''//[^\n]*|/\*[\s\S]*?\*/|"(?:\\[\s\S]|[^"\\])*"|'(?:\\[\s\S]|[^'\\])*'|`(?:\\[\s\S]|[^`\\])*`''')


def extract_javascript_references(sources: Mapping[str, str]) -> dict:
    """Return selected-basis relative module references and unresolved tokens.

    Lexical extraction is deliberately conservative: dynamic expressions, aliases,
    loaders and runtime imports remain outside this proof boundary.
    """
    paths = set(sources)
    references, unresolved = [], []
    for path, body in sorted(sources.items()):
        if not path.endswith(_JS_EXTENSIONS):
            continue
        # Ignore matches starting inside comments or quoted text. This is still
        # lexical scanning, not a JavaScript parser (notably for regex literals).
        non_code = [m.span() for m in _NON_CODE.finditer(body)]
        for match in _IMPORT.finditer(body):
            if any(start <= match.start() < end for start, end in non_code):
                continue
            token = next((x for x in match.groups() if x is not None), "")
            line = body.count("\n", 0, match.start()) + 1
            if not token.startswith("."):
                continue
            base = posixpath.normpath(posixpath.join(posixpath.dirname(path), token))
            candidates = [base] if posixpath.splitext(base)[1] else [
                base + ext for ext in _JS_EXTENSIONS
            ] + [posixpath.join(base, "index" + ext) for ext in _JS_EXTENSIONS]
            found = sorted(set(candidates) & paths)
            if len(found) == 1:
                references.append({"source": path, "target": found[0],
                                   "kind": "JS_LEXICAL_RELATIVE_MODULE",
                                   "line": line, "token": token})
            else:
                row = {"source": path, "line": line, "token": token,
                       "reason": "AMBIGUOUS_JS_MODULE" if found else "JS_MODULE_OUTSIDE_SELECTED_BASIS"}
                if found:
                    row["candidates"] = found
                unresolved.append(row)
    return {"references": references, "unresolved": unresolved,
            "scope": "LEXICAL_JS_REFERENCES_ONLY"}


def classify_target(path: str) -> dict:
    """Classify intake without asserting available rendering or semantics."""
    lower = path.lower()
    if lower.endswith(_JS_EXTENSIONS):
        kind = "javascript_source"
    elif lower.endswith(".svg"):
        kind = "svg_source"
    elif lower.endswith(".py"):
        kind = "python_source"
    elif lower.endswith((".md", ".markdown")):
        kind = "markdown_source"
    else:
        kind = "other_source"
    return {"path": path, "kind": kind,
            "render_evidence": "OPEN", "semantic_evidence": "OPEN"}

#!/usr/bin/env python3
"""Compatibility entry point; implementation lives in Applications/Drawing Library/tools/."""
import os
from pathlib import Path
import runpy

_SOURCE = Path(os.environ.get("DRAWING_LIBRARY_TOOLS_ROOT", str(Path(__file__).resolve().parents[1] / "Applications" / "Drawing Library" / "tools"))) / "Check Artwork Mirror v1.py"
_ROOT = str(Path(__file__).resolve().parent)
if __name__ == "__main__":
    os.environ["DRAWING_LIBRARY_DOCS_ROOT"] = _ROOT
    runpy.run_path(str(_SOURCE), run_name="__main__")
else:
    _previous = os.environ.get("DRAWING_LIBRARY_DOCS_ROOT")
    os.environ["DRAWING_LIBRARY_DOCS_ROOT"] = _ROOT
    try:
        globals().update(runpy.run_path(str(_SOURCE)))
    finally:
        if _previous is None:
            os.environ.pop("DRAWING_LIBRARY_DOCS_ROOT", None)
        else:
            os.environ["DRAWING_LIBRARY_DOCS_ROOT"] = _previous

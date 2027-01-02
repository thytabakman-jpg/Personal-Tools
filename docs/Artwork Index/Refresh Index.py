#!/usr/bin/env python3
"""Compatibility entry point for the application-owned artwork index generator."""
import os
from pathlib import Path
import runpy

if __name__ == "__main__":
    os.environ["DRAWING_LIBRARY_DOCS_ROOT"] = str(Path(__file__).resolve().parents[1])
    runpy.run_path(str(Path(os.environ.get("DRAWING_LIBRARY_TOOLS_ROOT", str(Path(__file__).resolve().parents[2] / "Applications" / "Drawing Library" / "tools"))) / "Refresh Index.py"), run_name="__main__")

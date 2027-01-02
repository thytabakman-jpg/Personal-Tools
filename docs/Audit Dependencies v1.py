#!/usr/bin/env python3
"""Compatibility entry point for the canonical dependency auditor."""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "Applications" / "Drawing Library" / "tools" / "Audit Dependencies v1.py"), run_name="__main__")

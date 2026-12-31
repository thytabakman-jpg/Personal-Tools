#!/usr/bin/env python3
"""Compatibility entry point; canonical site builder lives in Applications/Drawing Library/.

Existing workflows and command examples may continue using this stable path.
"""
from pathlib import Path
import runpy

if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] / "Applications" / "Drawing Library" / "Build Library Site.py"), run_name="__main__")

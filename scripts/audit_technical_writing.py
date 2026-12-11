#!/usr/bin/env python3
"""Run the canonical editorial helper used by the installed skill."""

from pathlib import Path
import runpy


if __name__ == "__main__":
    canonical = Path(__file__).resolve().parents[1] / "skills/scientific-writing/scripts/audit_technical_writing.py"
    runpy.run_path(str(canonical), run_name="__main__")

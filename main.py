#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy -- entry writer.

Writes the one-line cat hotel review to the output path resolved as:
ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR -> /output/entry.txt
-> ./entry.txt (last resort). The entry text is byte-identical on every path.
"""

import os
import sys
from pathlib import Path

SEGMENTS = (
    "Food: one dish, wrong bowl.",
    "Bed: the manager sleeps in it.",
    "Staff: one nervous man who pays rent yet owns nothing, not even the sofa.",
    "One star. I live here.",
)

LINE = " ".join(SEGMENTS)


def resolve_output() -> Path:
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        target = Path(entry_out)
        if target.is_dir():
            return target / "entry.txt"
        return target
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def emit_entry() -> int:
    destination = resolve_output()
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
        print(f"entry ({len(LINE)} chars) -> {fallback}")
        return 0
    print(f"entry ({len(LINE)} chars) -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(emit_entry())

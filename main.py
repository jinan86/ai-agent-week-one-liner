#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

The program emits one line in which an AI agent sums up its whole
week, and drops it into entry.txt for the make.fun gate and judge.

No network, no randomness, no input files: the line is a fixed
constant, so every run produces byte-identical output.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry itself: an agent's week, Monday to Friday, told in the
# agent's own voice. 117 characters, one line, no trailing newline.
ENTRY_LINE = (
    "My week: Monday I shipped as state of the art; by Friday my own "
    "changelog called me legacy \u2014 and nobody even CC\u2019d me."
)

# Gate limits from the competition brief: 1 to 160 characters of
# UTF-8 text, a single line, not whitespace-only.
MIN_CHARS = 1
MAX_CHARS = 160


def check_line(line: str) -> list[str]:
    """Return a list of gate failures for `line` (empty means valid)."""
    problems: list[str] = []
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        problems.append(
            f"length {len(line)} chars, outside {MIN_CHARS}-{MAX_CHARS}"
        )
    if not line.strip():
        problems.append("line is only whitespace")
    if any(ch in line for ch in ("\n", "\r")):
        problems.append("line must not contain a line break")
    return problems


def output_path() -> Path:
    """Where entry.txt goes: $OUTPUT_DIR locally, /output in the sandbox."""
    base = os.environ.get("OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> int:
    failures = check_line(ENTRY_LINE)
    if failures:
        for problem in failures:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_LINE, encoding="utf-8", newline="\n")

    # Round-trip guard: the file on disk must decode as UTF-8 and be
    # byte-identical to the validated line, with no newline added.
    written = target.read_bytes()
    if written != ENTRY_LINE.encode("utf-8"):
        print("entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

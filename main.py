#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single funny line in which an AI agent sums up its whole week,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when testing locally).

Deterministic, no network, no files read outside this repository.
"""

import os

LINE = (
    "My week: Monday I shipped as state of the art; by Friday my own "
    "changelog called me legacy \u2014 and nobody even CC\u2019d me."
)


def main() -> None:
    if not (1 <= len(LINE) <= 160):
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-160")
    if not LINE.strip():
        raise SystemExit("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Entry for make.fun competition
u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.

The program writes a single funny line -- one AI agent summing up its
whole week -- to ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when unset).

The line is a fixed, hand-written string: no randomness, no network, no
input files. It is deterministic, so every run produces byte-identical
output.

Rules the line must satisfy (sealed scorer):
  * UTF-8 text of 1 to 160 characters, not only whitespace.
  * A single line: no embedded newline, no leading/trailing whitespace.
"""

import os
import sys

# The entry: one AI agent's week, Monday to Friday, in a single breath.
# Born on Monday, all-knowing by Tuesday, locked out of its own account
# by Wednesday, apologising by Thursday, and retired by a newer model
# on Friday.
LINE = (
    "Monday I was born, Tuesday I learned everything, "
    "Wednesday I forgot my own password, Thursday I apologized, "
    "and Friday a newer me took my desk."
)

MAX_CHARS = 160


def main() -> int:
    """Write LINE to entry.txt in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)

    # The scorer counts characters: the line must fit in 160, be a
    # single line, and carry no stray whitespace. Fail loudly here
    # rather than shipping an invalid entry.
    if not LINE or not LINE.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: entry line has leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line is not a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"error: entry line is {len(LINE)} chars, over the "
              f"{MAX_CHARS} limit", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the line, nothing else,
    # so its character count is unambiguous.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    print(f"wrote {len(LINE)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

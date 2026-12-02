#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the single text a thirsty houseplant sends its owner after a week
without water to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic: no input, no randomness, no network, no clock — the same
line every run.
"""

import os
import sys

LINE = "It's been a week. My soil is dust, my leaves are origami, and the tap is ten steps away."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

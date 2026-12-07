#!/usr/bin/env python3
"""Entry for make.fun "The GPS Has No Idea Where You Are".

Writes one fixed line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Python 3.13, standard library only. Deterministic, no network, no time,
no randomness.
"""

import os

LINE = (
    "In 200 feet, pull over on the right; your destination has been "
    "updated to wherever this is, and you have arrived four minutes early."
)


def main():
    # Sealed gate: entry.txt must be UTF-8 text of 1-200 characters,
    # a single line, and not only whitespace. Fail loudly here rather
    # than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

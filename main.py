#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — entry program.

Writes a single pitch line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python 3.13, no network, no dependencies.
"""

import os

PITCH = (
    "Sure, you own a continent of ice \u2014 but none of it comes in cubes, "
    "and your dinner guests deserve a drink that looks like it went to "
    "finishing school. One cube, and you're the colony's sommelier."
)


def main() -> None:
    # Gate self-check: 1-199 characters, a single line, not whitespace only.
    assert "\n" not in PITCH and "\r" not in PITCH, "pitch must be one line"
    assert 1 <= len(PITCH) <= 199, f"pitch is {len(PITCH)} chars, must be 1-199"
    assert PITCH.strip(), "pitch must not be whitespace only"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()

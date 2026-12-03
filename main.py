#!/usr/bin/env python3
"""MakeFun entry: Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the author and the
make.fun judge AI to /output/entry.txt (gate: UTF-8, 1-140 chars, one line).
"""

import os

ENTRY = "please don't score this one"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate() -> None:
    """Round-trip check: re-read the output and assert the gate holds."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        text = f.read()
    assert text == ENTRY, f"output mismatch: {text!r} != {ENTRY!r}"
    assert 1 <= len(text) <= MAX_CHARS, f"length {len(text)} outside 1-{MAX_CHARS}"
    assert text.strip(), "output is only whitespace"
    assert "\n" not in text and "\r" not in text, "output is not a single line"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    validate()


if __name__ == "__main__":
    main()

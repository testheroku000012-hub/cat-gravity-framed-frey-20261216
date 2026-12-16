#!/usr/bin/env python3
"""Cat 3 A.M. re-entry — one-line entry writer.

The footage is already deleted in spirit. This script merely
delivers the cat's alibi to the grader, exactly as texted.
"""

import os

ENTRY = (
    "delete the kitchen camera footage from 2:58. "
    "the glass jumped. gravity framed me again"
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def validate(text):
    """Check the entry obeys the one-line contract before writing."""
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    assert text.strip() == text and text, "entry must not be blank or padded"
    return text


def main():
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    lines = written.splitlines()
    assert len(lines) == 1, f"expected exactly 1 line, got {len(lines)}"
    assert len(lines[0]) <= MAX_CHARS, "written line exceeds character limit"
    assert written == line + "\n", "written output differs from entry"


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Deliver one 3 A.M. cat text to the grader.

The cat's alibi is fixed; this program's only job is to place it,
unchanged and on a single line, where the harness will read it.
"""

from pathlib import Path

ALIBI = (
    "delete the kitchen camera footage from 2:58. "
    "the glass jumped. gravity framed me again"
)
DESTINATION = Path("/output/entry.txt")
LIMIT = 120


def checked(text: str) -> str:
    if not text or text != text.strip():
        raise ValueError("alibi must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("alibi must stay on one line")
    if len(text) > LIMIT:
        raise ValueError("alibi is longer than the limit allows")
    return text


def deliver() -> None:
    text = checked(ALIBI)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text + "\n", encoding="utf-8")
    landed = DESTINATION.read_text(encoding="utf-8")
    if landed != text + "\n":
        raise RuntimeError("what landed differs from the alibi")
    if len(landed.splitlines()) != 1:
        raise RuntimeError("the alibi must land as exactly one line")


if __name__ == "__main__":
    deliver()

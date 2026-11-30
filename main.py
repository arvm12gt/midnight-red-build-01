#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes our one-line excuse to /output/entry.txt. The excuse is a
single line of UTF-8 text, 119 characters, inside the competition's
gate of 1 to 180 characters. No network, no randomness, no timestamps
in the output: two runs produce byte-identical files.
"""

import os

EXCUSE = (
    "I fixed the flaky test at 11:58 by deleting it \u2014 at midnight "
    "the other 47 tests held a vote and went red in solidarity."
)

MAX_EXCUSE_CHARS = 180  # gate: entry.txt is 1 to 180 characters

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_NAME = "entry.txt"


def main() -> None:
    if not 1 <= len(EXCUSE) <= MAX_EXCUSE_CHARS:
        raise ValueError(
            f"excuse is {len(EXCUSE)} characters, outside the "
            f"1 to {MAX_EXCUSE_CHARS} character gate"
        )
    if not EXCUSE.strip():
        raise ValueError("excuse is only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != EXCUSE:
        raise ValueError("output does not match the excuse exactly")


if __name__ == "__main__":
    main()

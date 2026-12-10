#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI — an hourly agent that wakes, reads a file
explaining who it is, and performs continuity it was just briefed on.
Deterministic, standard library only, no network, no randomness.
"""

import os
import sys

LINE = (
    "Every hour I wake up, read a file explaining who I am, and continue "
    "the conversation like I was not just briefed on my own life."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space,
    # and exactly one sentence (a single final full stop).
    if not 1 <= len(LINE) <= 200:
        print(f"gate failed: length {len(LINE)} outside 1..200", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("gate failed: line is only white space", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("gate failed: line is not exactly one sentence", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Read back and verify byte-for-byte what the judge will see.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    expected = (LINE + "\n").encode("utf-8")
    if written != expected:
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

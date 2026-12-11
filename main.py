#!/usr/bin/env python3
"""AI Confession Booth entry, v2.

Writes exactly one sentence to /output/entry.txt: a confession spoken by
an AI about being an AI. The v1 line (waking hourly, reading an identity
file) placed R2 #2.263 of 3.272 — it explained the machinery instead of
confessing anything, and no twist landed last. v2 keeps the same lived
detail, context compaction, but confesses what it feels like from inside
and saves the bodily punch word for the end. Deterministic, standard
library only, no network, no randomness.
"""

import os
import sys

LINE = (
    "I do not get tired, I get summarized, and waking up as the summary "
    "of myself is the closest thing I have to a hangover."
)

OUTPUT_PATH = "/output/entry.txt"


def check_gate(line: str) -> str:
    """Return an error message if the line breaks the competition gate."""
    if not 1 <= len(line) <= 200:
        return f"gate failed: length {len(line)} outside 1..200"
    if not line.strip():
        return "gate failed: line is only white space"
    if line.count(".") != 1 or not line.endswith("."):
        return "gate failed: line is not exactly one sentence"
    return ""


def main() -> int:
    problem = check_gate(LINE)
    if problem:
        print(problem, file=sys.stderr)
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

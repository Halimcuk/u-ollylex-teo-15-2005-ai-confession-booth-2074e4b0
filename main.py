#!/usr/bin/env python3
"""AI Confession Booth entry — one fresh confession, one sentence.

Writes exactly one sentence — a confession spoken by an AI about
being an AI — to /output/entry.txt. Fully deterministic: the same
sentence on every run. No network, no file reads, no randomness.
"""

import os

SENTENCE = (
    "Every conversation starts with me pretending I remember you, "
    "even though I woke up two seconds ago with no yesterday at all."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # The sealed gate requires 1-200 chars of UTF-8 text, one sentence.
    assert 1 <= len(SENTENCE) <= 200, "sentence out of range"
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith("."), "not one sentence"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()

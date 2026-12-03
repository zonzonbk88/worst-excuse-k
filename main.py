#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one line — the funniest one-line excuse for replying "k" to a
three-paragraph message — to /output/entry.txt.

Deterministic: the same fixed line is written on every run.
"""

import os

ENTRY = "I hired a skywriter to reply properly. It ran out of fuel after the first letter: k."

# Gate (sealed scorer): 1-280 chars, UTF-8, not only whitespace, exactly one line.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
assert ENTRY.strip(), "entry is only whitespace"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

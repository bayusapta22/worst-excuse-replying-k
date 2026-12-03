#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt.

Deterministic, offline, stdlib only. Reads nothing outside the repo.
"""

import os

ENTRY = (
    "Sorry \u2014 I read all three paragraphs, started drafting a reply "
    "worthy of a TED Talk, then my brain overheated and my thumb "
    "just hit 'k' and fled the scene."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

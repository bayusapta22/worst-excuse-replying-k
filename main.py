#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one funny one-line excuse to /output/entry.txt.

Deterministic, offline, stdlib only. Reads nothing outside the repo.
The line is composed from three fixed parts (setup, escalation,
punchline) and normalized to a single clean line before writing.
"""

import os
import re

# Three fixed parts, joined in order. No randomness, no I/O, no network.
PARTS = (
    "Sorry \u2014 I read all three paragraphs, started drafting a reply "
    "worthy of a TED Talk,",
    "then my brain overheated and my thumb panicked,",
    "hit 'k', and fled the scene.",
)

_WHITESPACE = re.compile(r"\s+")


def compose(parts) -> str:
    """Join the parts and normalize to one single-spaced line."""
    text = " ".join(part.strip() for part in parts)
    return _WHITESPACE.sub(" ", text).strip()


def main() -> None:
    text = compose(PARTS)
    assert text, "entry must not be blank"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

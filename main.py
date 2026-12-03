#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes the funniest one-sentence excuse for arriving late to a meeting
to /output/entry.txt. Gate: UTF-8 text of 1 to 199 characters, not only
whitespace.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 my GPS rerouted me through a parade, a wedding, "
    "and what I can only describe as a goose-based traffic jam."
)

MIN_CHARS = 1
MAX_CHARS = 199


def main() -> None:
    text = ENTRY
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be only whitespace"
    # Single-sentence check: no newline, and once the one trailing
    # sentence terminator is stripped, no other terminator remains.
    assert "\n" not in text, "entry must be a single line"
    body = text.strip()
    assert body[-1] in ".!?", "entry must end with a sentence terminator"
    assert not any(t in body[:-1] for t in ".!?"), (
        "entry must be exactly one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

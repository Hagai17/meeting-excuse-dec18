#!/usr/bin/env python3
"""Write one excuse for missing a meeting to /output/entry.txt.

The line reframes the absence as over-preparation gone wrong: the
employee arrived a day early and, instead of owning it, hid in the
supply closet through the boss's meeting. Boss-directed ("Sorry",
"your meeting"), one breath, punchline last.
"""

import os

ENTRY = (
    "Sorry, I was so prepared I arrived yesterday and spent "
    "your meeting hiding in the supply closet."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition form: one sentence, <=20 words, <=150 chars."""
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no surrounding space")
    if len(line.encode("utf-8")) > 150:
        raise ValueError("entry exceeds 150 UTF-8 characters")
    if len(line.split()) > 20:
        raise ValueError("entry exceeds 20 words")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be a single sentence ending in a period")
    if "\n" in line:
        raise ValueError("entry must be a single line")


def write_entry(path: str) -> None:
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


def main() -> None:
    validate(ENTRY)
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        # Graceful fallback for local runs where /output is not writable;
        # in the judging sandbox /output is the primary target above.
        write_entry(os.path.join(os.getcwd(), "entry.txt"))


if __name__ == "__main__":
    main()

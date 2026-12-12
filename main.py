#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (126 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten as
funny and as painful as possible. No network, no input, no dependencies.
The breakup framing is the joke: the unsaved work did not just vanish,
it left for someone else, and the polite login prompt pretends that
nothing happened.
"""

import os

ENTRY = (
    "Your session has expired. Your unsaved work has moved on, "
    "found someone new, and will not be coming back. Please log in again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (126 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten as
funny and as painful as possible. No network, no input, no dependencies.
"""

import os

ENTRY = (
    "Your session has expired. Your unsaved work has moved on, "
    "found someone new, and will not be coming back. Please log in again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

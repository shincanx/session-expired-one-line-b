#!/usr/bin/env python3
"""Write the session-expired one-liner to /output/entry.txt.

The entry is exactly one line of at most 199 characters: the familiar
'session expired, please log in again' notice, rewritten to hurt.
"""

import os

LINE = (
    "Your session has expired. Please log in again and retype everything "
    "— the form remembers your password, just not the 40 minutes you spent on it."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

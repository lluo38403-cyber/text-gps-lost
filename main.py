#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are entry.

Writes one joke line, spoken by a GPS unit to a lost driver,
to /output/entry.txt. No network, no git history, no files
outside this repository are read.
"""

import os
import sys

ENTRY = (
    "You have reached your destination. It is a field. "
    "I am as surprised as you are, and I never get surprised."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

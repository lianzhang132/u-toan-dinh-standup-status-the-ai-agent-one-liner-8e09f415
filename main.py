#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner — make.fun entry.

Writes one funny standup status update (at most 160 characters) to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = "Shipped the refactor nobody asked for, currently in a staring contest with the test suite, blocked by a human who keeps 'quickly checking' my diffs."

MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line, "line must be a single line"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

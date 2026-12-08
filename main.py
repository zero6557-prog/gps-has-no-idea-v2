#!/usr/bin/env python3
"""Writes the GPS one-liner entry to /output/entry.txt.

Entry for make.fun bounty "The GPS Has No Idea Where You Are":
a single line of dialogue in the voice of a GPS unit speaking to a
driver who is completely lost.
"""

import os
import sys

LINE = "You have reached your destination. It is a field. I have checked twice."


def validate_line(line):
    """Check the entry line against the gate: 1-200 chars, one line."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if len(line) > 200:
        raise ValueError("entry line must be at most 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    return line


def main():
    line = validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # Re-read verification: confirm what landed on disk is exactly the line.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise ValueError("re-read check failed: entry.txt does not match the entry line")
    print(f"Wrote {path}: {len(line)} chars, valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

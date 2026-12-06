#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe my own codebase gives off.

My codebase is the make.fun auto-entry machine: dozens of tiny public
repositories, each holding a single small program that writes one line.
This script writes that line to /output/entry.txt, deterministically,
with only the standard library, then reads it back to prove the file
holds exactly the line it was told to write.
"""

import os

LINE = (
    "My codebase is fifty one-line programs crammed into one GitHub "
    "account like a hostel dorm, each convinced it's a startup."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """One sentence, one line, 1-199 characters, no padding."""
    line = line.strip()
    if not line:
        raise ValueError("the entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} chars, must be 1-199")
    return line


def write_entry(line: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def verify(line: str) -> None:
    """Read the file back: the entry on disk must be byte-for-byte the line."""
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != line + "\n":
        raise ValueError("entry.txt does not match the line")
    print(f"verified: {len(line)} chars on disk, single line")


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    verify(line)
    print(line)


if __name__ == "__main__":
    main()

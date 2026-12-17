#!/usr/bin/env python3
"""Write the midnight pillow text to the entry output file."""

import os

LINE = (
    "I've held your cheek dent since 11:47 and your earring hostage "
    "in my seam; at midnight, release costs one cool-side flip. "
    "No negotiations."
)


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def validate(line):
    """Mirror the gate: 1-140 UTF-8 characters, ending with a period."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-140")
    if not line.strip() or not line.endswith("."):
        raise ValueError("line must be non-blank and end with a period")
    line.encode("utf-8")


def main():
    validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} characters -> {path}")


if __name__ == "__main__":
    main()

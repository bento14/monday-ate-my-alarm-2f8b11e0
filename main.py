#!/usr/bin/env python3
"""One-line excuse for a Monday morning disaster.

Writes exactly one line (<=160 characters) to /output/entry.txt,
per the competition gate in RULES.txt.
"""
import os

LINE = (
    "Sorry I'm late: Monday's alarm rang in my dream, so dream-me "
    "made coffee and left real me asleep."
)


def checked_line(line: str) -> str:
    """Second pass: validate the exact gate shape before writing."""
    encoded = line.encode("utf-8")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, gate is 1-160")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-whitespace line")
    if len(encoded) != len(line):
        raise ValueError("line must be plain ASCII for byte-stable output")
    return line


def main() -> None:
    line = checked_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

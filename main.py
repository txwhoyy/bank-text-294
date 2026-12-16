#!/usr/bin/env python3
"""2 A.M. Bank Text: One Liner entry.

Writes the bank account's 2 a.m. text to /output/entry.txt.
An explicit output path may be passed as argv[1] for local testing.
"""

import os
import sys

LINE = "2:04 a.m.: $9.80 noodles, $14 tip, $3.61 balance. I froze the card — the driver now earns more than us."


def validate(line: str) -> str:
    """Enforce the gate locally: UTF-8 text, 1-179 chars, not only whitespace, one line."""
    if not (1 <= len(line) <= 179):
        raise ValueError(f"entry must be 1-179 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    output_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

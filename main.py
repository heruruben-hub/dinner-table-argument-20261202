#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt — a single plain-text line, 1-180 characters.
"""

import os

LINE = (
    "The turkey is the worst dish on the Thanksgiving table, "
    "and we only eat it out of respect for the six hours it took to ruin."
)


def main() -> None:
    line = LINE
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry must be 1-180 chars, got {len(line)}"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)  # no trailing newline: exactly one line


if __name__ == "__main__":
    main()

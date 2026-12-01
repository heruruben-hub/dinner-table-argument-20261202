#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt — a single plain-text line, 1-180 characters.
"""

import os

# The entry is one plain-text line. The competition gates it at 1-180
# characters, so the text must stay short, single-line, and non-blank.
MAX_CHARS = 180

ENTRY_LINE = (
    "The turkey is the worst dish on the Thanksgiving table, "
    "and we only eat it out of respect for the six hours it took to ruin."
)


def main() -> None:
    line = ENTRY_LINE
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(line)}"
    )

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)  # no trailing newline: exactly one line


if __name__ == "__main__":
    main()

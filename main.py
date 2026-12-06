#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line AI joke to the output file.
The output path is $MAKEFUN_OUTPUT_DIR/entry.txt when set,
$OUTPUT_DIR/entry.txt when set, otherwise /output/entry.txt.
"""

import os

LINE = (
    "My AI assistant finally learned sarcasm \u2014 now every correct answer "
    "comes with the warmth of a Terms of Service page."
)


def validate_line(line):
    if not line or not line.strip():
        raise ValueError("Entry line must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > 280:
        raise ValueError(
            "Entry is %d characters, over the 280-character limit." % len(line)
        )


def main():
    validate_line(LINE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("Wrote entry to %s" % path)


if __name__ == "__main__":
    main()

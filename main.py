#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single line, in the voice of the last slice of pizza nobody
took, to /output/entry.txt.

Gate (from the bounty rules): the file must be UTF-8 text of 1 to 140
characters, not only whitespace, and a single line. The program is
deterministic and uses only the Python standard library.

The line, 125 characters:
  The fridge light clicks on, I straighten my pepperoni for the
  audience — it's just the milk again. It never even looks at me.
"""

import os
import sys

ENTRY = (
    "The fridge light clicks on, I straighten my pepperoni for the "
    "audience \u2014 it's just the milk again. It never even looks at me."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text):
    """Check the entry against the bounty gate. Returns an error string or None.

    The gate is exact: 1-140 characters, not only whitespace, one line.
    """
    if not isinstance(text, str):
        return "entry must be a string"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry must be %d-%d characters, got %d" % (
            MIN_CHARS, MAX_CHARS, len(text))
    if text.strip() == "":
        return "entry must not be only whitespace"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main():
    error = validate_entry(ENTRY)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the file's character count must equal the
    # entry's character count.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print("wrote %d characters to %s" % (len(ENTRY), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny sentence arguing an unpopular food opinion to
/output/entry.txt. Pure Python standard library, fully deterministic:
every run writes the exact same bytes.
"""

import hashlib
import os
import sys

# The entry: one line, 89 characters, no trailing newline.
LINE = (
    "If your mashed potatoes need gravy, they were never mashed "
    "potatoes, just a cry for help."
)

OUTPUT_PATH = "/output/entry.txt"


def check(line):
    """Enforce the competition gate: UTF-8 text, 1-180 chars, not blank."""
    if not isinstance(line, str):
        raise ValueError("entry is not text")
    if not 1 <= len(line) <= 180:
        raise ValueError("entry is %d characters, gate needs 1-180" % len(line))
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if len(line.split()) > 25:
        raise ValueError("entry is over the ~25 word ask")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    return line


def main():
    line = check(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back and verify what landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("read-back mismatch: disk differs from entry")
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print("wrote %s (%d chars, %d words, sha256 %s)"
          % (OUTPUT_PATH, len(written), len(written.split()), digest))
    print("entry: %s" % written)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Write this entry's Bitcoin price call to the output dir as entry.txt.

The line itself lives in entry.txt next to this file, so the artifact is a
plain source file rather than something assembled at run time. Nothing here
reads the clock, the network or a random seed, so every run writes the same
bytes. No trailing newline: the judge sees the line exactly, and the rules
break an exact tie in favour of the smaller text.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

# The gate: /output/entry.txt must be UTF-8 text, 1-160 characters, not blank.
MAX_CHARS = 160


def read_entry():
    """Return the one-line call, with the source file's newline stripped."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def check(text):
    """Fail loudly here rather than scoring 0 at the sealed gate."""
    if not text:
        sys.exit("entry.txt is empty or only white space")
    if len(text) > MAX_CHARS:
        sys.exit("entry.txt is %d characters, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text:
        sys.exit("entry.txt must be a single line")


def main():
    text = read_entry()
    check(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    print("wrote %s (%d characters)" % (target, len(text)))


if __name__ == "__main__":
    main()

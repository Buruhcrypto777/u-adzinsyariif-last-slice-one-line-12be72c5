#!/usr/bin/env python3
"""Last Slice, One Line - entry for make.fun bounty
u-adzinsyariif-last-slice-one-line-12be72c5.

Writes exactly one line of text - the voice of the last slice of
pizza left in the box that nobody took - to /output/entry.txt.
Pure standard library, fully deterministic: every run produces
the same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The line, kept in its beats so the setup and the punch stay in
# their own pieces: the group's polite standoff over who takes the
# last slice, the abandonment in the box, and the slice's statement
# to the only witness left - the fridge light.
_SETUP = "Everyone played chicken over who'd take me"
_MIDDLE = "and now I'm alone in the box"
_PUNCH = "giving my statement to the fridge light"


def build_line():
    # Setup, abandonment, punch - joined in order so the punch
    # lands at the very end of the line.
    beats = [_SETUP + ",", _MIDDLE, _PUNCH]
    separator = " "
    return separator.join(beats) + "."


def main():
    line = build_line()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

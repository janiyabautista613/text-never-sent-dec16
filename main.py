#!/usr/bin/env python3
"""The Text You Never Sent — a one-line entry for the make.fun bounty.

Writes the single unsent message to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
"""

import os

# The draft that never left the box: breezy on the surface, honest in
# the parentheses. Everyone has typed some version of this at midnight
# and then closed the app instead of hitting send.
LINE = 'no worries!! (this is draft 7 of "no worries" — there are worries. plural. itemized.)'


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

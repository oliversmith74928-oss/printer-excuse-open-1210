#!/usr/bin/env python3
"""Write the make.fun bounty entry for The Printer Excuse Open.

Writes a single excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only; deterministic output.
"""

import os

ENTRY = (
    # One spoken sentence: the twist is it worked fine for the
    # practice copies and only failed on the real form, at the
    # worst possible moment. No stock jam/toner/error-code lines.
    "It printed every practice copy perfectly, then went completely "
    "silent the second the real form went in \u2014 five minutes "
    "before my deadline."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

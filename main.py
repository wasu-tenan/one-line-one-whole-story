#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes a single line holding a complete tiny story to entry.txt:
a named someone (Elias), a concrete change (his violin is sold, then
played again twenty years later), and an ending that lands (the em-dash
reveal: Elias himself bought the violin back one lesson at a time, so
the sale was never final and the sacrifice is repaid).

Deterministic: no randomness, no network, no input files.
"""

import argparse
import os
import sys

# The winning line: 163 characters, inside the 1-240 gate.
# Revision (v2): "that same violin" -> "it" (one violin in the story, the
# pronoun is unambiguous and saves 9 characters); the dangling "bought
# back one lesson at a time" becomes "— he'd bought it back one lesson
# at a time", naming Elias as the one who bought it back and letting the
# em-dash beat land the reveal: the sale was never final.
STORY = (
    "Elias sold his violin for $400 to pay his daughter's hospital bill, "
    "and twenty years later she played it at her wedding \u2014 he'd bought "
    "it back one lesson at a time."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write one line holding a complete tiny story."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Path to write entry.txt to (default: $MAKEFUN_OUTPUT_DIR/entry.txt)",
    )
    args = parser.parse_args(argv)

    if args.output:
        out_path = args.output
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY + "\n")

    print(f"Wrote {len(STORY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

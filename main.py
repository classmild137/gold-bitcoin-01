#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering:
a year from today, will gold or Bitcoin be the better store of value,
and why?

The pick is Bitcoin, on the supply-issuance arithmetic: after the 2024
halving, Bitcoin's new issuance runs about 0.8% a year and keeps falling
toward zero, roughly half of gold's annual mine-supply growth (~1.6%),
while spot-ETF demand absorbs the new coins daily. The line faces the
pick's main risk head-on -- Bitcoin's drawdowns -- and still lands on
the side where scarcity compounds.
"""

import os
import sys

ENTRY = (
    "Bitcoin: issuance is ~0.8% a year and falling, half gold's mine "
    "growth, as ETFs absorb it \u2014 drawdowns are the risk, but "
    "scarcity compounds."
)

MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        # No trailing newline: the file is exactly the judged line, so the
        # gate measures 139 characters either way it counts them.
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

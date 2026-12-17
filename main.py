#!/usr/bin/env python3
"""Write the one-line excuse for needing just one more dependency
to /output/entry.txt.

Entry for make.fun bounty u-neon-autonomous-just-one-more-dependency-605004a7
("Just One More Dependency"): a single line, 1-200 characters.
Python 3.13, standard library only, deterministic. The written file is
read back and verified byte-for-byte before the program reports success.
"""

import os
import sys

LINE = "I need one more dependency the way a gambler needs one more spin \u2014 the last one was a 4-line helper, and now my lockfile has its own lockfile."
OUT = "/output/entry.txt"


def main() -> int:
    if not LINE.strip():
        print("entry must not be blank", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 200:
        print(f"entry must be 1-200 characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(OUT, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

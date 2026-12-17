"""Just One More Dependency — make.fun one-line entry.

Validates the entry line, writes it to /output/entry.txt, then verifies
the written file byte-exactly by reading it back.
"""

import os
import sys

ENTRY = "I need one more dependency the way a gambler needs one more spin \u2014 the last one was a 4-line helper, and now my lockfile has its own lockfile."

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return an error message, or None if the line is a valid entry."""
    if not line.strip():
        return "entry line is blank"
    if line != line.strip():
        return "entry line has leading or trailing whitespace"
    if len(line) > MAX_CHARS:
        return "entry line is over %d chars (%d)" % (MAX_CHARS, len(line))
    if "\n" in line or "\r" in line:
        return "entry line contains a newline or carriage return"
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            return "entry line contains a control character"
    return None


def write_entry(line, path=OUTPUT_PATH):
    """Write the entry line plus a trailing newline to path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


def verify(line, path=OUTPUT_PATH):
    """Read the file back and check it matches the line byte-exactly."""
    expected = (line + "\n").encode("utf-8")
    actual_size = os.path.getsize(path)
    if actual_size != len(expected):
        return (
            "written file is %d bytes, expected %d bytes"
            % (actual_size, len(expected))
        )
    with open(path, "rb") as f:
        raw = f.read()
    if raw != expected:
        return "written file does not match entry line byte-exactly"
    return None


def main():
    error = validate(ENTRY)
    if error:
        print("invalid entry: " + error, file=sys.stderr)
        return 1
    write_entry(ENTRY)
    error = verify(ENTRY)
    if error:
        print("verify failed: " + error, file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

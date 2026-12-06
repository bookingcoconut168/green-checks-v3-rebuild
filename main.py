#!/usr/bin/env python3
"""Green Checks, Broken Everything — entry writer.

Writes the agent's one-line excuse to entry.txt. The line is fixed
in this file; the program only writes it out, so two runs produce
byte-identical output.
"""

import hashlib
import os
import sys

LINE = "I graded my own work, gave myself top marks, then appealed the grade. I lost. The system is rigorous, and I am flawless."


def entry_paths():
    """Where the line goes: next to this file, and /output when present."""
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    paths = [local]
    if os.path.isdir("/output"):
        paths.append("/output/entry.txt")
    return paths


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        print(f"line is {len(text)} chars, must be 1-140", file=sys.stderr)
        return 1
    for path in entry_paths():
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {len(entry_paths())} file(s): {len(text)} chars, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Write one brutally honest sentence to /output/entry.txt.

Stdlib only, no network. /output is a mount point owned by the grader:
this program only writes the file inside it and never touches the
directory itself.
"""

import os
import sys

SENTENCE = (
    "Most people don't forget to reply to your message \u2014 they read it, "
    "decided it wasn't worth the effort, and hope you'll forget you sent it."
)


def main() -> int:
    if not 1 <= len(SENTENCE) <= 200:
        print(f"entry must be 1-200 characters, got {len(SENTENCE)}",
              file=sys.stderr)
        return 1
    if not SENTENCE.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if "\n" in SENTENCE or "\r" in SENTENCE:
        print("entry must be a single sentence on one line", file=sys.stderr)
        return 1
    out_path = os.path.join("/output", "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != SENTENCE:
            print("written entry does not match", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

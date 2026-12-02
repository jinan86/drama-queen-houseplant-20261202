#!/usr/bin/env python3
"""Drama Queen Houseplant - make.fun entry.

Writes one original line, in the voice of a neglected houseplant,
to /output/entry.txt. Python 3 stdlib only, no network, deterministic.
"""

import os
import sys

ENTRY = (
    "I have rewritten my will: the fern inherits my sunlight, "
    "the spider plant gets my pot, and you get the guilt - "
    "it fits perfectly."
)


def output_path(argv):
    """Resolve the output file: argv[1] wins, else /output/entry.txt."""
    if len(argv) > 1:
        target = argv[1]
        if os.path.isdir(target):
            return os.path.join(target, "entry.txt")
        return target
    return os.path.join("/output", "entry.txt")


def main(argv):
    # Gate check, mirroring the competition gate: 1-140 chars, not
    # only whitespace, valid UTF-8 text.
    if not (1 <= len(ENTRY) <= 140):
        print(f"entry is {len(ENTRY)} chars, must be 1-140", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    path = output_path(argv)
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print(f"could not write {path}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

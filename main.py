#!/usr/bin/env python3
"""Write Santa's excuse for the wrong gift to the competition output dir.

The entry is a single line of English. The authoritative copy lives in
entry.txt next to this script; the same text is also embedded below as
ENTRY so the program is self-sufficient and always emits identical bytes,
even if the source file is unavailable. Output goes to <output>/entry.txt,
where <output> is $MAKEFUN_OUTPUT_DIR or /output.

Deterministic by construction: no randomness, no clock, no network.
Keep ENTRY and entry.txt byte-for-byte identical.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")

# Canonical text (must match entry.txt exactly; no trailing newline).
ENTRY = 'You asked for a horse. Half-asleep over Nebraska, I read it as "hearse." Condolences, and merry Christmas!'


def load_entry():
    """Prefer the committed source file; fall back to the embedded copy."""
    try:
        with open(SOURCE, "rb") as f:
            return f.read()
    except OSError:
        return ENTRY.encode("utf-8")


def main():
    data = load_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Texts From Your Future Self — make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt (1-200 UTF-8 characters, per the kit gate).

Deterministic: no input, no network, no randomness. The text is a
constant; the program only validates it and writes it out.
"""

import os
import sys

ENTRY = (
    "Future you here. Good news: you finally finish that side project. "
    "Bad news: it's a spreadsheet tracking your other unfinished "
    "side projects."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Round-trip check: what landed on disk must be byte-identical.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("round-trip mismatch", file=sys.stderr)
        return 1

    print(f"{len(text)} chars -> {out_path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

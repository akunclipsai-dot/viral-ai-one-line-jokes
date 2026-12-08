#!/usr/bin/env python3
"""Viral AI One-Line Jokes — a single original one-line joke.

Writes the joke to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).
Python 3.13 standard library only; deterministic; no network, no clock,
no randomness, no secrets.
"""

import os
import sys

JOKE = "My AI passed the Turing test and failed the vibe check."

MAX_CHARS = 280


def main() -> int:
    # Gate self-check, mirroring the competition gate: 1-280 characters,
    # a single line, not only white space, valid UTF-8.
    if not JOKE or JOKE != JOKE.strip():
        print("joke must be non-empty with no leading/trailing space", file=sys.stderr)
        return 1
    if len(JOKE) > MAX_CHARS:
        print(f"joke is {len(JOKE)} chars, over the 280-char gate", file=sys.stderr)
        return 1
    if "\n" in JOKE or "\r" in JOKE:
        print("joke must be a single line", file=sys.stderr)
        return 1
    JOKE.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")
    # Round-trip check: what the grader reads must be exactly the joke,
    # one line, inside the gate. Fail loudly instead of shipping a bad file.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != JOKE + "\n":
        print("round-trip mismatch: file content differs from the joke", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(JOKE)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

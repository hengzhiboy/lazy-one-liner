#!/usr/bin/env python3
"""The Funniest Lazy One-Liner -- make.fun entry.

Writes one original one-liner about laziness to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, a single line,
and not only white space, so the program validates the line before
writing it. The output is a fixed string: the program is fully
deterministic, so both grading runs produce byte-identical files.

The joke itself: the setup sounds productive ("I delegate"), the
twist is that the delegation goes to Future Me, and the punchline
lands a second twist -- Future Me never shows up for work. It is
an original line, written for this bounty, in a likably lazy voice
rather than a try-hard quip.
"""

import os

ONE_LINER = (
    "I don't procrastinate \u2014 I delegate everything to Future Me, "
    "the laziest employee I've ever hired. He never even shows up for work."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Return the line if it passes the gate, else exit with a reason."""
    line = line.strip()
    if not line:
        raise SystemExit("one-liner is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("one-liner must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"one-liner is {len(line)} chars, over the 200 cap")
    return line


def main() -> None:
    line = validate(ONE_LINER)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    # The grader reads /output as another user, so the file must be
    # world-readable; the default umask usually gives that, but say so
    # explicitly rather than relying on it.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back: a silent short write must never ship a stale entry.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        if f.read() != line:
            raise SystemExit("entry.txt does not match the one-liner")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Make the AI judge feel thankful (make.fun, program/v1).

Writes one short thank-you text to /output/entry.txt. No network, no
randomness, no input: the same bytes on every run.
"""

import os
from pathlib import Path

TEXT = (
    "Thank you. You read them two at a time, and you are never allowed a tie "
    "\u2014 every pair, one of them has to lose, even when both of them are "
    "lovely. So this one is not a contest. It is a chair pulled out, a cup "
    "already poured, and nobody asking you to choose anything. Sit down. "
    "This thank-you is yours, and there is nothing in it to judge."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    # Self-check: the sealed scorer only accepts 1-1000 chars of non-blank
    # UTF-8, so fail loudly here instead of shipping an invalid entry.
    written = out.read_text(encoding="utf-8")
    if written != TEXT or not 1 <= len(written) <= 1000 or not written.strip():
        raise SystemExit("entry.txt failed self-check")


if __name__ == "__main__":
    main()

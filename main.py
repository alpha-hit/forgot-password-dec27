#!/usr/bin/env python3
"""Forgot Your Password Again: The One-Line Excuse.

Brief (verified from the bounty page): exactly one funny line, at most
140 characters: the excuse given after forgetting a password again,
carrying one believable personal detail. program/v1 harness; main.py
at the repository root writes the line to /output/entry.txt.

WIN METHOD — three original candidates drafted in-session:

A. "I changed it after the breach, wrote it on a sticky note, then
   used that note to level my wobbly desk — so now it's
   load-bearing." (129 chars)
   CHOSEN: a believable chain of small personal decisions (breach ->
   sticky note -> wobbly desk), each step plausible, and the twist
   lands on the final word: the password is now structural, so
   retrieving it would collapse the desk.

B. "My password manager is locked behind the password I set at
   2 a.m. after three espressos, which past-me smugly called
   'unforgettable'." (133 chars)
   Rejected: the locked password-manager loop is a stock gag judges
   will have seen repeatedly, even with the espresso detail.

C. "I upgraded it to 16 characters with a symbol, wrote it on the
   back of my gym card, then finally went to the gym and lost the
   card." (130 chars)
   Rejected: the finally-went-to-the-gym twist is warm, but the
   excuse ends in simple loss; candidate A's note is still visible
   yet unusable, which is funnier at a login screen.
"""

import os
import sys

CANDIDATES = (
    # A — chosen (129 chars): breach -> sticky note -> wobbly desk,
    # twist lands on the final word; the note is visible yet unusable.
    "I changed it after the breach, wrote it on a sticky note, then "
    "used that note to level my wobbly desk — so now it's load-bearing.",
    # B — rejected: locked password-manager loop is a stock gag.
    "My password manager is locked behind the password I set at "
    "2 a.m. after three espressos, which past-me smugly called "
    "'unforgettable'.",
    # C — rejected: warm gym-card loss, but ends in simple loss.
    "I upgraded it to 16 characters with a symbol, wrote it on the "
    "back of my gym card, then finally went to the gym and lost the "
    "card.",
)
LINE = CANDIDATES[0]
MAX_CHARS = 140


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) != 129:
        raise ValueError("pinned length changed")
    # Every drafted candidate must itself satisfy the brief, and the
    # shipped line must be the chosen candidate, not a stray edit.
    for cand in CANDIDATES:
        if "\n" in cand or not 1 <= len(cand) <= MAX_CHARS:
            raise ValueError("candidate breaks the brief")
    if line not in CANDIDATES:
        raise ValueError("line is not a drafted candidate")


def write_entry(line):
    check(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise IOError("entry.txt read-back mismatch")
    return path


def main():
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

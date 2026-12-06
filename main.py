#!/usr/bin/env python3
"""Produce the Hot Take entry file for this submission.

A single fixed sentence is kept in a constant below. Before anything
reaches disk, the sentence is checked against the shape the contest
expects, and only then is it saved as a small text file.
"""

import sys
from pathlib import Path

# The claim this entry stakes its score on, worded once and left alone.
LINE = "Patching every caller instead of the broken function is how an agent turns one bug into twelve workarounds."

TARGET = Path("/output/entry.txt")


def guard(sentence):
    """Reject any sentence that breaks the entry rules.

    Raises ValueError with a short reason when a rule is broken;
    returns quietly when the sentence is fit to ship.
    """
    if not isinstance(sentence, str):
        raise ValueError("entry must be a string")

    # Length ceiling and floor from the contest brief.
    size = len(sentence)
    if size < 1 or size > 199:
        raise ValueError("entry must be between 1 and 199 characters")

    # Whitespace discipline: something visible, no embedded line
    # breaks, and nothing padding either end.
    if sentence.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry must occupy a single line")
    if "\t" in sentence:
        raise ValueError("entry must use spaces, never tab characters")
    if "  " in sentence:
        raise ValueError("entry must keep single spaces between words")
    if any(ord(mark) < 32 for mark in sentence):
        raise ValueError("entry must not smuggle in control characters")
    if sentence != sentence.strip():
        raise ValueError("entry must not start or end with spaces")

    # Sentence discipline: one declarative sentence, closed by a
    # single full stop, with no other sentence terminators.
    if not sentence.endswith("."):
        raise ValueError("entry must finish with a full stop")
    if sentence.count(".") != 1:
        raise ValueError("entry must contain exactly one full stop")
    if "!" in sentence or "?" in sentence:
        raise ValueError("entry must be one declarative sentence")
    if sentence[:-1].strip() == "":
        raise ValueError("entry needs words ahead of the full stop")

    # The file will hold UTF-8 bytes, so the text must encode cleanly.
    try:
        encoded = sentence.encode("utf-8")
    except UnicodeError as problem:
        raise ValueError("entry must be encodable as UTF-8") from problem
    if encoded.decode("utf-8") != sentence:
        raise ValueError("entry must survive a UTF-8 round trip")


def save(sentence):
    """Write the sentence plus a newline to the preferred location.

    The contest runner reads /output/entry.txt, so that path wins.
    When it is not writable, the file lands in the working folder
    instead, keeping local runs useful.
    """
    payload = sentence + "\n"
    try:
        TARGET.write_text(payload, encoding="utf-8", newline="\n")
    except OSError:
        local = Path.cwd() / "entry.txt"
        local.write_text(payload, encoding="utf-8", newline="\n")


def main():
    try:
        guard(LINE)
    except ValueError as problem:
        print(f"entry rejected: {problem}", file=sys.stderr)
        return 1
    save(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

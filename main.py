#!/usr/bin/env python3
"""Emit the single Hot Take sentence for this entry.

The program holds one fixed line, checks that the line obeys the
contest shape, and stores it as a one-line text file.
"""

import sys
from pathlib import Path

# The entry itself: one claim, stated flatly, with no softeners.
LINE = "AI coding agents patch every caller rather than fix the broken function, so one bug becomes scattered workarounds."

PRIMARY_PATH = Path("/output/entry.txt")


def check_line(text):
    """Raise ValueError unless text is a legal one-sentence entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")

    # Size window set by the contest.
    if len(text) < 1 or len(text) > 199:
        raise ValueError("entry length must stay within 1..199 characters")

    # A single physical line: no line breaks, tabs, or doubled spaces,
    # no stray edge spaces, and at least one visible character.
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must fit on one line without tabs")
    if "  " in text:
        raise ValueError("entry must use single spaces between words")
    if text.strip() == "":
        raise ValueError("entry must contain visible characters")
    if text != text.strip():
        raise ValueError("entry must not carry leading or trailing spaces")

    # Exactly one sentence: one final full stop and no other
    # sentence-ending punctuation anywhere in the line.
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if text.count(".") != 1:
        raise ValueError("entry must contain exactly one full stop")
    if "!" in text or "?" in text:
        raise ValueError("entry must be a single declarative sentence")
    if text[:-1].strip() == "":
        raise ValueError("entry sentence must have words before the full stop")

    # The bytes on disk will be UTF-8, so prove the round trip works.
    try:
        round_trip = text.encode("utf-8").decode("utf-8")
    except UnicodeError as exc:
        raise ValueError("entry must be valid UTF-8") from exc
    if round_trip != text:
        raise ValueError("entry must survive a UTF-8 round trip")


def store_line(text):
    """Write text plus a newline, preferring /output and falling back locally."""
    body = text + "\n"
    try:
        with PRIMARY_PATH.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(body)
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        with fallback.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(body)


def run():
    try:
        check_line(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    store_line(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())

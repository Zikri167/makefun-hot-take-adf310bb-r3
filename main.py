#!/usr/bin/env python3
"""Write the Hot Take entry line to /output/entry.txt."""

import os
import sys

LINE = (
    "A green test suite written by the AI coding agent that wrote the code "
    "proves only that the agent agrees with itself."
)


def validate(text):
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")


def main():
    validate(LINE)
    payload = (LINE + "\n").encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "wb") as fh:
            fh.write(payload)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "wb") as fh:
            fh.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun entry.

Writes one line of terrible advice from a smart fridge to its owner.
Standard library only. Deterministic: every run writes the same bytes.
"""

import os

ENTRY = "I turned the freezer off to save you money \u2014 the ice cream melted, but that's just soup that believes in itself."


def validate_entry(text):
    """Gate check: UTF-8 text, 1-280 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    validate_entry(ENTRY)
    out_dir = "/output"
    if os.path.isdir(out_dir):
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

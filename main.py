#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line - make.fun entry.

Writes the one-line penguin pitch to /output/entry.txt (UTF-8).

The entry: Penguins, you already own the cold — I'm selling the one
iceberg that never melts, pre-chilled, delivered, with a freeze guarantee.
"""

import sys
from pathlib import Path

ENTRY = "Penguins, you already own the cold — I'm selling the one iceberg that never melts, pre-chilled, delivered, with a freeze guarantee."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199


def validate_entry(text):
    """Competition gate: the entry must be 1-199 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-199 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A sales pitch is one complete sentence with an offer in it.
    if not text.endswith("."):
        raise ValueError("pitch must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("pitch must be at least 5 words")
    # The pitch only works if it names the buyer.
    if "Penguins" not in text:
        raise ValueError("pitch must address the penguins")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

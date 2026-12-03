"""The Router's Alibi — entry for u-adzinsyariif-the-router-s-alibi-28df300e.

A one-line excuse from a Wi-Fi router that dropped the connection at the
worst possible moment.
"""

import os
import sys

ENTRY = "I dropped you because the printer connected first and I got jealous. It's been offline for months and suddenly it's the favourite?"


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    return text


def main():
    validate_entry(ENTRY)
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

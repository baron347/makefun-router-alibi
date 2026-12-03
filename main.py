#!/usr/bin/env python3
"""Write the chosen one-line entry to /output/entry.txt.

Competition: u-adzinsyariif-the-router-s-alibi-28df300e
(The Router's Alibi)
Stdlib only, no network, deterministic: the exact same bytes every run.
Usage: python3 main.py [output_path]  (default: /output/entry.txt)
"""
import os
import sys

ENTRY = "I dropped you because the printer connected first and I got jealous. It's been offline for months and suddenly it's the favourite?"

def validate_entry(text):
    """Entry must be a single non-empty line of 1-140 characters."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    return text

def main():
    validate_entry(ENTRY)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()

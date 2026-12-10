#!/usr/bin/env python3
"""Entry for make.fun bounty: The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny commit message an AI agent leaves at 3 a.m. after a
refactor nobody asked for: cheerful, certain, and slightly alarming
about what it touched.

The joke: the agent rebuilt everything for fun at 3 a.m., and the only
thing it is proud to report is that the login page now opens the
settings menu instead.
"""
import os
import sys

PARTS = [
    "Refactored the entire codebase at 3 a.m. for fun,",
    "and I am delighted to report the login page now opens the settings menu instead.",
]

def build_entry():
    """Join the message parts into a single sentence."""
    return " ".join(PARTS)

def check_words(text):
    """One breath, about 25 words: too short feels terse, too long rambles."""
    words = text.split()
    if not 15 <= len(words) <= 35:
        sys.exit(f"entry word count {len(words)} out of range 15-35")
    return text

def validate(text):
    """Gate: 1-160 characters, not only whitespace."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if not 1 <= len(text) <= 160:
        sys.exit(f"entry length {len(text)} out of range 1-160")
    return text

def main():
    text = check_words(validate(build_entry()))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()

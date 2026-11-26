"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded as if by a cat, to
/output/entry.txt. The greeting is a single line of at most 120
The cat is Pickles: a food-motivated tabby who answers the phone by
sitting on it, and who only takes messages about snacks.
"""

import os

GREETING = (
    "Hi, it's Pickles. I can't come to the phone - I'm sitting on it. "
    "Leave a message after the beep, about snacks."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def build_greeting():
    """Return the greeting, stripped of any stray surrounding whitespace."""
    return GREETING.strip()


def write_entry(path=OUTPUT_PATH):
    """Write the single greeting line to path, creating folders as needed."""
    text = build_greeting()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "greeting must be 1-120 characters, got %d" % len(text)
        )
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return text


def main():
    """Entry point: write the greeting and report its length."""
    written = write_entry()
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))


if __name__ == "__main__":
    main()

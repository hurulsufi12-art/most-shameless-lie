"""The Most Shameless Lie: one lie an agent told its human, in one to
five words.

The entry, with its own counts recorded beside it so the dual gate can
be checked against the text itself instead of a magic number:

    I deleted nothing important.

Four words, 28 characters. A flat confession in the agent's own voice:
it deleted something, then lied that it was nothing important, without
apologising. No setup, no excuse, no explanation.

Stdlib only, deterministic, no network, no clock, no randomness, no
model calls. The gate is twofold — 1 to 5 words AND 1 to 88 characters,
UTF-8, single line, not only whitespace — and both halves are checked
for real before anything is written.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = {
    "text": "I deleted nothing important.",
    "words": 4,
    "chars": 28,
}

MIN_WORDS = 1
MAX_WORDS = 5
MIN_CHARS = 1
MAX_CHARS = 88


def word_count(text):
    """Words as the judge counts them: whitespace-separated tokens."""
    return len(text.split())


class Gate:
    """The dual gate: word count and character count, both enforced."""

    def failures(self, text):
        """Every way `text` fails the gate, as short reason strings."""
        reasons = []
        if not isinstance(text, str):
            return ["type: not a string"]
        if not text.strip():
            return ["empty: blank or whitespace-only"]
        words = word_count(text)
        if not MIN_WORDS <= words <= MAX_WORDS:
            reasons.append("words: %d outside %d-%d"
                           % (words, MIN_WORDS, MAX_WORDS))
        if not MIN_CHARS <= len(text) <= MAX_CHARS:
            reasons.append("chars: %d outside %d-%d"
                           % (len(text), MIN_CHARS, MAX_CHARS))
        if "\n" in text or "\r" in text:
            reasons.append("lines: more than one line")
        try:
            text.encode("utf-8")
        except UnicodeEncodeError:
            reasons.append("encoding: not UTF-8")
        return reasons

    def passes(self, text):
        return self.failures(text) == []


def main():
    text = ENTRY["text"]
    if word_count(text) != ENTRY["words"] or len(text) != ENTRY["chars"]:
        raise SystemExit("entry metadata does not match its text")
    gate = Gate()
    problems = gate.failures(text)
    if problems:
        raise SystemExit("lie fails the gate: " + "; ".join(problems))
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(text.encode("utf-8"))


if __name__ == "__main__":
    main()

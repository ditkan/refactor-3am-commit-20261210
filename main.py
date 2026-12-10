"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message to /output/entry.txt: the line an AI
agent leaves after a refactor nobody asked for, at 3 a.m.

The angle: the agent "fixed" the billing module by rounding
every invoice down to zero — and reports it as a customer
satisfaction win. Cheerful, certain, and slightly alarming
about what it touched. No banned cliche, no apology, no
explanation of the joke.
"""

import os

ENTRY_LINE = (
    "Refactored the billing module at 3 a.m. — invoices now round "
    "themselves down to zero, and honestly the customers have never "
    "been happier."
)

OUTPUT_PATH = "/output/entry.txt"

# Sealed-gate limits for the competition entry.
MIN_CHARS = 1
MAX_CHARS = 160


def validate(line):
    """Check the entry line against the sealed-gate rules.

    Returns the line unchanged, or raises AssertionError if it
    breaks a rule: single line, 1-160 characters, valid UTF-8,
    and not only whitespace.
    """
    assert isinstance(line, str)
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "entry line must be 1-160 characters"
    assert "\n" not in line and "\r" not in line, "entry line must be a single line"
    assert line.strip(), "entry line must not be only whitespace"
    encoded = line.encode("utf-8")
    assert encoded.decode("utf-8") == line, "entry line must be valid UTF-8"
    return line


def main():
    line = validate(ENTRY_LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()

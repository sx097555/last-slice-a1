"""Last Slice, One Line: the last slice of pizza nobody took speaks.

Writes the entry to /output/entry.txt (UTF-8, one line, 1-140 chars).
Self-checks the gate before writing: 1-140 characters, a single line,
not only whitespace.
"""

import os

ENTRY = (
    "The lid closed at 11:47, the fridge light went out, and someone "
    "said 'we'll finish it tomorrow' \u2014 tomorrow's said that for "
    "three days."
)


def main():
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

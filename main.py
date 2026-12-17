"""Emit the bounty entry text byte-for-byte to /output/entry.txt.

The entry is a single 101-character line spoken in the umbrella's own voice.
Validation guarantees the format contract: non-empty, one line, <= 280 chars.
"""

import os

# Single source of truth for the submission. Must stay byte-identical.
ENTRY = "You lent me to your brother in 2023 'for five minutes.' I live with him now. We don't talk about you."

OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 280


def validate_entry(text):
    """Raise ValueError if the text violates the bounty format rules."""
    if len(text) == 0:
        raise ValueError("entry must be non-empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most %d characters, got %d" % (MAX_CHARS, len(text)))
    if text.splitlines() != [text]:
        raise ValueError("entry must be a single line")
    return text


def write_entry(text, output_dir=OUTPUT_DIR):
    """Write the validated text with no trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return path


def main():
    write_entry(validate_entry(ENTRY))


if __name__ == "__main__":
    main()

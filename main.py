#!/usr/bin/env python3
"""One-Liner Laughs entry: a single funny line, at most 200 characters.

The program writes the joke to /output/entry.txt, validated as UTF-8 text
of 1 to 200 characters, a single line, not only white space.
"""
import os

ENTRY = "I told my smart speaker we need to talk. It said, 'I know. I've been listening for years.'"


def validate(text):
    """Reject blank, multi-line, or over-long entries."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters")
    # Round-trip through UTF-8: the gate reads the file as UTF-8 text.
    text.encode("utf-8").decode("utf-8")
    return text.strip()


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

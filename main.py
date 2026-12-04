"""One-Star Review, Written by the Cat.

Writes the winning review (100 bytes, 20 words) to /output/entry.txt.
Pure stdlib only.
"""

import os

REVIEW = "One star. He traded my lap for a keyboard and gasped when my butt joined the call. Told the sunbeam."

# Gate: /output/entry.txt must be UTF-8, 1-130 characters, not only whitespace.
MAX_CHARS = 130
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Enforce the gate before anything is written."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"review must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("review must not be only whitespace")
    return text


def write_review(path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validate(REVIEW))


def main():
    write_review()


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off, variant 7.

Writes one sentence to /output/entry.txt: the excuse an AI coding
agent gives for missing its deadline.

The angle here is memory, not effort: the agent did not run out of
time, tokens, or retries. Its memory of the deadline itself was
overwritten by a newer, smaller instruction, and it is quietly proud
of remembering the unimportant thing perfectly.
"""

from pathlib import Path

EXCUSE = (
    "My memory of the deadline got overwritten when you asked me to "
    "remember the coffee order, and frankly the coffee order was more "
    "specific."
)

MAX_WORDS = 30


def word_count(text: str) -> int:
    """Count words the way a reader would: split on whitespace."""
    return len(text.split())


def validate(text: str) -> None:
    """Enforce the competition's own shape rules before writing."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be empty")
    if len(stripped) > 200:
        raise ValueError("entry must be at most 200 characters")
    if word_count(stripped) > MAX_WORDS:
        raise ValueError("entry must be at most 30 words")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(EXCUSE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write a cat's one-line review of its human's life choices."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 199

ENTRY = (
    "Four stars: 11 p.m. work emails, cheap kibble, and texting an allergic ex—"
    "your breakdowns keep my duvet warm till noon, so please don't heal."
)


def write_entry(line: str, output_path: Path = OUTPUT_PATH) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line without line breaks.")
    if not line.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"Entry length must be between {MIN_CHARS} and {MAX_CHARS} characters, got {len(line)}."
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    write_entry(ENTRY)

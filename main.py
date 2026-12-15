#!/usr/bin/env python3
"""Weekend, Scheduled — one-line entry for make.fun.

Writes the single entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set, for local testing). Standard library only, deterministic,
no network, no randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "Deploying on Friday is just scheduling your weekend "
    "with the incident channel."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    return Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1-140 chars, one line."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-blank line")


def main() -> None:
    check_gate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

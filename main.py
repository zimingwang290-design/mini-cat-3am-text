#!/usr/bin/env python3
"""Entry: The Funniest One-Line Text From Your Cat at 3 A.M.

One dry, specific line: the empty hallway and the nearly
full bowl, both reclassified by the cat as emergencies
the human personally caused. Lowercase, no greeting, and
the absurdly precise 94% keeps it feeling like a real
3 A.M. text rather than a recycled meme caption.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 120

ENTRY_STRING = (
    "wake up. the hallway's empty, the bowl is 94% full, "
    "and i've decided both are emergencies you caused."
)


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_LENGTH}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

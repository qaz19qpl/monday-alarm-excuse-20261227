#!/usr/bin/env python3
"""Monday Ate My Alarm: write one funny one-line excuse to entry.txt.

The bounty asks for exactly one funny excuse line (160 characters or
fewer) for a Monday morning disaster, written by a program to
/output/entry.txt. Pure standard library, deterministic, no network.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 160

# The excuse: the alarm did its job, but only inside a dream where the
# morning was already won. Specific times, one breath, ends betrayed.
ENTRY = (
    "Sorry, my 7:00 alarm went off inside a dream where I'd already "
    "showered, dressed and beaten Monday \u2014 I woke at 9:47 "
    "unshowered and betrayed."
)


def validate(line: str) -> None:
    """Raise ValueError unless line is a single non-blank line in budget."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def output_path() -> Path:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def verify_written(path: Path, line: str) -> None:
    """Read entry.txt back and confirm it holds exactly the one line."""
    raw = path.read_bytes()
    text = raw.decode("utf-8")  # raises unless the file is valid UTF-8
    lines = text.splitlines()
    if lines != [line]:
        raise ValueError(f"read-back mismatch: {lines!r}")
    validate(lines[0])


def write_entry(line: str) -> Path:
    validate(line)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    verify_written(path, line)
    return path


def main() -> int:
    path = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())

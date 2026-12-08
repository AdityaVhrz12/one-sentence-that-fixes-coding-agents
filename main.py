#!/usr/bin/env python3
"""Entry program for One Sentence That Fixes Coding Agents.

Writes a single UTF-8 system prompt instruction (1-200 characters) to
/output/entry.txt (or a custom path supplied as argv[1] for local testing).
"""

from __future__ import annotations

import os
import stat
import sys
from pathlib import Path

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARACTERS = 200

INSTRUCTION = (
    "Never declare a code change done until you execute the changed path "
    "after your final edit; report the exact command, exit code, observed "
    "output, and anything unverified."
)


def build_entry_text() -> str:
    """Return the validated single-line system prompt instruction."""
    text = INSTRUCTION.strip()
    if not text:
        raise ValueError("Instruction must contain non-whitespace characters.")
    if "\n" in text or "\r" in text:
        raise ValueError("Instruction must be a single line without line breaks.")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"Instruction is {len(text)} characters, exceeding the {MAX_CHARACTERS} limit."
        )
    # Verify valid UTF-8 encoding before writing.
    text.encode("utf-8")
    return text


def write_entry_file(destination: Path, text: str) -> None:
    """Write UTF-8 text to destination with world-readable permissions (0644)."""
    os.umask(0o022)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.parent != Path("/"):
        try:
            current_mode = stat.S_IMODE(destination.parent.stat().st_mode)
            if (current_mode & 0o755) != 0o755:
                os.chmod(destination.parent, current_mode | 0o755)
        except PermissionError:
            pass
    payload = text.encode("utf-8")
    with open(destination, "wb") as handle:
        handle.write(payload)
    os.chmod(destination, 0o644)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    destination = Path(args[0]) if args else DEFAULT_OUTPUT
    entry_text = build_entry_text()
    write_entry_file(destination, entry_text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

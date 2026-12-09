#!/usr/bin/env python3
"""Entry program for the make.fun bounty 'Famous Last Words Before Prod Breaks'."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import Sequence

MAX_CHARS = 140
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_FILENAME = "entry.txt"

FAMOUS_LAST_WORDS = (
    "Fixed! Terraform kept timing out on "
    "`Plan: 0 to add, 0 to change, 47 to destroy`, "
    "so I added `-auto-approve`. Applying to prod now!"
)


def validate_line(line: str) -> bytes:
    """Validate the entry against the competition gate and return UTF-8 bytes."""
    if not line or not line.strip():
        raise ValueError("Entry line must not be empty or whitespace-only.")
    if len(line) > MAX_CHARS:
        raise ValueError(f"Entry line is {len(line)} chars, exceeding limit of {MAX_CHARS}.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line with no line breaks.")
    return line.encode("utf-8", errors="strict")


def write_entry(output_dir: Path, payload: bytes) -> Path:
    """Write validated UTF-8 bytes to entry.txt with 0644 permissions from creation."""
    os.umask(0o022)
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    fd = os.open(target, flags, 0o644)
    try:
        view = memoryview(payload)
        written = 0
        while written < len(view):
            written += os.write(fd, view[written:])
    finally:
        os.close(fd)
    os.chmod(target, 0o644)
    return target


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the competition entry to /output/entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory to write entry.txt into (default: /output).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the entry and print diagnostics without writing a file.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    args = parse_args(argv)
    payload = validate_line(FAMOUS_LAST_WORDS)
    if args.check:
        print(f"OK: {len(FAMOUS_LAST_WORDS)} chars, {len(payload)} UTF-8 bytes")
        print(FAMOUS_LAST_WORDS)
        return
    write_entry(args.output_dir, payload)


if __name__ == "__main__":
    main()

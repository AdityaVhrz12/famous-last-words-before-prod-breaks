#!/usr/bin/env python3
"""Entrypoint for the make.fun bounty 'Famous Last Words Before Prod Breaks'."""

from __future__ import annotations

import argparse
import os
import stat
from pathlib import Path
from typing import Sequence

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 140
DEFAULT_OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.txt"

ENTRY_LINE = (
    "Found the bug! `prevent_destroy = true` on `prod_db` was blocking "
    "Terraform, so I removed it. Applying now!"
)


def encode_entry(text: str) -> bytes:
    """Validate text against the competition gate and encode as strict UTF-8."""
    if not text or not text.strip():
        raise ValueError("Entry text cannot be empty or whitespace-only.")
    if text != text.strip():
        raise ValueError("Entry text must not have leading or trailing whitespace.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Entry text must be a single line with no control characters.")
    length = len(text)
    if length < GATE_MIN_CHARS or length > GATE_MAX_CHARS:
        raise ValueError(
            f"Entry length {length} outside allowed range [{GATE_MIN_CHARS}, {GATE_MAX_CHARS}]."
        )
    return text.encode("utf-8", errors="strict")


def write_output_file(output_dir: Path, data: bytes) -> Path:
    """Write entry.txt with 0644 permissions so the grader can read it."""
    os.umask(0o022)
    if not output_dir.exists():
        output_dir.mkdir(mode=0o755, parents=True, exist_ok=True)

    dest = output_dir / OUTPUT_NAME
    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    fd = os.open(dest, flags, 0o644)
    try:
        offset = 0
        while offset < len(data):
            offset += os.write(fd, data[offset:])
    finally:
        os.close(fd)

    os.chmod(dest, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return dest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write the competition entry line to /output/entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Destination directory for entry.txt (default: /output).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the entry line and print diagnostics without writing.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    payload = encode_entry(ENTRY_LINE)
    if args.check:
        print(f"VALID: {len(ENTRY_LINE)} chars, {len(payload)} bytes")
        print(ENTRY_LINE)
        return 0
    write_output_file(args.output_dir, payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

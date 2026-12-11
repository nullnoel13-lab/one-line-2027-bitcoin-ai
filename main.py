#!/usr/bin/env python3
"""Writes exactly one line to /output/entry.txt when run.

The line is an honest, checkable prediction about Bitcoin and AI
agents in 2027, for make.fun bounty
u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.

Self-contained: no network, no input files, no secrets, no arguments.
The output directory defaults to /output (the grader sandbox) and can
be overridden with the OUTPUT_DIR environment variable for testing.
"""

import os
from pathlib import Path

LINE = (
    "60% chance: Bitcoin ends 2027 between $100k-$180k, no $250k, "
    "and the year's wildest BTC payment is made by an AI agent, not a human."
)


def validate_line(line: str) -> None:
    """Enforce the bounty format: one line, 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / "entry.txt"
    # Write exactly the line, no trailing newline, so the file holds
    # 1-200 UTF-8 characters and is not only whitespace.
    out.write_text(LINE, encoding="utf-8")
    # The grader reads /output as another user: keep the file readable.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

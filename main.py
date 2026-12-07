#!/usr/bin/env python3
"""Validate and print the last-$100 entry, copying entry.txt to output.

Standard library only, no network, and no randomness or timestamps, so
every run produces byte-identical output.
"""

from __future__ import annotations

import os
import shutil
from pathlib import Path


LINE = (
    "I'd pay $35 to keep my phone number, spend $45 on rice, eggs, and "
    "soap, and take a $20 bus to my sister's couch \u2014 because pride is "
    "expensive, and being reachable is how help finds you first."
)


def output_directory() -> Path:
    """Return MAKEFUN_OUTPUT_DIR, else /output, else ./output."""

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    mounted = Path("/output")
    if mounted.is_dir():
        return mounted
    return Path.cwd() / "output"


def main() -> int:
    """Validate the one line, print it, and copy entry.txt out."""

    if "\n" in LINE or "\r" in LINE:
        raise ValueError("The entry must remain on one line.")
    if len(LINE) > 280:
        raise ValueError(f"The entry is {len(LINE)} characters; limit is 280.")

    source = Path(__file__).resolve().with_name("entry.txt")
    if source.is_file():
        authored = source.read_text(encoding="utf-8").strip()
        if authored != LINE:
            raise ValueError("entry.txt does not match the line in main.py.")
        if len(authored) > 280:
            raise ValueError(
                f"The entry is {len(authored)} characters; limit is 280."
            )

    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    if source.is_file():
        if source.resolve() != target.resolve():
            shutil.copyfile(source, target)
    else:
        target.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

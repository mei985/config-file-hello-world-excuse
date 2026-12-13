#!/usr/bin/env python3
"""Write a one-line excuse for a 400-line Hello World config file."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Hello was one line; the other 399 were me asking permission from "
    "three frameworks, two environments, and a YAML file that now has feelings."
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return Path(env)
    return Path("/output")


def validated_entry() -> str:
    """Return the entry after checking the competition gate."""
    text = ENTRY.strip()
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be one non-empty line")
    if not 1 <= len(text) <= 300:
        raise ValueError("entry must be 1 to 300 characters")
    # Round-trip through UTF-8 so an encoding problem fails before writing.
    text.encode("utf-8").decode("utf-8")
    return text


def main() -> int:
    text = validated_entry()
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    # Deterministic output: fixed text, UTF-8, and one trailing newline.
    (destination / "entry.txt").write_bytes((text + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

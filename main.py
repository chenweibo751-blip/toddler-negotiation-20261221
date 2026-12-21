#!/usr/bin/env python3
"""Write one toddler negotiation line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I'll eat the peas if they stop looking at me, you read the "
    "dinosaur book twice, and bedtime waits outside like a good boy."
)
CAP = 120


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert 1 <= len(text) <= CAP, len(text)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(f"{len(text)} chars:\n{text}")


if __name__ == "__main__":
    main()

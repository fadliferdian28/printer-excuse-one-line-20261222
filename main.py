#!/usr/bin/env python3
"""Write one printer excuse to the make.fun output directory."""

import os
from pathlib import Path


ENTRY = (
    "I jammed on your boarding pass because you tapped my orange light, "
    "shook Tray 2, then fed me the same crumpled sheet like I wouldn't "
    "recognize my bite marks."
)


def checked_entry() -> str:
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry must be one line of 1 to 160 characters")
    return ENTRY


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        checked_entry() + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()

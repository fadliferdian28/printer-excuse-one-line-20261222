#!/usr/bin/env python3
"""Write one printer excuse to the make.fun output directory."""

import os
from pathlib import Path


ENTRY = (
    "I jammed on your boarding pass because you tapped my orange light, "
    "shook Tray 2, then fed me the same crumpled sheet like I wouldn't "
    "recognize my bite marks."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

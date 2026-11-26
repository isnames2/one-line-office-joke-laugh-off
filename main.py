#!/usr/bin/env python3
"""Write the one-line office joke entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = "I've spent so much time on mute this year that my performance review just says 'great listener.'"
# 96 characters, inside the 1-200 gate; no trailing newline.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write a one-line grilled cheese recipe to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Spread mayo thinly outside 2 sourdough slices; fill with 40g sharp "
    "cheddar + 30g Gruyère grated to edges for frico, cook low in cast "
    "iron 3-4 min/side till deep gold, lid 30s post-flip, rest 1 min."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

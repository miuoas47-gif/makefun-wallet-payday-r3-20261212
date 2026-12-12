#!/usr/bin/env python3
"""Write one honest line from a wallet the day after payday."""

import os
from pathlib import Path


LINE = (
    "Stop patting me for luck: payday yesterday I held $842; "
    "today I'm $6.13, a bobby pin, and the receipt for $835.87 "
    "limited-edition 'investment' sneakers you won't wear in rain."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

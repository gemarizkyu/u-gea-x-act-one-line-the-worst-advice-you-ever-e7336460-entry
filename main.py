#!/usr/bin/env python3
"""Write one confessional line about the worst advice ever followed."""
import os
from pathlib import Path

LINE = (
    "'Fake it till you make it,' my mentor said; I faked knowing Excel "
    "once and became unpaid IT support for six years."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Gate: UTF-8 text of 1 to 140 characters, one line only.
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

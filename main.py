#!/usr/bin/env python3
"""Print the 3 a.m. refactor commit message and write it to entry.txt."""

import os
from pathlib import Path


def main() -> None:
    line = (Path(__file__).resolve().parent / "line.txt").read_text(
        encoding="utf-8"
    ).strip()
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.count(".") == 0, "entry must be one sentence"
    print(line)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()

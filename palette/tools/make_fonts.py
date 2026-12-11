#!/usr/bin/env python3
"""Shrink the two display faces to the glyphs the banner actually draws.

Run once after changing a tagline; the output is committed, so rendering the
banner itself needs no font library at all.

    python palette/tools/make_fonts.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONTS = HERE.parent / "fonts"
LATIN = " !\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~"
PERSIAN = "هر عدد باید از فایل بیاید·،؛"


def subset(source: Path, output: Path, text: str) -> None:
    command = [
        sys.executable, "-m", "fontTools.subset", str(source),
        f"--output-file={output}",
        f"--text={text}",
        "--flavor=woff2",
        "--layout-features=*",
        "--no-hinting",
        "--desubroutinize",
        "--name-IDs=*",
    ]
    subprocess.run(command, check=True)
    print(f"{output.name}: {output.stat().st_size} bytes from {source.name}")


def main() -> int:
    subset(FONTS / "Anton-Regular.woff2", FONTS / "latin-display.woff2", LATIN)
    subset(FONTS / "Vazirmatn-Black.ttf", FONTS / "fa-display.woff2", PERSIAN)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

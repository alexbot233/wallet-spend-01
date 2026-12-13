"""One-line Yelp review from a wallet, entered in a make.fun bounty.

The grader runs this script and reads the single line written to /output/entry.txt.
This file is self-contained: no network, secrets, or data outside this repo.
"""

import os
from pathlib import Path

LINE = (
    'One star: you swore we were "just looking," then panic-bought a $280 air fryer '
    "at 2:07 a.m. to cook groceries we don't own, and now I hide behind an expired coupon "
    "like it's witness protection."
)


def main() -> None:
    # Respect OUT_DIR for local runs; default to /output as the grader expects.
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write UTF-8 with a trailing newline so the grader reads a clean single line.
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""A cat files its complaint.

One grumpy sentence from a house cat about the human who bought
it a fancy bed, destined for /output/entry.txt. The gate wants
1-140 UTF-8 characters on a single line, so that is exactly what
this script produces.
"""

import os
from pathlib import Path

COMPLAINT = "He bought me a $200 bed, then got offended when I slept in the box it came in. I am the box's cat now."

MAX_CHARS = 140
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def file_complaint() -> None:
    if not 1 <= len(COMPLAINT) <= MAX_CHARS or "\n" in COMPLAINT:
        raise ValueError(
            f"complaint must be one line of 1-{MAX_CHARS} characters, "
            f"got {len(COMPLAINT)} characters"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(COMPLAINT, encoding="utf-8")


if __name__ == "__main__":
    file_complaint()

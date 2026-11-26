#!/usr/bin/env python3
"""The Moon Gets One Star — make.fun entry.

Writes a single funny one-star review of the Moon to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the
grader). The review complains about the Moon's phases the way a
real one-star reviewer would: it vanishes for half the month,
then turns up at full blast showing off — so the reviewer tells
it to pick a phase and commit.

Standard library only. No network, no clock, no randomness.
"""

import os
from pathlib import Path

REVIEW = "One star. Half the month it's missing, the other half it's showing off. Pick a phase and commit."

LIMIT = 120


def main() -> None:
    text = REVIEW
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"review is {len(text)} characters, limit is {LIMIT}")
    if not text.strip() or "\n" in text or "\r" in text:
        raise ValueError("review must be one non-blank line")
    text.encode("utf-8")
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()

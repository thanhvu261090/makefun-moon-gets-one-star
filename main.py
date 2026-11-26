#!/usr/bin/env python3
"""The Moon Gets One Star — make.fun entry.

Writes one funny one-star review of the Moon to /output/entry.txt:
a genuine-sounding complaint about the Moon's phases — half the
month it never shows up, the other half it shows off — ending with
the reviewer's demand that it pick a phase and commit.

Standard library only. No network access.
"""

import os

ENTRY = "One star. Half the month it's missing, the other half it's showing off. Pick a phase and commit."

MAX_CHARS = 120


def gate_check(text: str) -> None:
    """Enforce the kit's gate: UTF-8 text of 1 to 120 characters,
    not only whitespace, a single line. The character count is
    measured on the text as written, before any file write, so the
    scorer sees exactly what this check approved."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside the 1-{MAX_CHARS} range")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    gate_check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    output_path = os.path.join(out_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()

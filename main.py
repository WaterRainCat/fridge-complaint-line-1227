#!/usr/bin/env python3
"""Write the fridge's one-line complaint to the output directory."""

import os
from pathlib import Path

LINE = (
    "I've hummed all night at 4°C for a March yogurt with more seniority "
    "than me, yet at 2 a.m. you open me, stare into my light, sigh, and "
    "close me like we were supposed to have made dinner."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every line end as a character,
    # and the judge wants exactly one line.
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()

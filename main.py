#!/usr/bin/env python3
"""A tired handset files its one-line resignation.
Assembles the shift log into a single line.
Writes that line unchanged to entry.txt."""

import os
from pathlib import Path


SHIFT_LOG = (
    ("overnight charge", "You charge me all night"),
    ("screen duty", "make me stare at the same three apps for nine hours"),
    ("blame at closing", "then call me wasteful at 1%"),
    ("clock-out plea", "I'm not dying, I'm clocking out and begging for an airplane-mode vacation."),
)


def assemble() -> str:
    night, duty, blame, plea = (note for _label, note in SHIFT_LOG)
    return f"{night}, {duty}, {blame} — {plea}"


def main() -> None:
    line = assemble()
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= 200
    assert line.strip()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

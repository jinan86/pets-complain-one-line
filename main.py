#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a dog's voice, about its human,
to /output/entry.txt. Stdlib only, no network, fully deterministic.
"""

import os

LINE = (
    "He apologizes to the chair when he bumps into it, then steps on my "
    "tail and walks off like I signed a waiver."
)


def main() -> None:
    # Self-check against the gate: 1-140 chars, single line, not blank.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

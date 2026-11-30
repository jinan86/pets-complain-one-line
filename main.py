#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a pet cat's voice, about its human,
to /output/entry.txt. Standard library only, no network, deterministic.

The line: a cat whose human medicalised its 3 a.m. zoomies and reported
them to the vet. Fresh angle, one specific grievance, no walks/dinner/
vacuum cliche.
"""

import os

ENTRY = "He renamed my 3 a.m. zoomies 'a cry for help' and told the vet."


def main() -> None:
    # Self-check gate: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only white space.
    if not (1 <= len(ENTRY) <= 140):
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-140")
    if not ENTRY.strip():
        raise SystemExit("entry is only white space")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Rejected Olympic Sports entry.

Writes one funny single-line rejected Olympic sport to /output/entry.txt.
No external dependencies; standard library only.
"""

import os

ENTRY = (
    "Synchronised sofa diving: two athletes, one three-seater, "
    "zero splash, full marks if the dog stays asleep."
)


def main() -> None:
    # Gate check: entry must be 1-200 UTF-8 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

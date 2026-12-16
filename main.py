#!/usr/bin/env python3
"""Fixing the Hinge, Not the House.

One calm 3 A.M. outage status line (exactly 140 characters).
Writes the entry to /output/entry.txt, falling back to ./output/entry.txt
when /output is not writable (local runs).
"""
import os

ENTRY = (
    "3 A.M. outage: production is down, but your data is intact "
    "— only the login door is stuck, and we're inside fixing its hinge, not the house."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    for target in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(ENTRY)
            print(f"chars={len(ENTRY)} wrote={target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()

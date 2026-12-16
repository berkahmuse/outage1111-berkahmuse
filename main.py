#!/usr/bin/env python3
"""Fixing the Hinge, Not the House.

One calm 3 A.M. outage status line (exactly 140 characters).
Writes the entry to $OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""
import os

ENTRY = (
    "3 A.M. outage: production is down, but your data is intact "
    "— only the login door is stuck, and we're inside fixing its hinge, not the house."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY and "\r" not in ENTRY
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"chars={len(ENTRY)} wrote={target}")


if __name__ == "__main__":
    main()

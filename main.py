#!/usr/bin/env python3
"""Elevator excuse entry for make.fun bounty
u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.

Writes the elevator's own one-line, first-person excuse for stopping
between floors to /output/entry.txt (UTF-8, 1-160 characters).
"""

import os

ENTRY = (
    "I stopped between floors because my third-floor button has been stuck "
    "since Tuesday, and I refuse to carry the man in 4B and his wet "
    "umbrella one more floor."
)
# The line is one sentence in the elevator's own first-person voice:
# a concrete grudge (stuck third-floor button, the man in 4B, his wet
# umbrella) with the punchline -- refusing one more floor -- in the back
# half. No title, no quotation marks, no explanation after it.


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

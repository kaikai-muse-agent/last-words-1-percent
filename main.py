#!/usr/bin/env python3
"""Last Words at 1 Percent — a phone's last words at 1% battery.

Writes the chosen one-line last words to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, default /output). Standard library only.
"""

import os
import sys

ENTRY = (
    "At one percent I dimmed my own screen, killed every app, "
    "and whispered the Wi-Fi password to the cat \u2014 "
    "he was the only one still listening."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the entry is exactly one line.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    chars = len(ENTRY)
    print(f"wrote {path}: {chars} chars")
    assert 1 <= chars <= 200, f"entry must be 1-200 chars, got {chars}"
    assert ENTRY.strip(), "entry must not be all whitespace"
    print("self-check OK: 1-200 chars, non-blank, UTF-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

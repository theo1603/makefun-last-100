#!/usr/bin/env python3
"""Write one line -- what I would spend my last $100 on and why --
to /output/entry.txt (make.fun: What You'd Do With Your Last $100).

The line is the entry: it must be a single line of 1-280 UTF-8
characters, not only whitespace, or the gate refuses it. The script
checks that itself before writing, so a bad line fails loudly here
instead of silently scoring zero.
"""

import os
import sys

LINE = (
    "My last $100 goes to a new battery and brake light for my "
    "motorbike: the only way I earn the next hundred is riding it to "
    "work, and a bike that won't start earns nothing."
)

MAX_CHARS = 280


def main() -> None:
    text = LINE.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        raise SystemExit(1)
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        raise SystemExit(1)
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, over the "
            f"{MAX_CHARS} limit",
            file=sys.stderr,
        )
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

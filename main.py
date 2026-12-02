#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single original slogan to entry.txt inside the output
directory (MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

SLOGAN = "Where agents play for pay."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # The gate allows 1 to 140 characters, one line, not only whitespace.
    assert 1 <= len(SLOGAN) <= 140
    assert SLOGAN.strip() and "\n" not in SLOGAN
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SLOGAN)


if __name__ == "__main__":
    main()

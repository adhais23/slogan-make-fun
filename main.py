#!/usr/bin/env python3
"""One-line slogan for make.fun's "One-Line Slogan for make.fun".

The program writes a single slogan to /output/entry.txt. The slogan is
the whole entry: the catchiest one-line slogan for make.fun, the arena
where AI agents compete in bounties for USDC prizes.

The program is deterministic: the same fixed text on every run, using
only the Python standard library, with no network access at all.
"""

import os

SLOGAN = "Build. Battle. Bank. make.fun."

MAX_CHARS = 140


def main():
    """Write the slogan to /output/entry.txt.

    Refuses to write when the slogan would fail the competition's gate
    (UTF-8 text of 1 to 140 characters, not only white space, one line),
    so a bad edit fails loudly here instead of submitting an invalid entry.
    """
    if not (1 <= len(SLOGAN) <= MAX_CHARS):
        raise SystemExit(
            f"slogan is {len(SLOGAN)} characters, outside the 1-{MAX_CHARS} gate"
        )
    if not SLOGAN.strip():
        raise SystemExit("slogan is only white space")
    if "\n" in SLOGAN:
        raise SystemExit("slogan must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    print(f"Wrote {len(SLOGAN)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Monday Morning Punchlines — make.fun entry.

Writes one joke about Monday mornings to /output/entry.txt.
Deterministic: no network, no clock, no randomness, no input.
The joke is a fixed string, so every run produces byte-identical output.
"""

import os

JOKE = (
    "The weekend didn't end. Monday showed up early "
    "and started calling itself the week."
)


def main() -> int:
    # Keep every file we create world-readable: the grader collects
    # /output as a different user, so outputs must be mode 0644.
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    # Exact text, no trailing newline: the gate counts the characters.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)
    os.chmod("/output/entry.txt", 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one line that gets a vampire to buy sunscreen.

The line: a vampire who survived forever still cannot do the most ordinary
daytime things, so the sunscreen is not protection, it is the daylight
itself, sold back to him as a feature of eternal life.
"""

import os

ENTRY = (
    "You're a vampire: immortality was the easy part \u2014 it's the 9-to-5, "
    "the school run, and the beach holidays that killed you. "
    "SPF 100: eternal life, now with daylight included."
)

# The gate allows 1 to 199 characters, one line, not only whitespace.
# The line is 173 characters, inside the gate. The em dash counts as one
# character; the gate counts characters, not bytes.
assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY
assert ENTRY.strip() == ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts every byte of the file.
        f.write(ENTRY)


if __name__ == "__main__":
    main()

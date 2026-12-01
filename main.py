#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

The phone's last words at 1% battery, written to /output/entry.txt.

Chosen line (after comparing three candidates):
    I held 1% longer than your New Year's resolutions did.

Why this one: the dying phone brags instead of begging — no charger
pleading, no promise to be good next time. The 1% itself is the joke's
subject (the battery "held" longer than the owner's resolutions), so the
line only works as a phone's last words at 1%, and it lands in one
tight breath with a specific, petty, very phone-like voice.
"""

import os

ENTRY = "I held 1% longer than your New Year's resolutions did."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the gate before writing: one line, 1-200 characters,
    # not only whitespace. Fail loudly instead of shipping an
    # invalid entry.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one non-blank line"
    os.makedirs("/output", exist_ok=True)
    # Write exactly the line, no trailing newline: the gate counts the
    # file's characters, so the file must be the line and nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()

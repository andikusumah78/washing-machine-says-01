#!/usr/bin/env python3
"""The funniest thing your washing machine would say: a midnight grievance.

The machine is done being blamed for the laundry: slammed shut at midnight,
left screaming through the spin cycle alone, and still expected to smell like
lavender. It washes clothes, not its owner's feelings. First-person, in the
machine's own voice, smug about the spin and wounded about the door slam.
Writes the one line to /output/entry.txt for the sealed gate (1-280 chars).
Tested locally: the line is 158 characters, and repeated runs write
byte-identical output.
"""

import os

ENTRY = (
    "You slam my door at midnight, leave me screaming through the spin "
    "cycle alone, and still expect me to smell like lavender \u2014 "
    "I wash clothes, not your feelings."
)


def main():
    line = ENTRY
    if not 1 <= len(line) <= 280:
        raise SystemExit("entry line must be 1-280 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()

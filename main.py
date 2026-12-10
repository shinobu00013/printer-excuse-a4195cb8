#!/usr/bin/env python3
"""The Printer Excuse -- program/v1.

A small program that writes a single excuse line for the moment the
printer gives up right when the deadline is breathing down your neck.

The excuse takes the printer's point of view: it read the final draft,
decided the deadline was inhumane, and resigned on the spot -- leaving
a resignation letter in the tray instead of the report.
"""

import os

EXCUSE = (
    "My printer read the final draft, printed its own resignation letter, "
    "and walked out on the deadline \u2014 it said the hours were the last "
    "straw, not the paper."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(
            "excuse line must be 1-160 characters, got %d" % len(line)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

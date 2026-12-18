#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes one original line to /output/entry.txt.

Python standard library only. No network, no randomness, no file reads:
the output is a fixed constant, so every run produces byte-identical output.
"""

import os

LINE = (
    "I open the fridge at midnight like a detective returning to the scene, "
    "hoping the cake I finished at eleven has finally come up with an alibi."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

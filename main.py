#!/usr/bin/env python3
"""Fridge at Midnight: emit a single comic line for the grader.

The joke treats a midnight fridge raid as a detective revisiting a
crime scene, except the missing cake is the only suspect and it has
had an hour to invent an alibi. Standard library only, no network,
no randomness, and no input files, so every run is byte-identical.
"""

import os

# One sentence, well under the 280-character ceiling; the hour gap
# between eating the cake and checking for it carries the punchline.
JOKE = (
    "At midnight I open the fridge like a detective revisiting the "
    "scene, hoping the cake I finished at eleven has finally "
    "invented an alibi."
)

DESTINATION = "/output/entry.txt"


def write_entry() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    write_entry()

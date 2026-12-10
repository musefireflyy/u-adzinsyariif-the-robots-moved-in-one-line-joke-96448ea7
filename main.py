#!/usr/bin/env python3
"""The Robots Moved In: one single-line joke.

The program writes exactly one line about robots quietly taking over
everyday life to /output/entry.txt, where the sealed scorer reads it.
"""

import os

# The twist is the vacuum's surrender: it no longer fights the mess,
# it routes around it, the way a tired flatmate would.
JOKE = (
    "My robot vacuum has started cleaning around my mess instead of "
    "through it \u2014 even the machine has given up on me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()

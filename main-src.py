#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — entry program.

Writes the plant's single text message to /output/entry.txt.
Deterministic: the same bytes on every run, no input, no network,
no clock, no randomness. One line, 18 words, 110 characters:
inside the sponsor's 20-word cap and the gate's 1-140 characters.
"""

import os

TEXT = (
    "Day seven, no water. I counted: forty-one leaves, "
    "zero glasses of water, one plant currently writing its will."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

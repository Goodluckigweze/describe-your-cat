#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing Pickles, a black cat, to /output/entry.txt.
Pure standard library, no input, no network.
"""

import os

ENTRY = (
    "My cat Pickles eats one frond of my fern every night "
    "at 3:12 a.m., then sits on the bare stem and stares at me "
    "like I did it. She keeps a list of the 214 nights I lay "
    "awake watching, under the couch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

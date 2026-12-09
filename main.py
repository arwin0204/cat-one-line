#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing one unmistakable cat to /output/entry.txt.
Deterministic: constant string literal, no randomness, time, network or input.
"""

import os

ENTRY = "Milo, my fat orange tabby, wakes me at 4 a.m. by sitting on my face, murders the basil plant, then claims the chair I was just about to sit in."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

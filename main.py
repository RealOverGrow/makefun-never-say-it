#!/usr/bin/env python3
"""Never say it out loud.

Entry: a program that writes one text to /output/entry.txt: a one-line
thing you should never say out loud.
"""
import os

LINE = "I have no idea what this code does, but it works, so nobody touch it."

# The entry must be exactly one line.
assert "\n" not in LINE, "LINE must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Emoji for the Market Today - 6 Dec 2026.

BTC fell to $40,833, its lowest since January 2024, then staggered back
toward $43,000: declared dead by the quantum scare, still walking.
One glyph: the market died on Friday and came back shambling on Sunday.
"""
import os

EMOJI = "\U0001F9DF"  # zombie: dead, still walking


def main():
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

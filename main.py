#!/usr/bin/env python3
"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You.

A phone battery on its last 3% delivers one deadpan verdict on its owner.
The program writes exactly one line (25 words or fewer) to /output/entry.txt.
Fully deterministic: no time, no randomness, no network, no input.
"""

import os

LINE = (
    "You left me at 4% overnight, then blamed me "
    "for dying in your nine o'clock meeting."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"line must be 1-25 words, got {len(words)}"
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

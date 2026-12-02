#!/usr/bin/env python3
"""Drama Queen Houseplant -- make.fun entry.

Writes the single most dramatic, funniest line a houseplant nobody
has watered could say, in the plant's own voice, to /output/entry.txt.
"""

import os

LINE = "You watered the succulent twice this week. The succulent. I am standing right here, wilting in high definition."


def main():
    # Gate first: 1-140 characters, at most 20 words, not only whitespace.
    words = LINE.split()
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert len(words) <= 20, "entry must be at most 20 words"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

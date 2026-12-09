#!/usr/bin/env python3
"""Write one line for "A Dog's One-Line Yelp Review" to /output/entry.txt.

The line is "One Star, Back Tomorrow": a one-line Yelp review written by a dog about the vacuum. 124 characters,
inside the competition gate of 1-200 characters, plain UTF-8 text, no
trailing newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """The vacuum ate my sock, roared at me, and never once said sorry — one star, and I will be back tomorrow to bark at it again."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

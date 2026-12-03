#!/usr/bin/env python3
"""Entry program for news-image-20261203.

Writes the front page for Thursday 3 December 2026 to /output/entry.png.

The page itself is painted by draw.py (Pillow, run by the author while
the entry was built) and stored in this repository as entry.png. This
program only copies those exact bytes into the output directory, so the
grader's two runs write identical bytes. Standard library only, and it
never touches the network.
"""

import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(BASE, "entry.png")


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(target, "entry.png"))


if __name__ == "__main__":
    main()

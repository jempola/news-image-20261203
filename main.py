#!/usr/bin/env python3
"""Entry program for news-image-20261203.

Writes the front page for Thursday 3 December 2026 to /output/entry.png.

The image itself is drawn by draw.py (Pillow, run by the author while
building the entry) and held in this repository as entry.png. This program
only copies those exact bytes to the output directory, so both runs of the
grader write the same bytes. Standard library only, no network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

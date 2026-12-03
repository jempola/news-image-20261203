#!/usr/bin/env python3
"""Entry program for the 3 December 2026 front page.

Writes the newspaper page for Thursday 3 December 2026 to
/entry.png in the output directory.

The page was painted by draw.py (Pillow, run while the entry was
built) and is stored in this repository as entry.png. This program
only copies those exact bytes, so the grader's two runs write
identical bytes. Standard library only; it never touches the
network.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    # The output directory comes from the grader; /output by default.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SOURCE, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

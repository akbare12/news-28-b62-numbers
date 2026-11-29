#!/usr/bin/env python3
"""NEWS-28 b62 entry point (standard library only).

The grader runs with the standard library only, so this script only copies
the pre-rendered entry.png (built by gen.py at build time) into the output
directory the grader provides via MAKEFUN_OUTPUT_DIR.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
DST = os.path.join(DST_DIR, "entry.png")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST)


if __name__ == "__main__":
    main()

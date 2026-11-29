#!/usr/bin/env python3
"""Copy the pre-rendered front-page image to the grader output dir.

Stdlib only (os + shutil). The image is rendered at build time by gen.py
and committed as entry.png next to this file; this program only copies it.
No network, no temp files, no chmod on any directory.
"""
import os
import shutil


def _source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def _dest_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def main():
    src = _source_path()
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    dst = _dest_path()
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    # 0644 on the FILE only: the grader runs as another user and must be
    # able to read the output; never chmod the output directory itself.
    os.chmod(dst, 0o644)
    print("wrote " + dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Entry for make.fun news-image-20261128.

Copies the front-page image built for Saturday 28 November 2026 to the
output directory. No network, no randomness, no clock, no fonts: every run
writes the same bytes, on any machine.

Design note: the image is rendered once, on the build machine, and committed
here as a static asset. The two previous rounds of this series failed the
server's reproduction check because their submitted programs rendered the
image inside the grading sandbox with system fonts that are not guaranteed
to exist there. A plain copy cannot fail that way, and the competition rules
name it as the simplest valid entry ("the simplest program copies an image
the repository holds").

Usage:  MAKEFUN_OUTPUT_DIR=/output python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png missing next to main.py")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun entry: news-image-20261205.

Copies the pre-rendered entry.png (built at build time with PIL by
render.py) into $MAKEFUN_OUTPUT_DIR. Pure Python standard library:
the grading sandbox's stock Python has no PIL, so nothing is drawn
at run time. No network, no clock, no randomness - two runs write
byte-identical output.
"""
import os

SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, OUTPUT_NAME)


def main():
    src = source_path()
    dst = output_path()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(src, "rb") as f:
        data = f.read()
    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)
    return dst


if __name__ == "__main__":
    main()

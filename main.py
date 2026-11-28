#!/usr/bin/env python3
"""Entrypoint for news-image-20261128 (The World Line, @zorogoblok).

Copies the pre-rendered entry.png into $MAKEFUN_OUTPUT_DIR after checking
it is a whole 1024x1024 PNG of at most 1 MiB. Standard library only: the
grader runs this in a bare python3.13 image with no third-party packages,
so it must not import PIL or anything outside the stdlib.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def read_png_size(path):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    if not os.path.isfile(SRC):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit", file=sys.stderr)
        return 1
    width, height = read_png_size(SRC)
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1
    # Whole-image check: a valid PNG ends with the 12-byte IEND chunk.
    with open(SRC, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        if fh.read(12) != b"\x00\x00\x00\x00IEND\xaeB`\x82":
            print("entry.png is truncated (no IEND chunk)", file=sys.stderr)
            return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))
    print(f"wrote entry.png ({size} bytes, 1024x1024) to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

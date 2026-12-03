#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

The entry picture is kitten.png in this repo: a tiny cream-and-ginger
kitten with huge amber eyes tucked inside a chunky knitted mitten, one
pink paw over the cuff, snowflakes drifting past a frosted window.

Running this program delivers the picture to the make.fun output
directory as entry.png (a whole PNG, 1024x683, under the 1 MiB gate),
prints the entry line, and writes that same line to entry.txt so the
judge has text to compare alongside the image.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "kitten.png")

DESCRIPTION = (
    "A tiny cream-and-ginger kitten with huge amber eyes tucked inside "
    "a chunky knitted mitten, one pink paw over the cuff, snowflakes "
    "drifting past a frosted window."
)

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_dimensions(path):
    """Read width/height from a PNG IHDR chunk using only the stdlib."""
    with open(path, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("missing PNG IHDR chunk")
    if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        raise ValueError("PNG is truncated: missing IEND chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)

    entry_png = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE_IMAGE, entry_png)

    size = os.path.getsize(entry_png)
    width, height = png_dimensions(entry_png)
    if size > MAX_BYTES:
        sys.exit(f"entry.png is {size} bytes, over the 1 MiB gate")
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit(f"entry.png is {width}x{height}, over the 1024px gate")

    line = f"kitten.png - {DESCRIPTION}"
    print(line)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"Wrote {entry_png} ({width}x{height}, {size} bytes) and entry.txt")


if __name__ == "__main__":
    main()

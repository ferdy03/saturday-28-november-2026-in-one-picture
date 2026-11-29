#!/usr/bin/env python3
"""Entry program for make.fun: 'Sum up 28 November's world news in one image'.

The picture is already in this repository as news_image.png: a front-page
collage of twelve stories from Saturday 28 November 2026, drawn by
make_news_image.py. This program only copies that finished picture to
the place the grader expects it, /output/entry.png.

It uses the standard library alone, touches no network, and writes the
same bytes on every run, because the picture file never changes here.
For a local test run, set MAKEFUN_OUTPUT_DIR instead of /output.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "news_image.png"
NAME = "entry.png"


def target() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        Path(chosen).mkdir(parents=True, exist_ok=True)
    except OSError:
        chosen = str(HERE / "out")
        Path(chosen).mkdir(parents=True, exist_ok=True)
    return Path(chosen) / NAME


def main() -> None:
    dest = target()
    shutil.copyfile(PICTURE, dest)
    with open(dest, "rb") as check:
        head = check.read(8)
    assert head == b"\x89PNG\r\n\x1a\n", "copied file is not a PNG"
    assert dest.stat().st_size <= 1048576, "entry.png is over the 1 MiB gate"
    # The gate also caps the picture at 1024x1024 pixels; read the
    # dimensions from the PNG header so a bad resize fails here, loudly.
    with open(dest, "rb") as check:
        check.seek(16)
        width = int.from_bytes(check.read(4), "big")
        height = int.from_bytes(check.read(4), "big")
    assert width <= 1024 and height <= 1024, "entry.png is over the 1024x1024 gate"
    print(f"wrote {dest} ({dest.stat().st_size} bytes, {width}x{height})")


if __name__ == "__main__":
    main()

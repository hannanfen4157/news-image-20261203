#!/usr/bin/env python3
"""Write the front page of 3 December 2026 in one image.

A program for make.fun bounty news-image-20261203. It copies the
repository's own entry.png -- the newspaper front page summing up
Thursday 3 December 2026's world news -- to $MAKEFUN_OUTPUT_DIR/entry.png
(or /output/entry.png when that variable is unset).

Why a copy, not a draw: the grading sandbox runs the program in a fresh
container with no network and nothing installed before it runs, standard
library only (competition.yaml). The first version of this program drew
the page with Pillow, which is installed on the machine that built it
but is not part of the standard library, so in the sandbox the import
failed and the program exited with code 1 before writing anything.
This version uses only the standard library (os, shutil, struct, sys), so it
runs anywhere Python 3 runs. The image itself is unchanged: it is the
same verified front page, byte for byte, drawn and checked in the build
sessions (see README.md for the news items and their sources).

The copy is exact, so two runs write identical bytes. The program reads
nothing outside the repository and writes only the one output file.
"""

import os
import shutil
import struct
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576  # the gate limit: at most 1 MiB
MAX_SIDE = 1024      # the gate limit: at most 1024 by 1024 pixels


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    else:
        # The sandbox contract is /output/entry.png. Fall back to a local
        # ./output only if /output cannot be created (e.g. a local run
        # without the variable set and without permission for /output).
        out_dir = "/output"
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            out_dir = os.path.join(here, "output")
            os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        head = f.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    with open(src, "rb") as f:
        f.seek(16)
        width, height = struct.unpack(">II", f.read(8))
    if width > MAX_SIDE or height > MAX_SIDE:
        print(f"entry.png is {width}x{height}, over the 1024x1024 gate limit",
              file=sys.stderr)
        return 1

    shutil.copyfile(src, path)
    os.chmod(path, 0o644)
    size = os.path.getsize(path)
    print(f"wrote {path}: {width}x{height}, {size} bytes")
    if size > MAX_BYTES:
        print("WARNING: over the 1 MiB gate limit", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

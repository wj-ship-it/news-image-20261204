#!/usr/bin/env python3
"""Entry point for the news-image-20261204 bounty.

Copies the pre-rendered front page (news-frontpage.png, shipped in this
repository) to $MAKEFUN_OUTPUT_DIR/entry.png. Standard library only, no
network, no image work at run time: the bytes written are exactly the
bytes of the shipped image, so two runs write identical output.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "news-frontpage.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.png"
    else:
        target = HERE / "output.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

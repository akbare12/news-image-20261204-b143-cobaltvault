#!/usr/bin/env python3
"""Copy the Cobalt Vault front page (Friday 4 December 2026) to the output.

Standard library only: the image is rendered at build time by gen.py and
shipped in the repository as entry.png.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

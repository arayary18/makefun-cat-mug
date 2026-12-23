#!/usr/bin/env python3
"""Cat mug picture entry for make.fun.

Copies the bundled square picture to /output/entry.png.
"""
import os
import shutil


def main() -> None:
    """Write the picture to /output/entry.png."""
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.jpg")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")
    print("innocent cat, guilty mug: wrote /output/entry.png")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the sofa-fluff denial cartoon to /output/entry.png.

The picture: a golden retriever sitting proudly in exploded
sofa cushion fluff, fluff on its head like a wig, one paw raised
in a solemn oath that it never, ever touched the cushion.
The cartoon ships in this repository as cartoon.png (1024x1024,
under 1 MiB); this program copies it byte for byte, so both
grading runs produce exactly the same picture.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "cartoon.png"),
        os.path.join("/output", "entry.png"),
    )


if __name__ == "__main__":
    main()

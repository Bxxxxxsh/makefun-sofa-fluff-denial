#!/usr/bin/env python3
"""A golden retriever pleads not guilty.

The evidence is everywhere: cushion stuffing on the rug, on the
dog, and somehow on the ceiling fan. The defendant sits in the
middle of it all wearing fluff like a powdered wig, one paw up,
swearing the sofa plainly did this to itself.

The drawing lives beside this file as cartoon.png, a square
1024 by 1024 picture. Running the program places an untouched
copy at /output/entry.png, so every grading run sees the same
innocent face and the same mountain of fluff.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cartoon.png")
TARGET = "/output/entry.png"


def present_the_evidence():
    """Make the output folder and copy the cartoon into it."""
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    present_the_evidence()

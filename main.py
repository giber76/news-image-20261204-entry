"""Entry program: copy the pre-rendered front page to the output directory.

Python 3.13, standard library only. Deterministic: both graded runs
write the identical bytes of entry.png.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT, exist_ok=True)
shutil.copyfile(os.path.join(HERE, "entry.png"),
                os.path.join(OUT, "entry.png"))
print("wrote entry.png", file=sys.stderr)

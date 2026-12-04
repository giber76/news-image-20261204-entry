#!/usr/bin/env python3.13
"""Copy the pre-rendered entry.png into the grader output directory.

Stdlib only: the grader runs with no third-party packages installed,
so this program does nothing but copy the image that already sits
beside it in the repository, byte for byte.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()

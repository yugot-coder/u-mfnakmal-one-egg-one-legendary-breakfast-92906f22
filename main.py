#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast -- make.fun entry (program/v1).

Writes the entry image to /output/entry.png.

The image is a photorealistic plate: exactly one sunny-side-up egg with a
glossy unbroken yolk, cradled in a golden crispy potato-rosti nest, with
two buttered toast soldiers, halved cherry tomatoes, chives and flaky salt
on a white plate -- one egg stretched by plain kitchen ingredients into a
breakfast worth sitting down for. It ships in this repository as entry.png
(768x768, under the 1 MiB gate); this program copies it byte-for-byte to
the output path. Standard library only: nothing is installed at grade time.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGE = HERE / "entry.png"
OUTPUT_NAME = "entry.png"


def output_dir() -> Path:
    """The harness output directory, with a local fallback for dev runs."""
    preferred = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def main() -> None:
    shutil.copyfile(IMAGE, output_dir() / OUTPUT_NAME)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""List image files and basic metadata. This script performs no OCR."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError as exc:  # pragma: no cover
    raise SystemExit("Pillow is required: python -m pip install Pillow") from exc

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".tif", ".tiff", ".bmp", ".heic"}


def natural_key(path: Path) -> list[object]:
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r"(\d+)", path.name)]


def orientation(width: int, height: int) -> str:
    if width == height:
        return "square"
    return "portrait" if height > width else "landscape"


def main() -> int:
    parser = argparse.ArgumentParser(description="Inventory images without OCR.")
    parser.add_argument("directory", type=Path, help="Directory containing images")
    parser.add_argument("--recursive", action="store_true", help="Scan subdirectories")
    args = parser.parse_args()

    directory = args.directory.expanduser().resolve()
    if not directory.is_dir():
        print(f"Not a directory: {directory}", file=sys.stderr)
        return 2

    iterator = directory.rglob("*") if args.recursive else directory.iterdir()
    files = sorted(
        (p for p in iterator if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS),
        key=natural_key,
    )

    print("index\tfilename\twidth\theight\torientation\tmode\tbytes")
    errors = 0
    for index, path in enumerate(files, start=1):
        try:
            with Image.open(path) as img:
                width, height = img.size
                mode = img.mode
            print(
                f"{index}\t{path.relative_to(directory)}\t{width}\t{height}\t"
                f"{orientation(width, height)}\t{mode}\t{path.stat().st_size}"
            )
        except Exception as exc:  # noqa: BLE001
            errors += 1
            print(f"{index}\t{path.relative_to(directory)}\tERROR: {exc}", file=sys.stderr)

    print(f"\nTotal images: {len(files)}")
    if errors:
        print(f"Unreadable images: {errors}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

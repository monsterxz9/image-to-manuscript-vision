#!/usr/bin/env python3
"""Report text counts, page markers, and unresolved transcription markers. No OCR."""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
PAGE_MARKER_RE = re.compile(r"<!--\s*PAGE:\s*(.*?)\s*-->")
UNCERTAINTY_RE = re.compile(r"〔(?:无法辨认|疑似：.*?|裁切缺字|页序待确认|原文疑误).*?〕")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check a manuscript without OCR.")
    parser.add_argument("file", type=Path, help="UTF-8 TXT or Markdown file")
    args = parser.parse_args()

    path = args.file.expanduser().resolve()
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    text = path.read_text(encoding="utf-8")
    page_markers = PAGE_MARKER_RE.findall(text)
    uncertainties = UNCERTAINTY_RE.findall(text)
    cjk_count = len(CJK_RE.findall(text))
    non_whitespace = len(re.sub(r"\s+", "", text))
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    duplicate_paragraphs = [p for p, count in Counter(paragraphs).items() if count > 1 and len(p) >= 30]

    print(f"File: {path}")
    print(f"Characters excluding whitespace: {non_whitespace}")
    print(f"CJK characters: {cjk_count}")
    print(f"Paragraphs: {len(paragraphs)}")
    print(f"Page markers: {len(page_markers)}")
    print(f"Uncertainty markers: {len(uncertainties)}")
    print(f"Repeated long paragraphs: {len(duplicate_paragraphs)}")

    if page_markers:
        duplicates = [name for name, count in Counter(page_markers).items() if count > 1]
        print(f"Duplicate page markers: {len(duplicates)}")
        for name in duplicates[:20]:
            print(f"  - {name}")

    if uncertainties:
        print("\nUncertainty markers:")
        for item in uncertainties[:100]:
            print(f"  - {item}")
        if len(uncertainties) > 100:
            print(f"  ... and {len(uncertainties) - 100} more")

    if duplicate_paragraphs:
        print("\nPotential repeated paragraphs (first 5):")
        for paragraph in duplicate_paragraphs[:5]:
            preview = paragraph.replace("\n", " ")[:120]
            print(f"  - {preview}...")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

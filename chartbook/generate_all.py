#!/usr/bin/env python3
"""Generate all CA Inter Audit chart-book chapter PDFs."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from chartbook.engine.builder import build_chapter_pdf

OUT_DIR = Path.home() / "Desktop" / "CA Rishabh Jain"
AUTHOR = "CA Inter Audit — Chart Book (ICAI SM)"

CHAPTERS = list(range(1, 12))


def main(only: list[int] | None = None):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    targets = only or CHAPTERS
    results = []
    for n in targets:
        mod = importlib.import_module(f"chartbook.content.ch{n}")
        charts = mod.get_charts()
        title = mod.CHAPTER_TITLE
        safe = title.replace("/", "-").replace(":", "-")
        out = OUT_DIR / f"Ch{n:02d} - {safe}.pdf"
        path = build_chapter_pdf(
            out,
            chapter_no=mod.CHAPTER_NO,
            chapter_title=title,
            charts=charts,
            author=AUTHOR,
        )
        # page count
        import pymupdf as fitz

        pages = fitz.open(path).page_count
        print(f"OK  {path.name}  ({pages} pages, {len(charts)} charts)")
        results.append((path, pages, len(charts)))
    return results


if __name__ == "__main__":
    only = [int(x) for x in sys.argv[1:]] or None
    main(only)

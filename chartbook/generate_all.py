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
ARTIFACTS = Path("/opt/cursor/artifacts")
AUTHOR = "CA Inter Audit — Chart Book (ICAI SM)"

CHAPTERS = list(range(1, 12))


def main(only: list[int] | None = None, revised: bool = False):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    targets = only or CHAPTERS
    results = []
    for n in targets:
        mod = importlib.import_module(f"chartbook.content.ch{n}")
        # force reload so edits are picked up
        importlib.reload(mod)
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
        import pymupdf as fitz

        pages = fitz.open(path).page_count
        if revised:
            art = ARTIFACTS / f"Audit Chart Book - Chapter {n:02d} (Revised).pdf"
            art.write_bytes(path.read_bytes())
            print(f"OK  {art.name}  ({pages} pages, {len(charts)} charts)")
            results.append((art, pages, len(charts)))
        else:
            print(f"OK  {path.name}  ({pages} pages, {len(charts)} charts)")
            results.append((path, pages, len(charts)))
    return results


if __name__ == "__main__":
    args = sys.argv[1:]
    revised = False
    if "--revised" in args:
        revised = True
        args = [a for a in args if a != "--revised"]
    only = [int(x) for x in args] or None
    main(only, revised=revised)

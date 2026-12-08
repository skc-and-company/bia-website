"""Assemble ChartPages into a chapter PDF with dense A4 packing."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

from reportlab.pdfgen import canvas

from . import page as pg
from .charts import ChartPage, render_chart_body
from .style import PAGE_H, PAGE_W, register_fonts


def build_chapter_pdf(
    out_path: str | Path,
    chapter_no: int,
    chapter_title: str,
    charts: Iterable[ChartPage | list[ChartPage]],
    author: str = "CA Rishabh Jain Style Chart Book",
) -> Path:
    """
    Pack charts onto A4 pages. Flattens nested lists, then flows charts
    onto pages, starting a new page when remaining space is tight.
    """
    register_fonts()
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(out_path), pagesize=(PAGE_W, PAGE_H))
    header = f"Ch. {chapter_no} : {chapter_title}"
    page_idx = 0

    # Flatten
    flat: list[ChartPage] = []
    for block in charts:
        if isinstance(block, list):
            flat.extend(block)
        else:
            flat.append(block)

    def new_page():
        nonlocal page_idx
        if page_idx > 0:
            c.showPage()
        page_idx += 1
        pg.draw_ruled_background(c)
        pg.draw_header(c, header)
        pg.draw_footer(c, author, f"{chapter_no}.{page_idx}")
        return pg.content_top()

    y = new_page()
    for chart in flat:
        # Reserve space heuristic by kind
        need = {
            "overview": 280,
            "cascade": 200,
            "bilateral": 180,
            "hub": 240,
            "chain": 160,
            "points": 140,
            "split": 180,
            "table": 220,
            "report": 320,
        }.get(chart.kind, 160)
        if chart.title:
            need += 30
        if y - need < pg.content_bottom() + 10:
            y = new_page()

        y = render_chart_body(c, chart, y)
        y -= 14  # gap between charts on same page

        if y < pg.content_bottom() + 40:
            # next chart will force new page
            pass

    c.save()
    return out_path

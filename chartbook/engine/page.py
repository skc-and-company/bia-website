"""A4 page chrome: ruled paper, header, footer — RJ demo style."""

from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

from .style import (
    FONT_BOLD,
    FONT_REG,
    HEADER_BG_RGB,
    MARGIN_B,
    MARGIN_L,
    MARGIN_R,
    MARGIN_RED_RGB,
    MARGIN_T,
    ORANGE_RGB,
    PAGE_H,
    PAGE_W,
    RULE_RGB,
)


def draw_ruled_background(c: canvas.Canvas):
    """Light blue horizontal rules + red left margin line."""
    c.setStrokeColorRGB(*(x / 255 for x in RULE_RGB))
    c.setLineWidth(0.4)
    y = PAGE_H - 70
    while y > 55:
        c.line(28, y, PAGE_W - 22, y)
        y -= 18

    # Red margin line
    c.setStrokeColorRGB(*(x / 255 for x in MARGIN_RED_RGB))
    c.setLineWidth(1.1)
    c.line(48, 55, 48, PAGE_H - 62)

    # Soft orange outer border
    c.setStrokeColorRGB(*(x / 255 for x in ORANGE_RGB))
    c.setLineWidth(2.2)
    c.roundRect(14, 14, PAGE_W - 28, PAGE_H - 28, 6, stroke=1, fill=0)


def draw_header(c: canvas.Canvas, chapter_title: str):
    c.setFillColorRGB(*(x / 255 for x in HEADER_BG_RGB))
    c.roundRect(22, PAGE_H - 48, PAGE_W - 44, 28, 4, stroke=0, fill=1)
    # Orange accent tabs
    c.setFillColorRGB(*(x / 255 for x in ORANGE_RGB))
    c.rect(22, PAGE_H - 52, 28, 5, stroke=0, fill=1)
    c.rect(PAGE_W - 50, PAGE_H - 52, 28, 5, stroke=0, fill=1)

    c.setFillColorRGB(1, 1, 1)
    c.setFont(FONT_BOLD, 11)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 38, chapter_title)


def draw_footer(c: canvas.Canvas, author: str, page_label: str):
    c.setFillColorRGB(*(x / 255 for x in HEADER_BG_RGB))
    c.roundRect(22, 22, PAGE_W - 44, 26, 4, stroke=0, fill=1)
    c.setFillColorRGB(*(x / 255 for x in ORANGE_RGB))
    c.rect(22, 47, 28, 5, stroke=0, fill=1)
    c.rect(PAGE_W - 50, 47, 28, 5, stroke=0, fill=1)

    c.setFillColorRGB(1, 1, 1)
    c.setFont(FONT_BOLD, 10)
    c.drawString(34, 31, author)
    c.setFont(FONT_REG, 10)
    c.drawRightString(PAGE_W - 34, 31, page_label)


def content_top() -> float:
    return PAGE_H - MARGIN_T


def content_bottom() -> float:
    return MARGIN_B


def content_left() -> float:
    return MARGIN_L + 18  # past red margin


def content_right() -> float:
    return PAGE_W - MARGIN_R

"""Flowchart drawing primitives for CA chart book pages."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from reportlab.pdfgen import canvas

from . import page as pg
from .style import (
    BOX_BORDER,
    BOX_FILL,
    CIRCLE_COLORS,
    FONT_BOLD,
    FONT_REG,
    INK_RGB,
    NAVY_RGB,
    ORANGE_RGB,
    PAGE_W,
    PEACH_RGB,
    RED_RGB,
    TEAL,
    YELLOW_BOX,
)
from .textutil import draw_rich_paragraph, wrap_rich


def _rgb(t):
    if max(t) > 1:
        return tuple(x / 255 for x in t)
    return t


def draw_arrow(c: canvas.Canvas, x1, y1, x2, y2, color=(90, 90, 90), width=1.2):
    c.setStrokeColorRGB(*_rgb(color))
    c.setFillColorRGB(*_rgb(color))
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)
    # arrow head
    import math

    ang = math.atan2(y2 - y1, x2 - x1)
    size = 5
    a1 = ang + math.pi * 0.85
    a2 = ang - math.pi * 0.85
    c.line(x2, y2, x2 + size * math.cos(a1), y2 + size * math.sin(a1))
    c.line(x2, y2, x2 + size * math.cos(a2), y2 + size * math.sin(a2))


def draw_box(
    c: canvas.Canvas,
    x: float,
    y_top: float,
    w: float,
    text: str,
    *,
    font_size: float = 9.5,
    fill=BOX_FILL,
    border=BOX_BORDER,
    pad: float = 6,
    min_h: float = 22,
    align: str = "center",
) -> tuple[float, float]:
    """Draw a text box. y_top is top of box. Returns (bottom_y, height)."""
    max_w = w - 2 * pad
    lines = wrap_rich(c, text, max_w, font_size)
    leading = font_size + 3
    text_h = len(lines) * leading
    h = max(min_h, text_h + 2 * pad)
    y_bot = y_top - h
    c.setFillColorRGB(*_rgb(fill))
    c.setStrokeColorRGB(*_rgb(border))
    c.setLineWidth(1.0)
    c.roundRect(x, y_bot, w, h, 4, stroke=1, fill=1)
    # draw text centered vertically
    ty = y_bot + (h - text_h) / 2 + (len(lines) - 1) * leading
    # actually top of first line baseline
    ty = y_top - pad - font_size
    for line in lines:
        from .textutil import draw_rich_line
        from .style import FONT_BOLD, FONT_REG

        lw = sum(
            c.stringWidth(s, FONT_BOLD if k in ("red", "bold", "blue") else FONT_REG, font_size)
            for k, s in line
        )
        lx = x + (w - lw) / 2 if align == "center" else x + pad
        draw_rich_line(c, lx, ty, line, font_size)
        ty -= leading
    return y_bot, h


def draw_section_banner(c: canvas.Canvas, title: str, y: float) -> float:
    """Peach banner heading (blue ink, RJ style). Returns y below banner."""
    left = pg.content_left()
    right = pg.content_right()
    w = right - left
    c.setFillColorRGB(*_rgb(PEACH_RGB))
    c.setStrokeColorRGB(*_rgb(ORANGE_RGB))
    c.setLineWidth(0.8)
    c.roundRect(left, y - 22, w, 24, 3, stroke=1, fill=1)
    c.setFillColorRGB(*_rgb(NAVY_RGB))
    c.setFont(FONT_BOLD, 11)
    c.drawCentredString((left + right) / 2, y - 15, title.upper())
    return y - 34


def draw_title_bubble(c: canvas.Canvas, title: str, y: float) -> float:
    """Orange outlined title like Chapter Overview."""
    c.setFillColorRGB(1.0, 0.72, 0.35)
    c.setStrokeColorRGB(0.85, 0.45, 0.15)
    c.setLineWidth(1.5)
    c.setFont(FONT_BOLD, 18)
    tw = c.stringWidth(title, FONT_BOLD, 18)
    left = (PAGE_W - tw) / 2 - 16
    c.roundRect(left, y - 26, tw + 32, 30, 8, stroke=1, fill=1)
    c.setFillColorRGB(0.15, 0.15, 0.15)
    c.drawCentredString(PAGE_W / 2, y - 18, title)
    return y - 42


@dataclass
class ChartPage:
    """One A4 page of chart content."""

    kind: str  # overview | cascade | bilateral | hub | chain | points | split
    title: str = ""
    data: dict[str, Any] = field(default_factory=dict)


def render_overview(c: canvas.Canvas, y: float, data: dict) -> float:
    """Roman-numeral overview with optional side branches."""
    items = data.get("items", [])
    left = pg.content_left() + 10
    text_x = left + 48
    max_w = pg.content_right() - text_x - 8
    for i, item in enumerate(items):
        color = CIRCLE_COLORS[i % len(CIRCLE_COLORS)]
        cy = y - 16
        r = 16
        c.setFillColorRGB(*_rgb(color))
        c.circle(left + 16, cy, r, stroke=0, fill=1)
        c.setFillColorRGB(1, 1, 1)
        c.setFont(FONT_BOLD, 11)
        label = item.get("num", str(i + 1))
        c.drawCentredString(left + 16, cy - 4, label)
        # main label
        main = item.get("text", "")
        c.setFillColorRGB(*_rgb(INK_RGB))
        c.setFont(FONT_BOLD, 11)
        c.drawString(text_x, cy - 4, main)
        y = cy - 28
        subs = item.get("subs", [])
        if subs:
            # branch line
            bx = text_x + c.stringWidth(main, FONT_BOLD, 11) + 8
            if bx > pg.content_right() - 120:
                # stack below
                for s in subs:
                    c.setStrokeColorRGB(0.4, 0.4, 0.6)
                    c.setLineWidth(0.9)
                    c.line(text_x + 10, y + 10, text_x + 10, y)
                    c.line(text_x + 10, y, text_x + 22, y)
                    y = draw_rich_paragraph(c, "• " + s, text_x + 24, y - 2, max_w - 30, 9.5)
                    y -= 4
            else:
                sy = cy + 12
                c.setStrokeColorRGB(0.45, 0.35, 0.65)
                c.setLineWidth(0.9)
                c.line(bx, cy, bx + 18, cy)
                c.line(bx + 18, cy - (len(subs) - 1) * 14, bx + 18, cy + 4)
                for si, s in enumerate(subs):
                    syi = cy + 4 - si * 16
                    c.line(bx + 18, syi, bx + 28, syi)
                    c.setFillColorRGB(*_rgb((0, 140, 140)))
                    c.circle(bx + 18, syi, 2.2, stroke=0, fill=1)
                    draw_rich_paragraph(c, s, bx + 32, syi - 3, pg.content_right() - bx - 40, 9.5)
                y = min(y, cy - (len(subs) * 16) - 8)
        # connector spine
        if i < len(items) - 1:
            c.setStrokeColorRGB(0.6, 0.6, 0.6)
            c.setLineWidth(1.0)
            c.line(left + 16, cy - r, left + 16, y + 4)
    return y


def render_cascade(c: canvas.Canvas, y: float, data: dict) -> float:
    """Main box on top, arrows down to sub-point boxes (optionally in rows)."""
    main = data.get("main", "")
    subs = data.get("subs", [])
    note = data.get("note", "")
    left = pg.content_left()
    right = pg.content_right()
    mid = (left + right) / 2
    w_main = min(420, right - left)
    x_main = mid - w_main / 2
    y_bot, h = draw_box(c, x_main, y, w_main, main, font_size=11, fill=PEACH_RGB, border=ORANGE_RGB)
    y = y_bot - 16
    # arrow down from main
    if subs:
        draw_arrow(c, mid, y_bot, mid, y + 2)
    # layout subs: if 2 → side by side; if more → wrap in rows of 2/3
    n = len(subs)
    if n == 0:
        pass
    elif n == 2:
        gap = 16
        bw = (right - left - gap) / 2
        # horizontal splitter from stem
        stem_y = y + 8
        c.setStrokeColorRGB(0.35, 0.35, 0.35)
        c.setLineWidth(1.1)
        c.line(left + bw / 2, stem_y, right - bw / 2, stem_y)
        draw_arrow(c, left + bw / 2, stem_y, left + bw / 2, y)
        draw_arrow(c, right - bw / 2, stem_y, right - bw / 2, y)
        b1, _ = draw_box(c, left, y, bw, subs[0], font_size=9.5)
        b2, _ = draw_box(c, left + bw + gap, y, bw, subs[1], font_size=9.5)
        y = min(b1, b2) - 10
    else:
        cols = 3 if n >= 3 else n
        gap = 10
        bw = (right - left - gap * (cols - 1)) / cols
        row_y = y
        bottoms = []
        for i, s in enumerate(subs):
            col = i % cols
            if col == 0 and i > 0:
                row_y = min(bottoms) - 18 if bottoms else row_y - 18
                bottoms = []
                # small down arrow into next row
            x = left + col * (bw + gap)
            if i < cols:
                # connect from stem
                draw_arrow(c, mid if n > cols else (left + (i + 0.5) * (bw + gap) - gap / 2), y + 14, x + bw / 2, row_y + 2)
            b, _ = draw_box(c, x, row_y, bw, s, font_size=9.2)
            bottoms.append(b)
        y = (min(bottoms) if bottoms else row_y) - 10

    if note:
        y = draw_box(c, left, y, right - left, note, font_size=9, fill=YELLOW_BOX, border=(200, 180, 80))[0] - 8
    return y


def render_bilateral(c: canvas.Canvas, y: float, data: dict) -> float:
    """Main in center; A on left, B on right (user rule for 2 sub-points)."""
    main = data.get("main", "")
    left_items = data.get("left", [])
    right_items = data.get("right", [])
    left_title = data.get("left_title", "A")
    right_title = data.get("right_title", "B")
    L = pg.content_left()
    R = pg.content_right()
    mid = (L + R) / 2
    # main center
    mw = 200
    yb, h = draw_box(c, mid - mw / 2, y, mw, main, font_size=11, fill=PEACH_RGB, border=ORANGE_RGB)
    cy = yb + h / 2
    # side columns
    side_w = (R - L - mw) / 2 - 24
    # left branch
    draw_arrow(c, mid - mw / 2, cy, L + side_w + 8, cy, color=(0, 90, 160))
    ly = y
    c.setFillColorRGB(*_rgb((0, 70, 140)))
    c.setFont(FONT_BOLD, 10)
    c.drawCentredString(L + side_w / 2, ly + 4, left_title)
    ly -= 8
    for it in left_items:
        ly, _ = draw_box(c, L, ly, side_w, it, font_size=9)
        ly -= 8
    # right branch
    draw_arrow(c, mid + mw / 2, cy, R - side_w - 8, cy, color=(0, 90, 160))
    ry = y
    c.setFillColorRGB(*_rgb((0, 70, 140)))
    c.setFont(FONT_BOLD, 10)
    c.drawCentredString(R - side_w / 2, ry + 4, right_title)
    ry -= 8
    for it in right_items:
        ry, _ = draw_box(c, R - side_w, ry, side_w, it, font_size=9)
        ry -= 8
    return min(ly, ry, yb) - 8


def render_hub(c: canvas.Canvas, y: float, data: dict) -> float:
    """Common middle box that several points connect into."""
    common = data.get("common", "")
    spokes = data.get("spokes", [])
    main = data.get("main", "")
    L = pg.content_left()
    R = pg.content_right()
    mid = (L + R) / 2
    if main:
        yb, _ = draw_box(c, mid - 180, y, 360, main, font_size=11, fill=PEACH_RGB, border=ORANGE_RGB)
        draw_arrow(c, mid, yb, mid, yb - 14)
        y = yb - 16
    # common hub
    hw = min(380, R - L - 40)
    yb, h = draw_box(c, mid - hw / 2, y, hw, "**" + common + "**" if not common.startswith("**") else common,
                     font_size=10.5, fill=YELLOW_BOX, border=(200, 120, 40))
    hub_y = yb
    y = yb - 18
    draw_arrow(c, mid, hub_y, mid, y + 2)
    # spokes in 2 columns
    gap = 12
    bw = (R - L - gap) / 2
    bottoms = []
    for i, s in enumerate(spokes):
        col = i % 2
        row = i // 2
        if col == 0:
            row_top = y - row * 0  # will recompute
        # simpler: sequential two-col packing
    # pack sequentially
    positions = []
    row_y = y
    row_bottoms = []
    for i, s in enumerate(spokes):
        col = i % 2
        if col == 0 and i > 0:
            row_y = min(row_bottoms) - 14
            row_bottoms = []
        x = L + col * (bw + gap)
        draw_arrow(c, mid if i < 2 else x + bw / 2, (y + 10) if i < 2 else row_y + 12, x + bw / 2, row_y + 2)
        b, _ = draw_box(c, x, row_y, bw, s, font_size=9)
        row_bottoms.append(b)
        bottoms.append(b)
    return (min(bottoms) if bottoms else y) - 8


def render_chain(c: canvas.Canvas, y: float, data: dict) -> float:
    """Long point broken into connected boxes (vertical or snake)."""
    boxes = data.get("boxes", [])
    direction = data.get("direction", "down")
    L = pg.content_left()
    R = pg.content_right()
    mid = (L + R) / 2
    w = min(460, R - L)
    x = mid - w / 2
    for i, text in enumerate(boxes):
        fill = PEACH_RGB if i == 0 else BOX_FILL
        yb, h = draw_box(c, x, y, w, text, font_size=9.5, fill=fill)
        if i < len(boxes) - 1:
            draw_arrow(c, mid, yb, mid, yb - 12)
            y = yb - 14
        else:
            y = yb - 8
    return y


def render_points(c: canvas.Canvas, y: float, data: dict) -> float:
    """Numbered / lettered point list with optional mini boxes — dense revision style."""
    intro = data.get("intro", "")
    points = data.get("points", [])
    L = pg.content_left()
    R = pg.content_right()
    max_w = R - L
    if intro:
        y = draw_rich_paragraph(c, intro, L, y, max_w, 10)
        y -= 6
    for p in points:
        label = p.get("label", "•")
        text = p.get("text", "")
        # label in blue
        c.setFillColorRGB(0 / 255, 70 / 255, 140 / 255)
        c.setFont(FONT_BOLD, 10)
        c.drawString(L, y, label)
        lw = c.stringWidth(label + " ", FONT_BOLD, 10)
        y = draw_rich_paragraph(c, text, L + lw, y, max_w - lw, 9.5)
        y -= 6
        for sub in p.get("subs", []):
            c.setFillColorRGB(0 / 255, 70 / 255, 140 / 255)
            c.setFont(FONT_BOLD, 9)
            c.drawString(L + 14, y, "→")
            y = draw_rich_paragraph(c, sub, L + 28, y, max_w - 28, 9)
            y -= 4
    return y


def render_split(c: canvas.Canvas, y: float, data: dict) -> float:
    """Two or three columns of short points side-by-side (space rule)."""
    cols = data.get("columns", [])
    L = pg.content_left()
    R = pg.content_right()
    n = max(1, len(cols))
    gap = 12
    bw = (R - L - gap * (n - 1)) / n
    bottoms = []
    for i, col in enumerate(cols):
        x = L + i * (bw + gap)
        cy = y
        head = col.get("heading", "")
        if head:
            cyb, _ = draw_box(c, x, cy, bw, f"**{head}**", font_size=10, fill=PEACH_RGB, border=ORANGE_RGB)
            cy = cyb - 8
        for item in col.get("items", []):
            cyb, _ = draw_box(c, x, cy, bw, item, font_size=8.8)
            cy = cyb - 6
        bottoms.append(cy)
    return (min(bottoms) if bottoms else y) - 4


def render_table(c: canvas.Canvas, y: float, data: dict) -> float:
    """Typed grid table (headers + rows) — replaces screenshot/pasted tables."""
    from .textutil import draw_rich_line

    headers = data.get("headers", [])
    rows = data.get("rows", [])
    col_weights = data.get("col_weights")  # optional relative widths
    font_size = float(data.get("font_size", 8.5))
    L = pg.content_left()
    R = pg.content_right()
    total_w = R - L
    n = max(1, len(headers) or (len(rows[0]) if rows else 1))
    if col_weights and len(col_weights) == n:
        s = float(sum(col_weights))
        widths = [total_w * (w / s) for w in col_weights]
    else:
        widths = [total_w / n] * n

    def row_height(cells, header=False):
        fs = font_size + (0.5 if header else 0)
        max_lines = 1
        for i, cell in enumerate(cells):
            lines = wrap_rich(c, str(cell), widths[i] - 8, fs)
            max_lines = max(max_lines, len(lines))
        return max(18, max_lines * (fs + 3) + 8)

    def draw_row(cells, y_top, header=False):
        h = row_height(cells, header=header)
        x = L
        fs = font_size + (0.5 if header else 0)
        for i, cell in enumerate(cells):
            w = widths[i]
            fill = PEACH_RGB if header else ((245 / 255, 248 / 255, 252 / 255) if i % 2 == 0 else BOX_FILL)
            c.setFillColorRGB(*_rgb(fill))
            c.setStrokeColorRGB(*_rgb(BOX_BORDER))
            c.setLineWidth(0.7)
            c.rect(x, y_top - h, w, h, stroke=1, fill=1)
            lines = wrap_rich(c, str(cell), w - 8, fs)
            ty = y_top - 6 - fs
            for line in lines:
                draw_rich_line(c, x + 4, ty, line, fs)
                ty -= fs + 3
            x += w
        return y_top - h

    if headers:
        y = draw_row(headers, y, header=True)
    for row in rows:
        # pad/truncate to n cols
        cells = list(row) + [""] * max(0, n - len(row))
        cells = cells[:n]
        y = draw_row(cells, y, header=False)
    return y - 8


def render_report(c: canvas.Canvas, y: float, data: dict) -> float:
    """Continuous audit-report sample — one full-width block, not split across columns."""
    lines = data.get("lines", [])
    note = data.get("note", "")
    L = pg.content_left()
    R = pg.content_right()
    w = R - L
    # measure content height
    font_size = 8.8
    leading = font_size + 3
    pad = 10
    content_lines = []
    for raw in lines:
        wrapped = wrap_rich(c, raw, w - 2 * pad, font_size)
        content_lines.extend(wrapped)
        content_lines.append(None)  # blank spacer between logical lines
    if content_lines and content_lines[-1] is None:
        content_lines.pop()
    text_h = sum(leading if ln is not None else leading * 0.45 for ln in content_lines)
    h = text_h + 2 * pad
    y_bot = y - h
    c.setFillColorRGB(*_rgb(YELLOW_BOX))
    c.setStrokeColorRGB(*_rgb((180, 140, 40)))
    c.setLineWidth(1.0)
    c.roundRect(L, y_bot, w, h, 4, stroke=1, fill=1)
    ty = y - pad - font_size
    from .textutil import draw_rich_line

    for ln in content_lines:
        if ln is None:
            ty -= leading * 0.45
            continue
        draw_rich_line(c, L + pad, ty, ln, font_size)
        ty -= leading
    y = y_bot - 8
    if note:
        y = draw_rich_paragraph(c, note, L, y, w, 8.5) - 4
    return y


def render_chart_body(c: canvas.Canvas, chart: ChartPage, y: float) -> float:
    if chart.title and chart.kind != "overview":
        y = draw_section_banner(c, chart.title, y)
    elif chart.title and chart.kind == "overview":
        y = draw_title_bubble(c, chart.title, y)

    kind = chart.kind
    if kind == "overview":
        return render_overview(c, y, chart.data)
    if kind == "cascade":
        return render_cascade(c, y, chart.data)
    if kind == "bilateral":
        return render_bilateral(c, y, chart.data)
    if kind == "hub":
        return render_hub(c, y, chart.data)
    if kind == "chain":
        return render_chain(c, y, chart.data)
    if kind == "points":
        return render_points(c, y, chart.data)
    if kind == "split":
        return render_split(c, y, chart.data)
    if kind == "table":
        return render_table(c, y, chart.data)
    if kind == "report":
        return render_report(c, y, chart.data)
    return y

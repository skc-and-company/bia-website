"""Rich text helpers: black body + red keywords (RJ style)."""

from __future__ import annotations

import re
from reportlab.pdfgen import canvas

from .style import FONT_BOLD, FONT_REG, INK_RGB, RED_RGB, BLUE_POINT_RGB, NAVY_RGB

# Default keyword / short-form highlighter patterns (CA Audit RJ short forms)
DEFAULT_KEYWORDS = [
    r"\bSAAE\b",
    r"\bSA\s?\d{3}\b",
    r"\bTCWG\b",
    r"\bFRF\b",
    r"\bNTE\b",
    r"\bFS\b",
    r"\bROA\b",
    r"\bRoMM\b",
    r"\bIR\b",
    r"\bCR\b",
    r"\bDR\b",
    r"\bIC\b",
    r"\bTOC\b",
    r"\bSAP\b",
    r"\bCAATs\b",
    r"\bITGC\b",
    r"\bSQC\b",
    r"\bSRE\b",
    r"\bSAE\b",
    r"\bSRS\b",
    r"\btrue and fair\b",
    r"\bindependent examination\b",
    r"\bsufficient appropriate\b",
    r"\breasonable assurance\b",
    r"\blimited assurance\b",
    r"\binherent limitations?\b",
    r"\bprofessional skepticism\b",
    r"\bprofessional judgement\b",
    r"\bmaterial misstatement\b",
    r"\bmateriality\b",
    r"\baudit evidence\b",
    r"\baudit risk\b",
    r"\binternal control\b",
    r"\bassurance engagement\b",
    r"\bfinancial statements?\b",
    r"\bgoing concern\b",
    r"\bsubsequent events?\b",
    r"\brelated parties?\b",
    r"\bwritten representations?\b",
]


def compile_kw_re(extra: list[str] | None = None) -> re.Pattern:
    kws = list(DEFAULT_KEYWORDS)
    if extra:
        kws.extend(extra)
    # longest first so multi-word matches win
    kws = sorted(set(kws), key=len, reverse=True)
    return re.compile("(" + "|".join(kws) + ")", re.IGNORECASE)


KW_RE = compile_kw_re()


def tokenize_rich(text: str, kw_re: re.Pattern | None = None) -> list[tuple[str, str]]:
    """Return list of (kind, text) where kind in {'plain','red','blue','bold'}."""
    # Support explicit markers: **red**, [[blue]], __bold__
    parts: list[tuple[str, str]] = []
    pattern = re.compile(r"(\*\*[^*]+\*\*|\[\[[^\]]+\]\]|__[^_]+__)")
    pos = 0
    for m in pattern.finditer(text):
        if m.start() > pos:
            parts.append(("raw", text[pos : m.start()]))
        tok = m.group(0)
        if tok.startswith("**"):
            parts.append(("red", tok[2:-2]))
        elif tok.startswith("[["):
            parts.append(("blue", tok[2:-2]))
        else:
            parts.append(("bold", tok[2:-2]))
        pos = m.end()
    if pos < len(text):
        parts.append(("raw", text[pos:]))

    # Auto-highlight keywords in raw segments
    rx = kw_re or KW_RE
    out: list[tuple[str, str]] = []
    for kind, seg in parts:
        if kind != "raw":
            out.append((kind, seg))
            continue
        last = 0
        for m in rx.finditer(seg):
            if m.start() > last:
                out.append(("plain", seg[last : m.start()]))
            out.append(("red", m.group(0)))
            last = m.end()
        if last < len(seg):
            out.append(("plain", seg[last:]))
    return out


def measure_rich(c: canvas.Canvas, text: str, font_size: float, kw_re=None) -> float:
    tokens = tokenize_rich(text, kw_re)
    w = 0.0
    for kind, seg in tokens:
        font = FONT_BOLD if kind in ("red", "bold", "blue") else FONT_REG
        w += c.stringWidth(seg, font, font_size)
    return w


def wrap_rich(
    c: canvas.Canvas, text: str, max_width: float, font_size: float, kw_re=None
) -> list[list[tuple[str, str]]]:
    """Wrap rich text into lines of tokens."""
    tokens = tokenize_rich(text, kw_re)
    # expand to word-level for wrapping
    words: list[tuple[str, str]] = []
    for kind, seg in tokens:
        chunks = re.split(r"(\s+)", seg)
        for ch in chunks:
            if ch:
                words.append((kind, ch))

    lines: list[list[tuple[str, str]]] = []
    cur: list[tuple[str, str]] = []
    cur_w = 0.0
    for kind, wtxt in words:
        font = FONT_BOLD if kind in ("red", "bold", "blue") else FONT_REG
        ww = c.stringWidth(wtxt, font, font_size)
        if cur and cur_w + ww > max_width and wtxt.strip():
            lines.append(cur)
            cur = []
            cur_w = 0.0
            if not wtxt.strip():
                continue
        cur.append((kind, wtxt))
        cur_w += ww
    if cur:
        lines.append(cur)
    return lines or [[("plain", "")]]


def draw_rich_line(
    c: canvas.Canvas,
    x: float,
    y: float,
    tokens: list[tuple[str, str]],
    font_size: float,
):
    for kind, seg in tokens:
        if kind == "red":
            c.setFillColorRGB(*(x / 255 for x in RED_RGB))
            c.setFont(FONT_BOLD, font_size)
        elif kind == "blue":
            c.setFillColorRGB(*(x / 255 for x in BLUE_POINT_RGB))
            c.setFont(FONT_BOLD, font_size)
        elif kind == "bold":
            c.setFillColorRGB(*(x / 255 for x in INK_RGB))
            c.setFont(FONT_BOLD, font_size)
        else:
            c.setFillColorRGB(*(x / 255 for x in INK_RGB))
            c.setFont(FONT_REG, font_size)
        c.drawString(x, y, seg)
        font = FONT_BOLD if kind in ("red", "bold", "blue") else FONT_REG
        x += c.stringWidth(seg, font, font_size)
    return x


def draw_rich_paragraph(
    c: canvas.Canvas,
    text: str,
    x: float,
    y: float,
    max_width: float,
    font_size: float = 10,
    leading: float | None = None,
    align: str = "left",
) -> float:
    """Draw wrapped rich paragraph; returns y after last line (below text)."""
    leading = leading or font_size + 3
    lines = wrap_rich(c, text, max_width, font_size)
    for line in lines:
        lw = sum(
            c.stringWidth(s, FONT_BOLD if k in ("red", "bold", "blue") else FONT_REG, font_size)
            for k, s in line
        )
        if align == "center":
            lx = x + (max_width - lw) / 2
        else:
            lx = x
        draw_rich_line(c, lx, y, line, font_size)
        y -= leading
    return y

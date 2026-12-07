"""Visual style tokens matching CA Rishabh Jain SM Master Book demo."""

from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Page
PAGE_W, PAGE_H = A4  # 595.27 x 841.89
MARGIN_L = 36
MARGIN_R = 36
MARGIN_T = 58
MARGIN_B = 52
CONTENT_W = PAGE_W - MARGIN_L - MARGIN_R

# Colours (from demo PDF analysis)
NAVY = (0 / 255, 32 / 255, 96 / 255)  # body blue-black headings
NAVY_RGB = (0, 32, 96)
INK = (26 / 255, 26 / 255, 24 / 255)
INK_RGB = (26, 26, 24)
RED = (171 / 255, 36 / 255, 33 / 255)
RED_RGB = (171, 36, 33)
RED_DARK = (169 / 255, 14 / 255, 7 / 255)
RED_DARK_RGB = (169, 14, 7)
BLUE_POINT = (0 / 255, 70 / 255, 140 / 255)
BLUE_POINT_RGB = (0, 70, 140)
HEADER_BG = (55 / 255, 55 / 255, 55 / 255)
HEADER_BG_RGB = (55, 55, 55)
ORANGE = (230 / 255, 126 / 255, 70 / 255)
ORANGE_RGB = (230, 126, 70)
PEACH = (252 / 255, 228 / 255, 200 / 255)
PEACH_RGB = (252, 228, 200)
RULE = (180 / 255, 210 / 255, 235 / 255)
RULE_RGB = (180, 210, 235)
MARGIN_RED = (220 / 255, 80 / 255, 80 / 255)
MARGIN_RED_RGB = (220, 80, 80)
BOX_FILL = (255 / 255, 252 / 255, 245 / 255)
BOX_BORDER = (90 / 255, 90 / 255, 90 / 255)
YELLOW_BOX = (255 / 255, 250 / 255, 220 / 255)
TEAL = (0 / 255, 128 / 255, 128 / 255)
LIGHT_BG = (230 / 255, 242 / 255, 252 / 255)

# Circle gradient-ish solids for overview
CIRCLE_COLORS = [
    (220, 60, 90),
    (240, 140, 40),
    (40, 160, 140),
    (40, 90, 180),
    (200, 70, 50),
    (120, 70, 160),
    (50, 130, 180),
    (180, 100, 40),
]

FONT_REG = "ChartHand"
FONT_BOLD = "ChartHand-Bold"


def register_fonts():
    # Comic Neue ≈ demo's Comic Sans (upright handwritten-style)
    from pathlib import Path

    base = Path(__file__).resolve().parent.parent / "fonts"
    reg = base / "ComicNeue-Regular.ttf"
    bold = base / "ComicNeue-Bold.ttf"
    if not reg.exists():
        reg = Path("/tmp/fonts/ComicNeue-Regular.ttf")
        bold = Path("/tmp/fonts/ComicNeue-Bold.ttf")
    pdfmetrics.registerFont(TTFont(FONT_REG, str(reg)))
    pdfmetrics.registerFont(TTFont(FONT_BOLD, str(bold)))

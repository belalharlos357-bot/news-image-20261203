#!/usr/bin/env python3
"""news-image-20261203 v3 renderer.

Draws a 1024x1024 broadsheet summing up Thursday 3 December 2026:
48 stories, 11 regions, 16 illustrated panels, a dotted pin map and a
32-item also-rail. Everything is vector-style PIL drawing at 2x
supersample; the shipped entry.png is JPEG bytes under a .png name.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

SS = 2
EDGE = 1024
CANVAS = EDGE * SS
FONT_DIR = "/usr/share/fonts/truetype/noto/"

SERIF_BLACK = "NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "NotoSerifDisplay-Bold.ttf"
SERIF_TEXT = "NotoSerif-Regular.ttf"
SANS_BOLD = "NotoSans-Bold.ttf"
SANS_SEMI = "NotoSans-SemiBold.ttf"
SANS_TEXT = "NotoSans-Regular.ttf"
COND_BLACK = "NotoSans-CondensedBlack.ttf"
COND_BOLD = "NotoSans-CondensedBold.ttf"

PAPER = (248, 244, 235)
INK = (27, 25, 23)
SOFT = (62, 58, 52)
FAINT = (108, 102, 94)
RULE = (198, 190, 174)
CARD = (255, 254, 250)
RED = (176, 32, 32)
NAVY = (22, 40, 82)
TEAL = (16, 108, 106)
GREEN = (26, 120, 60)
GOLD = (176, 126, 10)
NIGHT = (26, 32, 56)
SKY = (186, 210, 228)
SEA = (44, 108, 158)
SAND = (228, 207, 170)

page = Image.new("RGB", (CANVAS, CANVAS), PAPER)
pen = ImageDraw.Draw(page, "RGBA")


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, int(size * SS))


def px(v):
    return v * SS


def box(x0, y0, x1, y1, fill, edge=None, width=1):
    pen.rectangle([px(x0), px(y0), px(x1), px(y1)], fill=fill,
                  outline=edge, width=int(width * SS))


def shape(points, fill):
    pen.polygon([(px(x), px(y)) for x, y in points], fill=fill)


def stroke(points, fill, width=2):
    pen.line([(px(x), px(y)) for x, y in points], fill=fill,
             width=int(width * SS), joint="curve")


def disc(x0, y0, x1, y1, fill, edge=None, width=1):
    pen.ellipse([px(x0), px(y0), px(x1), px(y1)], fill=fill,
                outline=edge, width=int(width * SS))


def arc_pie(x0, y0, x1, y1, start, end, fill):
    pen.pieslice([px(x0), px(y0), px(x1), px(y1)], start, end, fill=fill)


def text(x, y, s, fnt, fill=INK, anchor="la"):
    pen.text((px(x), px(y)), s, font=fnt, fill=fill, anchor=anchor)


def width_of(s, fnt):
    return pen.textlength(s, font=fnt) / SS


def wrapped(s, fnt, max_w):
    lines, current = [], ""
    for word in s.split():
        trial = (current + " " + word).strip()
        if width_of(trial, fnt) <= max_w or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(x, y, s, fnt, max_w, line_h, fill=INK, max_lines=9):
    lines = wrapped(s, fnt, max_w)[:max_lines]
    for i, line in enumerate(lines):
        text(x, y + i * line_h, line, fnt, fill)
    return y + len(lines) * line_h


def pill(x, y, label, fill):
    fnt = font(COND_BOLD, 9.5)
    w = width_of(label, fnt) + 10
    box(x, y, x + w, y + 14, fill)
    text(x + w / 2, y + 7, label, fnt, (255, 255, 255), "mm")
    return x + w


def badge(x, y, label):
    """Key-figure badge pinned to a scene's top-right corner."""
    fnt = font(COND_BLACK, 11)
    w = width_of(label, fnt) + 12
    box(x - w, y, x, y + 16, NAVY)
    text(x - w / 2, y + 8, label, fnt, (255, 255, 255), "mm")


def number_disc(x, y, n, r=9):
    disc(x - r, y - r, x + r, y + r, RED)
    text(x, y, str(n), font(SANS_BOLD, 10.5), (255, 255, 255), "mm")


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    shape(pts, fill)


MARGIN = 24
CONTENT_W = EDGE - 2 * MARGIN

# ---------------- masthead ----------------
stroke([(MARGIN, 14), (EDGE - MARGIN, 14)], INK, 2)
text(MARGIN, 20, "THE WORLD IN ONE DAY", font(COND_BLACK, 12.5), RED)
text(EDGE - MARGIN, 20, "48 STORIES · 11 REGIONS · 16 PANELS",
     font(COND_BOLD, 11.5), FAINT, "ra")
text(512, 36, "Thursday 3 December 2026", font(SERIF_BLACK, 55), INK, "ma")
text(512, 100,
     "25 killed in Ukraine; Kim's train heads home; Clipper flies by Earth tonight.",
     font(SERIF_TEXT, 16), SOFT, "ma")

# ---------------- the day in numbers ----------------
box(MARGIN, 120, EDGE - MARGIN, 154, NAVY)
day_numbers = [
    ("25", "killed across Ukraine"),
    ("224", "feared dead off Mauritania"),
    ("4,000+", "Lebanon toll since March"),
    ("363–166", "Delhi lower-house vote"),
    ("20:14 UTC", "Clipper closest approach"),
    ("40°C", "Sydney's west on Friday"),
]
cell_w = CONTENT_W / 6
for i, (big, small) in enumerate(day_numbers):
    cx = MARGIN + cell_w * (i + 0.5)
    text(cx, 123, big, font(COND_BLACK, 19), (255, 255, 255), "ma")
    text(cx, 143, small, font(SANS_TEXT, 8.3), (196, 208, 232), "ma")
    if i:
        stroke([(MARGIN + cell_w * i, 125), (MARGIN + cell_w * i, 149)],
               (70, 92, 140), 1)

# ---------------- timeline ----------------
box(MARGIN, 158, EDGE - MARGIN, 182, (255, 255, 255), RULE, 1)
beats = [
    ("02:00", "Riyadh missile"),
    ("MORNING", "Kim crosses home"),
    ("MIDDAY", "Delhi votes"),
    ("AFTERNOON", "Sydney bakes"),
    ("15:00", "Chess Game 8"),
    ("20:14 UTC", "Clipper flyby"),
]
for i, (when, what) in enumerate(beats):
    x = MARGIN + 10 + i * (CONTENT_W - 16) / 6
    text(x, 161, when, font(COND_BOLD, 9), RED)
    text(x, 172, what, font(SANS_SEMI, 10), INK)

# ---------------- scenes (bold single-subject pictograms) ----------------
def scene_kyiv(x, y, w, h):
    box(x, y, x + w, y + h, NIGHT)
    disc(x + w - 46, y + 8, x + w - 20, y + 34, (242, 194, 84))
    towers = [(6, 40, 58), (52, 30, 40), (196, 44, 66), (248, 34, 48), (286, 26, 60)]
    for bx, bw, bh in towers:
        if x + bx + bw > x + w - 4:
            continue
        box(x + bx, y + h - bh, x + bx + bw, y + h, (46, 54, 82))
        for wy in range(3):
            for wx in range(2):
                box(x + bx + 6 + wx * 15, y + h - bh + 7 + wy * 15,
                    x + bx + 12 + wx * 15, y + h - bh + 13 + wy * 15,
                    (242, 202, 92))
    # opera house with dome, centre
    ox = x + w / 2 - 34
    arc_pie(ox + 14, y + h - 58, ox + 54, y + h - 30, 180, 360, (120, 132, 160))
    box(ox, y + h - 34, ox + 68, y + h, (88, 98, 128))
    for i in range(4):
        box(ox + 8 + i * 16, y + h - 28, ox + 14 + i * 16, y + h - 4,
            (242, 202, 92))
    # drone + fire
    disc(x + w / 2 - 58, y + 12, x + w / 2 - 18, y + 28, (110, 116, 132))
    stroke([(x + w / 2 - 38, y + 26), (x + w / 2 - 30, y + h - 34)],
           (242, 170, 80), 2)
    disc(x + w / 2 - 44, y + h - 22, x + w / 2 - 14, y + h - 4, (242, 132, 42))


def scene_kim(x, y, w, h):
    box(x, y, x + w, y + h, (212, 226, 236))
    box(x, y + h - 20, x + w, y + h, (176, 40, 48))
    # great hall, right
    hx = x + w - 118
    shape([(hx - 6, y + 30), (hx + 112, y + 30), (hx + 53, y + 10)],
          (146, 136, 116))
    box(hx, y + 30, hx + 106, y + h - 20, (198, 188, 164))
    for i in range(4):
        box(hx + 10 + i * 24, y + 38, hx + 20 + i * 24, y + h - 22,
            (122, 112, 92))
    star(hx + 53, y + 20, 6, RED)
    # green train, left
    ty = y + h - 50
    box(x + 8, ty, x + 172, ty + 27, (32, 92, 60))
    box(x + 8, ty, x + 172, ty + 6, (242, 237, 222))
    for i in range(6):
        box(x + 16 + i * 25, ty + 11, x + 32 + i * 25, ty + 21,
            (242, 222, 152))
    for wx in (28, 70, 112, 150):
        disc(x + wx - 7, ty + 25, x + wx + 7, ty + 39, (28, 28, 28))
    stroke([(x + 2, ty + 41), (x + 186, ty + 41)], (90, 90, 90), 3)
    stroke([(x + 20, ty - 12), (x + 20, ty)], (90, 90, 90), 2)
    box(x + 20, ty - 22, x + 40, ty - 12, RED)


def scene_un(x, y, w, h):
    box(x, y, x + w, y + h, (222, 232, 242))
    # report sheet
    box(x + 16, y + 12, x + 148, y + h - 12, (255, 255, 255), RULE, 1)
    box(x + 26, y + 20, x + 104, y + 26, RED)
    for i in range(4):
        stroke([(x + 26, y + 36 + i * 12), (x + 138, y + 36 + i * 12)],
               (152, 157, 167), 3)
    # scales of justice
    cx = x + w - 72
    stroke([(cx, y + 16), (cx, y + h - 20)], (58, 58, 58), 4)
    stroke([(cx - 46, y + 24), (cx + 46, y + 24)], (58, 58, 58), 4)
    disc(cx - 5, y + 10, cx + 5, y + 20, GOLD)
    for sx in (cx - 46, cx + 46):
        stroke([(sx, y + 24), (sx - 15, y + 46)], (58, 58, 58), 2)
        stroke([(sx, y + 24), (sx + 15, y + 46)], (58, 58, 58), 2)
        arc_pie(sx - 19, y + 38, sx + 19, y + 58, 0, 180, GOLD)
    box(cx - 26, y + h - 20, cx + 26, y + h - 14, (58, 58, 58))


def scene_boat(x, y, w, h):
    box(x, y, x + w, y + h, SEA)
    for i in range(3):
        stroke([(x + 6, y + 10 + i * 13), (x + w - 6, y + 10 + i * 13)],
               (112, 172, 212), 2)
    # capsizing hull, tilted
    shape([(x + 24, y + h - 14), (x + w - 52, y + h - 22),
           (x + w - 72, y + h - 36), (x + 46, y + h - 28)], (122, 74, 42))
    stroke([(x + w / 2 - 8, y + h - 30), (x + w / 2 - 16, y + 10)],
           (92, 62, 32), 3)
    shape([(x + w / 2 - 16, y + 12), (x + w / 2 + 22, y + 26),
           (x + w / 2 - 14, y + 28)], (240, 236, 224))
    # lifebuoy
    disc(x + w - 42, y + 10, x + w - 14, y + 38, (255, 255, 255))
    disc(x + w - 36, y + 16, x + w - 20, y + 32, SEA)
    for ang in (0, 90, 180, 270):
        bx = x + w - 28 + 10 * math.cos(math.radians(ang))
        by = y + 24 + 10 * math.sin(math.radians(ang))
        disc(bx - 4.5, by - 4.5, bx + 4.5, by + 4.5, RED)


def scene_buffett(x, y, w, h):
    box(x, y, x + w, y + h, (226, 234, 222))
    # skyline
    for bx, bw, bh in [(8, 26, 30), (40, 20, 44), (66, 28, 24),
                       (w - 66, 24, 36), (w - 36, 22, 50)]:
        box(x + bx, y + h - bh, x + bx + bw, y + h, (120, 138, 128))
    # rising chart
    pts = [(x + 26, y + h - 14), (x + 76, y + h - 26),
           (x + 118, y + h - 20), (x + 162, y + 16)]
    stroke(pts, GREEN, 4)
    shape([(x + 162, y + 16), (x + 148, y + 18), (x + 160, y + 30)], GREEN)
    for gx, gy in pts:
        disc(gx - 4, gy - 4, gx + 4, gy + 4, GREEN)
    disc(x + w / 2 - 13, y + h - 30, x + w / 2 + 13, y + h - 4, GOLD)
    text(x + w / 2, y + h - 17, "$", font(SERIF_BLACK, 15),
         (255, 255, 255), "mm")


def scene_delhi(x, y, w, h):
    box(x, y, x + w, y + h, (242, 228, 198))
    cx = x + w / 2
    arc_pie(cx - 32, y + 2, cx + 32, y + 34, 180, 360, (150, 110, 70))
    box(cx - 2, y + 0, cx + 2, y + 12, GOLD)
    box(x + 20, y + 22, x + w - 20, y + h - 16, (192, 162, 116))
    for i in range(7):
        box(x + 30 + i * 22, y + 26, x + 38 + i * 22, y + h - 20,
            (242, 232, 202))
    # vote bar
    box(x + 12, y + h - 15, x + w - 12, y + h - 3, NAVY)
    box(x + 12, y + h - 15, x + 12 + (w - 24) * 363 / 529, y + h - 3, TEAL)
    text(cx, y + h - 9, "363 – 166", font(COND_BLACK, 10),
         (255, 255, 255), "mm")


def scene_clipper(x, y, w, h):
    box(x, y, x + w, y + h, (16, 22, 44))
    random.seed(11)
    for _ in range(22):
        sx = random.uniform(x + 4, x + w - 6)
        sy = random.uniform(y + 4, y + h - 20)
        disc(sx - 1.2, sy - 1.2, sx + 1.2, sy + 1.2, (220, 230, 250))
    # Earth limb
    arc_pie(x + w / 2 - 95, y + h - 30, x + w / 2 + 95, y + h + 70,
            180, 360, (58, 128, 196))
    arc_pie(x + w / 2 - 60, y + h - 22, x + w / 2 - 6, y + h + 30,
            180, 360, (96, 176, 120))
    # trajectory + spacecraft
    stroke([(x + 14, y + 16), (x + w / 2, y + h - 26), (x + w - 16, y + 12)],
           (242, 194, 84), 2)
    sx, sy = x + w / 2, y + h - 30
    box(sx - 26, sy - 6, sx - 10, sy + 6, (70, 110, 190))
    box(sx + 10, sy - 6, sx + 26, sy + 6, (70, 110, 190))
    box(sx - 9, sy - 8, sx + 9, sy + 8, (230, 234, 240))
    disc(sx - 3, sy - 3, sx + 3, sy + 3, GOLD)


def scene_spain(x, y, w, h):
    box(x, y, x + w, y + h, (238, 232, 218))
    # flag stripes
    box(x + 14, y + 8, x + 62, y + 34, (196, 30, 42))
    box(x + 14, y + 16, x + 62, y + 26, (242, 194, 64))
    # seat bars: PP 132, Vox 52, PSOE 116 of 350
    rows = [("PP 132", 132, NAVY), ("Vox 52", 52, GREEN), ("PSOE 116", 116, RED)]
    for i, (lab, seats, col) in enumerate(rows):
        ry = y + 8 + i * 14
        text(x + 74, ry + 5, lab, font(COND_BOLD, 9.5), INK, "lm")
        box(x + 122, ry, x + 122 + seats * 0.52, ry + 10, col)
    majority_x = x + 122 + 176 * 0.52
    stroke([(majority_x, y + 10), (majority_x, y + h - 4)], INK, 2)
    text(majority_x, y + 1, "176", font(COND_BOLD, 8), INK, "ma")


def scene_california(x, y, w, h):
    box(x, y, x + w, y + h, (44, 62, 92))
    shape([(x, y + h - 22), (x + 52, y + 20), (x + 104, y + h - 22)],
          (74, 66, 70))
    shape([(x + 82, y + h - 22), (x + w - 28, y + 26), (x + w, y + h - 22)],
          (94, 80, 82))
    box(x, y + h - 22, x + w, y + h, (40, 124, 160))
    # house in mudflow
    box(x + 58, y + h - 40, x + 112, y + h - 22, (240, 236, 224))
    shape([(x + 52, y + h - 40), (x + 118, y + h - 40), (x + 85, y + h - 52)],
          (150, 70, 50))
    shape([(x + 30, y + h - 22), (x + 140, y + h - 22),
           (x + 120, y + h - 30), (x + 50, y + h - 30)], (122, 92, 58))
    random.seed(7)
    for _ in range(24):
        rx = random.uniform(x + 4, x + w - 8)
        ry = random.uniform(y + 4, y + h - 34)
        stroke([(rx, ry), (rx - 4, ry + 11)], (152, 202, 232), 2)


def scene_spaceweapon(x, y, w, h):
    box(x, y, x + w, y + h, (18, 24, 48))
    random.seed(4)
    for _ in range(16):
        sx = random.uniform(x + 4, x + w - 6)
        sy = random.uniform(y + 4, y + h - 8)
        disc(sx - 1.2, sy - 1.2, sx + 1.2, sy + 1.2, (220, 230, 250))
    # target satellite
    tx, ty = x + 52, y + 22
    box(tx - 30, ty - 5, tx - 12, ty + 5, (70, 110, 190))
    box(tx + 12, ty - 5, tx + 30, ty + 5, (70, 110, 190))
    box(tx - 11, ty - 8, tx + 11, ty + 8, (230, 234, 240))
    # attacker + projectile
    ax, ay = x + w - 58, y + h - 24
    box(ax - 24, ay - 5, ax - 10, ay + 5, (190, 70, 60))
    box(ax + 10, ay - 5, ax + 24, ay + 5, (190, 70, 60))
    box(ax - 9, ay - 8, ax + 9, ay + 8, (240, 220, 200))
    stroke([(ax - 14, ay - 8), (tx + 22, ty + 8)], (242, 170, 80), 2)
    disc(tx + 26, ty + 4, tx + 38, ty + 16, (242, 132, 42))


def scene_gaza(x, y, w, h):
    box(x, y, x + w, y + h, (96, 110, 128))
    box(x, y + h - 16, x + w, y + h, (58, 118, 158))
    # tent half-sunk
    shape([(x + 34, y + h - 16), (x + w / 2, y + 14), (x + w - 34, y + h - 16)],
          (206, 178, 128))
    shape([(x + w / 2 - 14, y + h - 16), (x + w / 2, y + 30),
           (x + w / 2 + 14, y + h - 16)], (120, 96, 60))
    stroke([(x + w / 2, y + 14), (x + w / 2, y + 6)], (90, 70, 40), 2)
    random.seed(9)
    for _ in range(22):
        rx = random.uniform(x + 4, x + w - 8)
        ry = random.uniform(y + 4, y + h - 24)
        stroke([(rx, ry), (rx - 4, ry + 11)], (190, 220, 245), 2)
    for i in range(3):
        stroke([(x + 12 + i * 8, y + h - 10), (x + w - 12 - i * 8, y + h - 10)],
               (150, 200, 232), 2)


def scene_estonia(x, y, w, h):
    box(x, y, x + w, y + h, (212, 220, 228))
    box(x, y + h - 15, x + w, y + h, (118, 124, 132))
    for i in range(4):
        bx = x + 8 + i * 52
        box(bx, y + 20, bx + 40, y + h - 15, (170, 176, 184), (110, 116, 124), 1)
    box(x + w / 2 - 36, y + 26, x + w / 2 + 36, y + 46, RED)
    text(x + w / 2, y + 36, "CLOSED", font(COND_BLACK, 13),
         (255, 255, 255), "mm")
    # razor wire
    for i in range(7):
        stroke([(x + 8 + i * 30, y + 8), (x + 22 + i * 30, y + 17)],
               (90, 96, 104), 2)
        stroke([(x + 22 + i * 30, y + 8), (x + 8 + i * 30, y + 17)],
               (90, 96, 104), 2)
    # flag stripe
    box(x + 8, y + h - 13, x + 44, y + h - 9, (30, 90, 180))
    box(x + 8, y + h - 9, x + 44, y + h - 5, (20, 20, 20))
    box(x + 8, y + h - 5, x + 44, y + h - 1, (255, 255, 255))


def scene_epstein(x, y, w, h):
    box(x, y, x + w, y + h, (228, 234, 240))
    shape([(x + 18, y + 18), (x + w - 18, y + 18), (x + w / 2, y + 5)],
          (168, 174, 184))
    for i in range(5):
        box(x + 34 + i * 34, y + 20, x + 42 + i * 34, y + h - 18,
            (205, 212, 224), (168, 174, 184), 1)
    # sealed file leaning by the columns
    box(x + w - 48, y + 21, x + w - 24, y + h - 19, (255, 255, 255), RULE, 1)
    disc(x + w - 41, y + 25, x + w - 31, y + 35, RED)
    box(x + 12, y + h - 16, x + w - 12, y + h - 4, NAVY)
    text(x + w / 2, y + h - 10, "TO TRUMP'S DESK", font(COND_BLACK, 10),
         (255, 255, 255), "mm")


def scene_australia(x, y, w, h):
    box(x, y, x + w, y + h, (250, 226, 170))
    disc(x + w - 52, y + 6, x + w - 14, y + 44, (242, 140, 40))
    shape([(x, y + h), (x + 60, y + 30), (x + 130, y + h)], (196, 120, 60))
    shape([(x + 90, y + h), (x + w - 24, y + 38), (x + w, y + h)],
          (172, 96, 48))
    # thermometer
    tx = x + 26
    box(tx, y + 8, tx + 8, y + h - 16, (255, 255, 255), (120, 90, 60), 1)
    box(tx + 2, y + 16, tx + 6, y + h - 16, RED)
    disc(tx - 4, y + h - 20, tx + 12, y + h - 4, RED)


def scene_hormuz(x, y, w, h):
    box(x, y, x + w, y + h, (208, 226, 238))
    disc(x + 30, y + 5, x + 54, y + 29, (246, 202, 82))
    box(x, y + h - 17, x + w, y + h, SEA)
    shape([(x + 12, y + h - 17), (x + w - 26, y + h - 17),
           (x + w - 44, y + h - 29), (x + 32, y + h - 29)], (30, 44, 66))
    for i in range(3):
        disc(x + 48 + i * 34, y + h - 33, x + 74 + i * 34, y + h - 20,
             (222, 152, 72))
    box(x + w - 52, y + h - 45, x + w - 38, y + h - 27, (242, 242, 242))
    box(x + w - 52, y + h - 45, x + w - 38, y + h - 39, RED)
    # naval mine
    mx, my = x + w - 24, y + h - 9
    disc(mx - 7, my - 7, mx + 7, my + 7, (28, 28, 28))
    for ang in range(0, 360, 45):
        stroke([(mx, my),
                (mx + 11 * math.cos(math.radians(ang)),
                 my + 11 * math.sin(math.radians(ang)))], (28, 28, 28), 2)


def scene_riyadh(x, y, w, h):
    box(x, y, x + w, y + h, NIGHT)
    box(x + w - 56, y + 6, x + w - 16, y + h, (54, 62, 88))
    for wy in range(4):
        box(x + w - 48, y + 14 + wy * 12, x + w - 40, y + 20 + wy * 12,
            (242, 202, 92))
        box(x + w - 32, y + 14 + wy * 12, x + w - 24, y + 20 + wy * 12,
            (242, 202, 92))
    box(x + 12, y + 26, x + 42, y + h, (46, 54, 82))
    box(x + 52, y + 38, x + 74, y + h, (46, 54, 82))
    disc(x + w - 86, y + 4, x + w - 52, y + 24, (112, 118, 132))
    shape([(x + 26, y + 14), (x + w - 68, y + 12), (x + w - 64, y + 18),
           (x + 26, y + 20)], (242, 172, 82))
    disc(x + w - 70, y + 8, x + w - 58, y + 20, (252, 212, 112))
    disc(x + 16, y + 6, x + 30, y + 20, (242, 220, 160))

# ---------------- cards ----------------
def lead_card(x, y, w, num, kicker, headline, body, source, chip_label,
              chip_fill, scene, figure):
    box(x - 5, y - 4, x + w + 5, y + 194, CARD, RULE, 1)
    scene(x, y, w, 74)
    number_disc(x + 14, y + 14, num)
    badge(x + w - 6, y + 6, figure)
    yy = y + 81
    text(x, yy, kicker, font(COND_BLACK, 10.5), RED)
    yy = text_block(x, yy + 13, headline, font(SERIF_BOLD, 19.5), w, 22,
                    INK, 2)
    yy = text_block(x, yy + 2, body, font(SANS_TEXT, 10.8), w, 13.5, SOFT, 3)
    text(x, yy + 4, source, font(SANS_TEXT, 9), FAINT)
    pill(x + w - width_of(chip_label, font(COND_BOLD, 9.5)) - 10, yy + 2,
         chip_label, chip_fill)
    return yy + 20


def mid_card(x, y, w, num, kicker, headline, body, source, scene, figure):
    box(x - 4, y - 3, x + w + 4, y + 131, CARD, RULE, 1)
    scene(x, y, w, 48)
    number_disc(x + 12, y + 12, num, 8)
    badge(x + w - 5, y + 5, figure)
    yy = y + 54
    text(x, yy, kicker, font(COND_BLACK, 8.8), RED)
    yy = text_block(x, yy + 11, headline, font(SERIF_BOLD, 13.8), w, 16,
                    INK, 2)
    yy = text_block(x, yy + 1, body, font(SANS_TEXT, 9.6), w, 12, SOFT, 2)
    text(x, yy + 2, source, font(SANS_TEXT, 8.3), FAINT)
    return yy + 13


lead_y = 188
lead_w = (CONTENT_W - 24) / 3
lead_ends = [
    lead_card(MARGIN, lead_y, lead_w, 1,
              "1 · EUROPE · UKRAINE — WAR",
              "25 killed as strikes hit Ukraine",
              "Ten dead in Kyiv, six at Kharkiv's bus station, four in "
              "Zaporizhzhia; 90+ injured. A drone damaged Germany's embassy "
              "by the Opera; bassist Melnyk, 80, was killed.",
              "SOURCE: BBC · REUTERS", "CONFIRMED", GREEN, scene_kyiv, "25 DEAD"),
    lead_card(MARGIN + lead_w + 12, lead_y, lead_w, 2,
              "2 · EAST ASIA · CHINA — DIPLOMACY",
              "Kim's train heads home Thursday",
              "First North Korean state visit since 1982 ends. Kim told Xi "
              "China ties are his top priority; his train crosses at Dandong "
              "this morning.",
              "SOURCE: KCNA · YONHAP", "TODAY", TEAL, scene_kim, "44 YEARS"),
    lead_card(MARGIN + 2 * (lead_w + 12), lead_y, lead_w, 3,
              "3 · MIDDLE EAST · LEBANON — LAW",
              "UN: war crimes in Lebanon",
              "UN finds reasonable grounds against Israel: 23,000 homes "
              "destroyed, 4,000+ dead since March. Hezbollah attacks on "
              "civilians also war crimes.",
              "SOURCE: OHCHR · AP", "OFFICIAL", NAVY, scene_un, "4,000+ DEAD"),
]
mid_y = max(lead_ends) + 6
stroke([(MARGIN, mid_y - 5), (EDGE - MARGIN, mid_y - 5)], RULE, 1)

mid_w = (CONTENT_W - 36) / 4
mid_rows = [
    [
        (4, "AFRICA · MAURITANIA", "224 feared dead off Mauritania",
         "395 aboard from Senegal; 171 survived. Boat capsized 1 Dec.",
         "BBC", scene_boat, "224"),
        (5, "N. AMERICA · BUSINESS", "Buffett tributes: 'Oracle' dies at 96",
         "Died 1 Dec; his $1.2tn Berkshire trades on under Abel.",
         "BERKSHIRE · AP", scene_buffett, "96"),
        (6, "SOUTH ASIA · INDIA", "Delhi votes today on 850 seats",
         "Upper house decides Thu; lower house passed 363–166.",
         "TIMES OF INDIA", scene_delhi, "850"),
        (7, "SPACE · SCIENCE", "Clipper slingshots past Earth tonight",
         "20:14 UTC, 3,200 km west of Africa; Jupiter orbit Apr 2030.",
         "NASA", scene_clipper, "20:14 UTC"),
    ],
    [
        (8, "EUROPE · SPAIN", "Spain's right lines up 184 seats",
         "PP 132 + Vox 52 after Sunday's vote; Feijóo courts Abascal.",
         "AP · XINHUA", scene_spain, "184"),
        (9, "N. AMERICA · CALIFORNIA", "Storm eases; 1 presumed dead",
         "Thousand Oaks got 10.3 in; man, 72, missing in mudflow.",
         "AP · NWS", scene_california, "10.3 IN"),
        (10, "N. AMERICA · DEFENCE", "Pentagon: China tested space weapon",
         "October test in low orbit can strike satellites, US says.",
         "AP · REUTERS", scene_spaceweapon, "IN ORBIT"),
        (11, "MIDDLE EAST · GAZA", "Storm floods 20,000 Gaza tents",
         "Baby died of cold, MSF says; hospital ER shut by rainwater.",
         "AL JAZEERA · MSF", scene_gaza, "20,000"),
    ],
    [
        (12, "EUROPE · ESTONIA", "Estonia seals its Russia border",
         "Road crossings shut 6+ months; sabotage blamed on Moscow.",
         "AP · ERR", scene_estonia, "6+ MO"),
        (13, "N. AMERICA · U.S. LAW", "Epstein bill lands on Trump's desk",
         "Senate unanimous Wed; House voted 419–4 for files release.",
         "AP", scene_epstein, "419–4"),
        (14, "OCEANIA · AUSTRALIA", "Extreme heat grips eastern Australia",
         "Sydney high-30s Thu, 40°C west Fri; extreme fire danger.",
         "BOM · WEATHERZONE", scene_australia, "40°C"),
        (15, "MIDDLE EAST · HORMUZ", "Oil tops $96 on Hormuz fears",
         "LNG tanker hit leaving strait; Iran claims 2 mine hits.",
         "UKMTO · REUTERS", scene_hormuz, "$96"),
    ],
]
row_y = mid_y
for row in mid_rows:
    ends = []
    for i, (num, kick, head, body, src, scene, fig) in enumerate(row):
        ends.append(mid_card(MARGIN + i * (mid_w + 12), row_y, mid_w,
                             num, kick, head, body, src, scene, fig))
    row_y = max(ends) + 5
    stroke([(MARGIN, row_y - 4), (EDGE - MARGIN, row_y - 4)], RULE, 1)

# ---------------- bottom: Riyadh panel + map + also-rail ----------------
bot_y = row_y + 3
left_w = 352
# Riyadh: scene left, text right
scene_riyadh(MARGIN, bot_y, 168, 62)
number_disc(MARGIN + 12, bot_y + 12, 16, 8)
badge(MARGIN + 163, bot_y + 5, "THU 02:00")
rx = MARGIN + 176
text(rx, bot_y, "16 · MIDDLE EAST · SAUDI ARABIA", font(COND_BLACK, 8.8), RED)
ry = text_block(rx, bot_y + 11, "Missile debris hits Riyadh tower",
                font(SERIF_BOLD, 13.8), left_w - 176, 16, INK, 2)
ry = text_block(rx, ry + 1,
                "Coalition says it destroyed a Houthi cruise missile; "
                "boom and smoke over Olaya.",
                font(SANS_TEXT, 9.6), left_w - 176, 12, SOFT, 3)
text(rx, ry + 2, "SOURCE: REUTERS", font(SANS_TEXT, 8.3), FAINT)

# dotted world map
map_y = bot_y + 66
map_h = 52
box(MARGIN, map_y, MARGIN + left_w, map_y + map_h, (216, 232, 240))
LAND_POLYS = [
    [(0.03, 0.30), (0.10, 0.12), (0.22, 0.10), (0.27, 0.24), (0.24, 0.40),
     (0.17, 0.48), (0.12, 0.44), (0.07, 0.40)],                      # N America
    [(0.20, 0.55), (0.27, 0.55), (0.29, 0.72), (0.25, 0.88), (0.21, 0.78)],  # S America
    [(0.44, 0.22), (0.50, 0.14), (0.56, 0.18), (0.55, 0.30), (0.47, 0.32)],  # Europe
    [(0.45, 0.38), (0.55, 0.36), (0.58, 0.55), (0.53, 0.78), (0.47, 0.62)],  # Africa
    [(0.57, 0.16), (0.78, 0.10), (0.88, 0.22), (0.82, 0.40), (0.70, 0.46),
     (0.60, 0.36)],                                                  # Asia
    [(0.66, 0.46), (0.72, 0.48), (0.70, 0.60), (0.66, 0.54)],         # SE Asia
    [(0.79, 0.62), (0.89, 0.60), (0.90, 0.74), (0.81, 0.76)],         # Oceania
]


def inside(pt, poly):
    x, y = pt
    hit = False
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y):
            xin = x1 + (y - y1) * (x2 - x1) / (y2 - y1)
            if x < xin:
                hit = not hit
    return hit


step = 0.017
gy = step / 2
while gy < 1.0:
    gx = step / 2
    while gx < 1.0:
        if any(inside((gx, gy), p) for p in LAND_POLYS):
            mx = MARGIN + gx * left_w
            my = map_y + gy * map_h
            disc(mx - 1.5, my - 1.5, mx + 1.5, my + 1.5, (150, 140, 112))
        gx += step
    gy += step * 1.45

PINS = {
    1: (0.545, 0.24), 2: (0.79, 0.30), 3: (0.57, 0.32), 4: (0.42, 0.44),
    5: (0.16, 0.30), 6: (0.68, 0.38), 7: (0.36, 0.52), 8: (0.45, 0.28),
    9: (0.075, 0.34), 10: (0.20, 0.13), 11: (0.545, 0.47), 12: (0.52, 0.12),
    13: (0.205, 0.36), 14: (0.855, 0.68), 15: (0.635, 0.36), 16: (0.605, 0.48),
}
for num, (fx, fy) in PINS.items():
    mx = MARGIN + fx * left_w
    my = map_y + fy * map_h
    disc(mx - 5.5, my - 5.5, mx + 5.5, my + 5.5, RED)
    text(mx, my, str(num), font(SANS_BOLD, 6.5), (255, 255, 255), "mm")
text(MARGIN, map_y + map_h + 3, "WHERE IT HAPPENED — PINS 1–16",
     font(COND_BOLD, 8.5), FAINT)

# also-rail 17-48, three terse columns
also_x = MARGIN + left_w + 14
also_w = EDGE - MARGIN - also_x
text(also_x, bot_y, "AND ALSO — STORIES 17–48", font(COND_BLACK, 11.5), RED)
also_items = [
    "17 GENEVA Gukesh must win Game 8 — FIDE",
    "18 YANGON Bus crash kills 24 — AP",
    "19 GAZA Strike kills 2 MSF staff — MSF",
    "20 MORESBY PNG rejects Bougainville — Reuters",
    "21 TAYBEH Pope condemns church fires — AP",
    "22 CAPE TOWN 122 bodies probe — SAPS",
    "23 BARNEGAT Vigil today for officer — AP",
    "24 TEL AVIV Arrow-4 test succeeds — Reuters",
    "25 WASHINGTON Court weighs rifle bans — AP",
    "26 FORT HOOD Execution cleared, due Thu — AP",
    "27 WASHINGTON Huang Senate hearing — Reuters",
    "28 MUMBAI Sensex falls 852 pts — Hindu",
    "29 DETROIT Ford recalls 704k SUVs — NHTSA",
    "30 STOCKHOLM Bad Bunny No.1 again — AP",
    "31 LONDON Tributes to Caine, 93 — BBC",
    "32 KYIV Still awaits 60 Patriots — Reuters",
    "33 BERLIN €6.7bn space defence plan — SZ",
    "34 ANKARA Syrian embassy reopens — Arab News",
    "35 JERUSALEM Eisenkot nears govt — AP",
    "36 BEIRUT Assad adviser sent to France — AJ",
    "37 BANNU Bomb kills 3 schoolchildren — Reuters",
    "38 MEXICO CITY Lawmakers camp in HQ — Reuters",
    "39 ASUNCIÓN Ex-first lady charged — Reuters",
    "40 SEOUL KOSPI +1.22%, fifth gain — Argus",
    "41 TOKYO Yen 161.47, 4-month low — Argus",
    "42 NEW YORK Dow gains a 7th day — Argus",
    "43 KINSHASA Ebola deaths pass 6,000 — WHO",
    "44 OXFORD 'Slopaganda' word of year — OUP",
    "45 WASHINGTON Trump clears Syria aid — Reuters",
    "46 ABU DHABI UAE quits Sudan Quad — Reuters",
    "47 BANJUL Barrow vows term limits — Reuters",
    "48 SANTIAGO Chile fines runners $50k — Reuters",
]
also_col_w = also_w / 3
for i, item in enumerate(also_items):
    col = i // 11
    row = i % 11
    cx = also_x + col * also_col_w
    cy = bot_y + 16 + row * 11.3
    num, rest = item.split(" ", 1)
    text(cx, cy, num, font(SANS_BOLD, 9.0), RED)
    size = 9.0
    while size > 7.6 and width_of(rest, font(SANS_TEXT, size)) > also_col_w - 24:
        size -= 0.3
    text(cx + 19, cy, rest, font(SANS_TEXT, size), INK)

# ---------------- date check + footer ----------------
check_y = map_y + map_h + 16
box(MARGIN, check_y, EDGE - MARGIN, check_y + 27, (255, 255, 255), RULE, 1)
text(MARGIN + 8, check_y + 3, "DATE CHECK — NOT 3 DECEMBER:",
     font(COND_BLACK, 9), RED)
text(MARGIN + 8, check_y + 15,
     "Buffett & Caine died 1 Dec (today: tributes) · Kyiv struck Wed (today: toll counted) · "
     "Boat capsized 1 Dec · UN report 1 Dec (today: reactions) · Alaska M7.4 29 Nov · Fed meets 9 Dec.",
     font(SANS_TEXT, 9), SOFT)
text(MARGIN, check_y + 31,
     "Every story happened or was first reported Thu 3 Dec 2026 in some time zone; "
     "Wed-evening U.S./Europe news is Thu in Asia.",
     font(SANS_TEXT, 8.6), FAINT)
text(MARGIN, check_y + 42,
     "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ outlets · "
     "REPORTED = one outlet · TODAY = scheduled today.",
     font(SANS_TEXT, 8.6), FAINT)
text(EDGE - MARGIN, check_y + 42, "Scenes are original flat drawings",
     font(SANS_TEXT, 8.6), FAINT, "ra")

final = page.resize((EDGE, EDGE), Image.LANCZOS)
out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
final.save(out_path, format="JPEG", quality=82, optimize=True)
print("saved", out_path, os.path.getsize(out_path), "bytes")

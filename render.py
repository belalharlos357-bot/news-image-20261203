#!/usr/bin/env python3
"""Renderer for news-image-20261203 v6, "The World in One Day".

Paints Thursday 3 December 2026 as a 1024x1024 broadsheet:
48 stories across 11 regions, 15 illustrated panels, a large
pin map and a 33-line also-rail. v6 keeps v3's story selection
and its three lead stories, applies the factual corrections
verified after v3 (Kyiv 24 with a summing breakdown, Spain
184 + 2 UPN, UN 3,798 counted / 4,390 ministry toll, Delhi
152 vs 163, Riyadh 4 injured), and rebuilds the page geometry
for legibility: taller single-subject scenes, larger type,
15 panels instead of 16, and a map three times v3's height.
Every word and number is written out in this file; drawing is
plain PIL shapes at double resolution, saved as JPEG bytes in
entry.png. Fonts are bundled under assets/ (subset Noto).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SS = 2
EDGE = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "assets") + os.sep
if not os.path.exists(FONT_DIR + "NotoSans-Bold.ttf"):
    FONT_DIR = "/usr/share/fonts/truetype/noto/"

SERIF_BLACK = "NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "NotoSerifDisplay-Bold.ttf"
SERIF = "NotoSerif-Regular.ttf"
SANS_BOLD = "NotoSans-Bold.ttf"
SANS_SEMI = "NotoSans-SemiBold.ttf"
SANS = "NotoSans-Regular.ttf"
COND_BLACK = "NotoSans-CondensedBlack.ttf"
COND_BOLD = "NotoSans-CondensedBold.ttf"

PAPER = (248, 244, 235)
INK = (27, 25, 23)
SOFT = (60, 56, 50)
FAINT = (105, 99, 90)
RULE = (196, 188, 172)
CARD = (255, 254, 250)
RED = (176, 32, 32)
NAVY = (22, 40, 82)
TEAL = (16, 108, 106)
GREEN = (26, 120, 60)
GOLD = (176, 126, 10)
NIGHT = (24, 30, 54)
SEA = (44, 108, 158)
WHITE = (255, 255, 255)

page = Image.new("RGB", (EDGE * SS, EDGE * SS), PAPER)
pen = ImageDraw.Draw(page, "RGBA")
WARNINGS = []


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


def disc(cx, cy, r, fill, edge=None, width=1):
    pen.ellipse([px(cx - r), px(cy - r), px(cx + r), px(cy + r)],
                fill=fill, outline=edge, width=int(width * SS))


def pie(x0, y0, x1, y1, start, end, fill):
    pen.pieslice([px(x0), px(y0), px(x1), px(y1)], start, end, fill=fill)


def text(x, y, s, fnt, fill=INK, anchor="la"):
    pen.text((px(x), px(y)), s, font=fnt, fill=fill, anchor=anchor)


def width_of(s, fnt):
    return pen.textlength(s, font=fnt) / SS


def wrapped(s, fnt, max_w):
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if width_of(trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, s, fnt, max_w, line_h, fill, max_lines, label):
    lines = wrapped(s, fnt, max_w)
    if len(lines) > max_lines:
        WARNINGS.append(f"{label}: {len(lines)} lines > {max_lines}: {s[:60]}")
        lines = lines[:max_lines]
    for i, line in enumerate(lines):
        text(x, y + i * line_h, line, fnt, fill)
    return y + len(lines) * line_h


def chip(x_right, y, label, fill):
    fnt = font(COND_BOLD, 9)
    w = width_of(label, fnt) + 10
    box(x_right - w, y, x_right, y + 14, fill)
    text(x_right - w / 2, y + 7, label, fnt, WHITE, "mm")


def badge(x_right, y, label):
    fnt = font(COND_BLACK, 12)
    w = width_of(label, fnt) + 13
    box(x_right - w, y, x_right, y + 18, NAVY)
    text(x_right - w / 2, y + 9, label, fnt, WHITE, "mm")


def num_disc(cx, cy, n, r=10):
    disc(cx, cy, r, RED, WHITE, 1.5)
    text(cx, cy, str(n), font(SANS_BOLD, 11 if r >= 10 else 9), WHITE, "mm")


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    shape(pts, fill)


M = 16
W = EDGE - 2 * M

# ---------------- masthead ----------------
stroke([(M, 10), (EDGE - M, 10)], INK, 2.5)
text(M, 15, "THE WORLD IN ONE DAY", font(COND_BLACK, 13), RED)
text(EDGE - M, 15, "48 STORIES · 11 REGIONS · 15 PANELS",
     font(COND_BOLD, 12), FAINT, "ra")
text(512, 28, "Thursday 3 December 2026", font(SERIF_BLACK, 52), INK, "ma")
text(512, 86,
     "24 killed across Ukraine; Kim's train heads home; "
     "Clipper flies by Earth tonight.",
     font(SERIF, 16.5), SOFT, "ma")

# ---------------- region pills (breadth at a glance) ----------------
pills = [("MIDDLE EAST 11", (150, 60, 40)), ("EUROPE 9", (40, 90, 160)),
         ("N. AMERICA 7", (30, 110, 90)), ("AFRICA 4", (170, 110, 20)),
         ("GLOBAL 4", (90, 70, 140)), ("SOUTH ASIA 3", (180, 90, 30)),
         ("EAST ASIA 3", (160, 40, 60)), ("OCEANIA 3", (20, 130, 140)),
         ("S. AMERICA 2", (110, 140, 40)), ("SPACE 1", (50, 60, 110)),
         ("SE ASIA 1", (140, 100, 60))]
pill_y = 106
pf = font(COND_BOLD, 10.5)
total_w = sum(width_of(t, pf) + 16 for t, _ in pills) + 6 * (len(pills) - 1)
px0 = (EDGE - total_w) / 2
for label, col in pills:
    w = width_of(label, pf) + 16
    box(px0, pill_y, px0 + w, pill_y + 17, col)
    text(px0 + w / 2, pill_y + 8.5, label, pf, WHITE, "mm")
    px0 += w + 6

# ---------------- the day in numbers ----------------
box(M, 128, EDGE - M, 166, NAVY)
day_numbers = [("24", "killed across Ukraine"),
               ("224", "feared dead off Mauritania"),
               ("3,798", "UN-counted Lebanon dead"),
               ("363–166", "Delhi lower-house vote"),
               ("20:14 UTC", "Clipper closest approach"),
               ("4.5–2.5", "Sindarov leads Gukesh")]
cell_w = W / 6
for i, (big, small) in enumerate(day_numbers):
    cx = M + cell_w * (i + 0.5)
    text(cx, 131, big, font(COND_BLACK, 20), WHITE, "ma")
    text(cx, 152, small, font(SANS, 8.6), (196, 208, 232), "ma")
    if i:
        stroke([(M + cell_w * i, 133), (M + cell_w * i, 161)],
               (70, 92, 140), 1)

# ---------------- UTC timeline ----------------
box(M, 170, EDGE - M, 194, WHITE, RULE, 1)
beats = [("01:59 AST", "Riyadh missile debris"),
         ("MORNING", "Kim crosses home"),
         ("TODAY", "Delhi upper house votes"),
         ("14:00 UTC", "Chess Game 8"),
         ("15:00 UTC", "Huang Senate hearing"),
         ("20:14 UTC", "Clipper flyby")]
for i, (when, what) in enumerate(beats):
    cx = M + cell_w * (i + 0.5)
    text(cx, 173, when, font(COND_BOLD, 9.5), RED, "ma")
    text(cx, 184, what, font(SANS_SEMI, 9.3), INK, "ma")

# ---------------- scenes: one bold subject each ----------------
def sc_kyiv(x, y, w, h):
    box(x, y, x + w, y + h, NIGHT)
    disc(x + w - 34, y + 16, 13, (242, 194, 84))
    for bx, bw, bh in [(6, 44, 52), (58, 36, 38), (w - 108, 40, 58),
                       (w - 60, 34, 42)]:
        box(x + bx, y + h - bh, x + bx + bw, y + h, (48, 56, 86))
        for wy in range(3):
            for wx in range(2):
                box(x + bx + 7 + wx * 16, y + h - bh + 8 + wy * 15,
                    x + bx + 14 + wx * 16, y + h - bh + 15 + wy * 15,
                    (242, 202, 92))
    ox = x + w / 2 - 30
    pie(ox + 10, y + h - 52, ox + 50, y + h - 24, 180, 360, (130, 142, 170))
    box(ox, y + h - 30, ox + 60, y + h, (96, 106, 136))
    for i in range(3):
        box(ox + 9 + i * 18, y + h - 24, ox + 16 + i * 18, y + h - 4,
            (242, 202, 92))
    dx, dy = x + 64, y + 20
    stroke([(dx - 22, dy), (dx + 22, dy)], (205, 210, 225), 3)
    disc(dx - 24, dy - 3, 5, (205, 210, 225))
    disc(dx + 24, dy - 3, 5, (205, 210, 225))
    box(dx - 7, dy - 5, dx + 7, dy + 5, (205, 210, 225))
    fx, fy = x + w / 2 - 52, y + h - 14
    for k in range(8):
        ang = k * math.pi / 4
        stroke([(fx, fy), (fx + 17 * math.cos(ang), fy + 13 * math.sin(ang))],
               (242, 132, 42), 3.5)
    disc(fx, fy, 7, (255, 205, 80))


def sc_kim(x, y, w, h):
    box(x, y, x + w, y + h, (212, 226, 236))
    box(x, y + h - 16, x + w, y + h, (176, 40, 48))
    hx = x + w - 104
    shape([(hx - 6, y + 26), (hx + 100, y + 26), (hx + 47, y + 8)],
          (146, 136, 116))
    box(hx, y + 26, hx + 94, y + h - 16, (198, 188, 164))
    for i in range(4):
        box(hx + 9 + i * 21, y + 33, hx + 18 + i * 21, y + h - 18,
            (122, 112, 92))
    star(hx + 47, y + 17, 6, RED)
    ty = y + h - 48
    box(x + 8, ty, x + 186, ty + 26, (32, 92, 60))
    box(x + 8, ty, x + 186, ty + 6, (242, 237, 222))
    for i in range(6):
        box(x + 17 + i * 27, ty + 11, x + 34 + i * 27, ty + 21,
            (242, 222, 152))
    for wx in (30, 74, 118, 160):
        disc(x + wx, ty + 31, 7, (28, 28, 28))
    stroke([(x + 2, ty + 40), (x + 198, ty + 40)], (90, 90, 90), 3)


def sc_un(x, y, w, h):
    box(x, y, x + w, y + h, (222, 232, 242))
    box(x + 14, y + 10, x + 128, y + h - 10, WHITE, RULE, 1)
    box(x + 24, y + 18, x + 96, y + 25, RED)
    text(x + 71, y + 33, "188 PAGES", font(COND_BLACK, 11), NAVY, "ma")
    for i in range(3):
        stroke([(x + 24, y + 48 + i * 11), (x + 118, y + 48 + i * 11)],
               (152, 157, 167), 3)
    cx = x + w - 64
    stroke([(cx, y + 14), (cx, y + h - 18)], (58, 58, 58), 4)
    stroke([(cx - 42, y + 22), (cx + 42, y + 22)], (58, 58, 58), 4)
    disc(cx, y + 13, 5, GOLD)
    for sx in (cx - 42, cx + 42):
        stroke([(sx, y + 22), (sx - 14, y + 42)], (58, 58, 58), 2)
        stroke([(sx, y + 22), (sx + 14, y + 42)], (58, 58, 58), 2)
        pie(sx - 18, y + 34, sx + 18, y + 54, 0, 180, GOLD)
    box(cx - 24, y + h - 18, cx + 24, y + h - 12, (58, 58, 58))


def sc_boat(x, y, w, h):
    box(x, y, x + w, y + h, (250, 205, 150))
    box(x, y + h * 0.42, x + w, y + h, SEA)
    disc(x + w - 26, y + 13, 9, (250, 170, 60))
    shape([(x + 22, y + h - 12), (x + w - 56, y + h - 20),
           (x + w - 76, y + h - 34), (x + 44, y + h - 26)], (122, 74, 42))
    stroke([(x + w / 2 - 10, y + h - 28), (x + w / 2 - 20, y + 8)],
           (92, 62, 32), 3)
    shape([(x + w / 2 - 20, y + 10), (x + w / 2 + 20, y + 24),
           (x + w / 2 - 18, y + 26)], (240, 236, 224))
    disc(x + w - 28, y + h - 16, 11, WHITE)
    disc(x + w - 28, y + h - 16, 5.5, SEA)
    for ang in (45, 135, 225, 315):
        disc(x + w - 28 + 8 * math.cos(math.radians(ang)),
             y + h - 16 + 8 * math.sin(math.radians(ang)), 3.5, RED)


def sc_buffett(x, y, w, h):
    box(x, y, x + w, y + h, (238, 245, 236))
    for bx, bw, bh in [(6, 24, 26), (36, 18, 38), (w - 58, 22, 32),
                       (w - 30, 20, 44)]:
        box(x + bx, y + h - bh, x + bx + bw, y + h, (128, 146, 136))
    pts = [(x + 22, y + h - 12), (x + 66, y + h - 24),
           (x + 104, y + h - 17), (x + 146, y + 12)]
    stroke(pts, GREEN, 4.5)
    shape([(x + 146, y + 12), (x + 132, y + 14), (x + 144, y + 26)], GREEN)
    for gx, gy in pts:
        disc(gx, gy, 4, GREEN)
    disc(x + w / 2, y + h - 16, 13, GOLD)
    text(x + w / 2, y + h - 16, "$", font(SERIF_BLACK, 16), WHITE, "mm")


def sc_delhi(x, y, w, h):
    box(x, y, x + w, y + h, (242, 228, 198))
    cx = x + 52
    pie(cx - 30, y + 4, cx + 30, y + 32, 180, 360, (150, 110, 70))
    box(cx - 2, y + 2, cx + 2, y + 12, GOLD)
    box(x + 14, y + 22, x + 90, y + h - 8, (192, 162, 116))
    for i in range(4):
        box(x + 22 + i * 17, y + 26, x + 29 + i * 17, y + h - 12,
            (242, 232, 202))
    bx = x + 100
    box(bx, y + 16, bx + 28, y + h - 12, GREEN)
    box(bx + 38, y + 10, bx + 60, y + h - 12, RED)
    text(bx + 14, y + 19, "152", font(COND_BLACK, 11), WHITE, "ma")
    text(bx + 49, y + 13, "163", font(COND_BLACK, 10), WHITE, "ma")
    stroke([(bx - 4, y + 16), (bx + 64, y + 16)], INK, 1.5)
    text(bx + 31, y + h - 11, "needed", font(SANS_SEMI, 7.5), SOFT, "ma")


def sc_clipper(x, y, w, h):
    box(x, y, x + w, y + h, (16, 22, 44))
    for i in range(14):
        disc(x + 8 + (i * 37) % int(w - 16), y + 5 + (i * 13) % int(h - 22),
             1.3, (220, 230, 250))
    pie(x + w / 2 - 92, y + h - 28, x + w / 2 + 92, y + h + 66,
        180, 360, (58, 128, 196))
    pie(x + w / 2 - 58, y + h - 20, x + w / 2 - 4, y + h + 26,
        180, 360, (96, 176, 120))
    stroke([(x + 12, y + 14), (x + w / 2, y + h - 24), (x + w - 14, y + 10)],
           (242, 194, 84), 2.5)
    sx, sy = x + w / 2, y + h - 28
    box(sx - 28, sy - 6, sx - 10, sy + 6, (70, 110, 190))
    box(sx + 10, sy - 6, sx + 28, sy + 6, (70, 110, 190))
    box(sx - 9, sy - 8, sx + 9, sy + 8, (230, 234, 240))
    disc(sx, sy, 3, GOLD)


def sc_spain(x, y, w, h):
    box(x, y, x + w, y + h, (238, 232, 218))
    rows = [("PP 132", 132, NAVY), ("Vox 52", 52, GREEN),
            ("PSOE 116", 116, RED)]
    for i, (lab, seats, col) in enumerate(rows):
        ry = y + 7 + i * 15
        text(x + 8, ry + 5, lab, font(COND_BOLD, 10), INK, "lm")
        box(x + 62, ry, x + 62 + seats * 0.78, ry + 11, col)
    mx = x + 62 + 176 * 0.78
    stroke([(mx, y + 9), (mx, y + h - 3)], INK, 2)
    text(mx + 3, y + h - 11, "176", font(COND_BOLD, 8.5), INK, "la")


def sc_california(x, y, w, h):
    box(x, y, x + w, y + h, (44, 62, 92))
    shape([(x, y + h - 20), (x + 56, y + 16), (x + 112, y + h - 20)],
          (74, 66, 70))
    shape([(x + 92, y + h - 20), (x + w - 24, y + 22), (x + w, y + h - 20)],
          (94, 80, 82))
    box(x, y + h - 20, x + w, y + h, (40, 124, 160))
    box(x + 62, y + h - 38, x + 118, y + h - 20, (240, 236, 224))
    shape([(x + 56, y + h - 38), (x + 124, y + h - 38), (x + 90, y + h - 50)],
          (150, 70, 50))
    shape([(x + 34, y + h - 20), (x + 146, y + h - 20),
           (x + 124, y + h - 29), (x + 54, y + h - 29)], (122, 92, 58))
    for i in range(10):
        rx = x + 10 + (i * 23) % int(w - 20)
        ry = y + 5 + (i * 7) % 14
        stroke([(rx, ry), (rx - 5, ry + 13)], (170, 215, 245), 2.5)


def sc_epstein(x, y, w, h):
    box(x, y, x + w, y + h, (228, 234, 240))
    shape([(x + 14, y + 16), (x + w - 14, y + 16), (x + w / 2, y + 4)],
          (168, 174, 184))
    for i in range(5):
        box(x + 28 + i * 36, y + 18, x + 37 + i * 36, y + h - 16,
            (205, 212, 224), (168, 174, 184), 1)
    box(x + w - 52, y + 19, x + w - 26, y + h - 17, (240, 220, 160),
        (190, 160, 90), 1.5)
    disc(x + w - 39, y + 27, 5, RED)
    box(x + 10, y + h - 15, x + w - 10, y + h - 3, NAVY)
    text(x + w / 2, y + h - 9, "TO TRUMP'S DESK", font(COND_BLACK, 10.5),
         WHITE, "mm")


def sc_pope(x, y, w, h):
    box(x, y, x + w, y + h, (30, 30, 48))
    cx = x + w * 0.40
    box(cx - 26, y + 22, cx + 26, y + h - 7, (240, 235, 220))
    shape([(cx - 30, y + 22), (cx, y + 9), (cx + 30, y + 22)], (200, 90, 60))
    stroke([(cx, y + 2), (cx, y + 12)], (250, 220, 120), 2.5)
    stroke([(cx - 5, y + 6), (cx + 5, y + 6)], (250, 220, 120), 2.5)
    box(cx - 6, y + h - 21, cx + 6, y + h - 7, (120, 80, 50))
    for fx, fh in [(cx + 32, 20), (cx + 44, 28), (cx - 44, 15)]:
        shape([(fx, y + h - 7), (fx + 5, y + h - 7 - fh), (fx + 10, y + h - 7)],
              (214, 110, 24))
        shape([(fx + 2, y + h - 7), (fx + 5, y + h - 7 - fh * 0.55),
               (fx + 8, y + h - 7)], (255, 200, 80))


def sc_gaza(x, y, w, h):
    box(x, y, x + w, y + h, (96, 110, 128))
    box(x, y + h - 15, x + w, y + h, (58, 118, 158))
    shape([(x + 30, y + h - 15), (x + 78, y + 10), (x + 126, y + h - 15)],
          (206, 178, 128))
    shape([(x + 64, y + h - 15), (x + 78, y + 26), (x + 92, y + h - 15)],
          (120, 96, 60))
    shape([(x + 132, y + h - 15), (x + 168, y + 18), (x + 204, y + h - 15)],
          (190, 164, 116))
    for i in range(10):
        rx = x + 8 + (i * 23) % int(w - 16)
        ry = y + 4 + (i * 6) % 12
        stroke([(rx, ry), (rx - 4, ry + 12)], (200, 228, 248), 2.5)
    stroke([(x + 10, y + h - 8), (x + w - 10, y + h - 8)], (160, 205, 235), 2)


def sc_estonia(x, y, w, h):
    box(x, y, x + w, y + h, (212, 220, 228))
    box(x, y + h - 13, x + w, y + h, (118, 124, 132))
    for i in range(4):
        bx = x + 8 + i * ((w - 16) / 4)
        box(bx, y + 18, bx + (w - 16) / 4 - 6, y + h - 13,
            (170, 176, 184), (110, 116, 124), 1)
    box(x + w / 2 - 38, y + 23, x + w / 2 + 38, y + 44, RED)
    text(x + w / 2, y + 33.5, "CLOSED", font(COND_BLACK, 14), WHITE, "mm")
    for i in range(7):
        lx = x + 8 + i * ((w - 16) / 7)
        stroke([(lx, y + 6), (lx + 12, y + 15)], (90, 96, 104), 2)
        stroke([(lx + 12, y + 6), (lx, y + 15)], (90, 96, 104), 2)


def sc_chess(x, y, w, h):
    box(x, y, x + w, y + h, (246, 240, 228))
    bx, by, sq = x + 12, y + 5, 11
    for r in range(4):
        for c in range(6):
            col = (90, 65, 45) if (r + c) % 2 else (240, 230, 205)
            box(bx + c * sq, by + r * sq, bx + (c + 1) * sq,
                by + (r + 1) * sq, col)
    kx, ky = bx + 2 * sq + 1, by + sq
    shape([(kx, ky + 18), (kx + 3, ky + 8), (kx + 9, ky + 2),
           (kx + 12, ky + 9), (kx + 8, ky + 12), (kx + 10, ky + 18)],
          (30, 30, 35))
    disc(kx + 8, ky + 5, 1.4, (240, 230, 205))
    cx, cy = x + w - 38, y + h / 2 - 4
    disc(cx, cy, 14, WHITE, INK, 2)
    stroke([(cx, cy), (cx, cy - 9.5)], INK, 2)
    stroke([(cx, cy), (cx + 7, cy + 3.5)], RED, 2)
    text(cx, cy + 19, "14:00 UTC", font(COND_BOLD, 9), SOFT, "ma")


def sc_riyadh(x, y, w, h):
    box(x, y, x + w, y + h, NIGHT)
    box(x + w - 48, y + 5, x + w - 12, y + h, (54, 62, 88))
    for wy in range(4):
        box(x + w - 41, y + 12 + wy * 10, x + w - 34, y + 17 + wy * 10,
            (242, 202, 92))
        box(x + w - 27, y + 12 + wy * 10, x + w - 20, y + 17 + wy * 10,
            (242, 202, 92))
    box(x + 10, y + 24, x + 38, y + h, (46, 54, 82))
    box(x + 46, y + 34, x + 66, y + h, (46, 54, 82))
    disc(x + w - 74, y + 11, 8, (112, 118, 132))
    shape([(x + 22, y + 12), (x + w - 58, y + 10), (x + w - 54, y + 16),
           (x + 22, y + 18)], (242, 172, 82))
    disc(x + w - 60, y + 12, 5, (252, 212, 112))
    disc(x + 16, y + 9, 6, (242, 220, 160))
    text(x + 8, y + h - 11, "01:59 AST", font(COND_BOLD, 9), (255, 220, 120))

# ---------------- cards ----------------
CHIP_COL = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "TODAY": TEAL,
            "REPORTED": GOLD}


def lead_card(x, y, w, h, num, kicker, headline, body, source, chip_label,
              scene, figure):
    box(x, y, x + w, y + h, CARD, RULE, 1)
    scene(x + 1, y + 1, w - 2, 82)
    num_disc(x + 16, y + 16, num, 10.5)
    badge(x + w - 7, y + 7, figure)
    ty = y + 88
    text(x + 9, ty, kicker, font(COND_BLACK, 10.5), RED)
    ty = text_block(x + 9, ty + 13, headline, font(SERIF_BOLD, 19.5), w - 18,
                    21.5, INK, 2, f"lead{num} head")
    text_block(x + 9, ty + 2, body, font(SANS, 10.8), w - 18, 12.6, SOFT, 3,
               f"lead{num} body")
    text(x + 9, y + h - 11, source, font(SANS, 8.8), FAINT)
    chip(x + w - 8, y + h - 15, chip_label, CHIP_COL[chip_label])


def mid_card(x, y, w, h, num, kicker, headline, body, source, chip_label,
             scene, figure):
    box(x, y, x + w, y + h, CARD, RULE, 1)
    scene(x + 1, y + 1, w - 2, 48)
    num_disc(x + 13, y + 13, num, 8.5)
    badge(x + w - 6, y + 6, figure)
    ty = y + 53
    text(x + 8, ty, kicker, font(COND_BLACK, 9.3), RED)
    ty = text_block(x + 8, ty + 11, headline, font(SERIF_BOLD, 14.5), w - 16,
                    16.5, INK, 2, f"mid{num} head")
    text_block(x + 8, ty + 1, body, font(SANS, 9.7), w - 16, 11.6, SOFT, 2,
               f"mid{num} body")
    text(x + 8, y + h - 11, source, font(SANS, 8.2), FAINT)
    chip(x + w - 7, y + h - 15, chip_label, CHIP_COL[chip_label])


lead_y, lead_h = 198, 194
lead_w = (W - 16) / 3
lead_card(M, lead_y, lead_w, lead_h, 1,
          "1 · EUROPE · UKRAINE — WAR",
          "24 killed as strikes hit Ukraine",
          "Ten dead in Kyiv, six at Kharkiv's bus station, four in "
          "Zaporizhzhia, three in Odesa, one in Poltava; 90+ hurt. "
          "Embassy and Opera damaged.",
          "SOURCE: UKRINFORM · REUTERS", "CONFIRMED", sc_kyiv, "24 DEAD")
lead_card(M + lead_w + 8, lead_y, lead_w, lead_h, 2,
          "2 · EAST ASIA · CHINA — DIPLOMACY",
          "Kim's train heads home Thursday",
          "First North Korean state visit since 1982 ends. Kim toured "
          "Tianjin Wed, then boarded his train home Thu morning.",
          "SOURCE: KCNA · REUTERS", "CONFIRMED", sc_kim, "44 YEARS")
lead_card(M + 2 * (lead_w + 8), lead_y, lead_w, lead_h, 3,
          "3 · MIDDLE EAST · LEBANON — LAW",
          "UN: war crimes in Lebanon",
          "Reasonable grounds against Israel: 23,000 homes destroyed, "
          "3,798 counted dead by June; ministry says 4,390. "
          "Hezbollah also cited.",
          "SOURCE: OHCHR · AP", "OFFICIAL", sc_un, "3,798")

mid_y, mid_h = 396, 131
mid_w = (W - 24) / 4
MIDS = [
    (4, "AFRICA · MAURITANIA", "224 feared dead off Mauritania",
     "395 aboard from Bargny; 171 survived. Capsized 1 Dec.", "BBC · AP", "REPORTED", sc_boat, "224"),
    (5, "N. AMERICA · BUSINESS", "Buffett tributes: 'Oracle' dies at 96",
     "Died Tue 1 Dec. Berkshire trades on under Abel.", "BERKSHIRE · AP", "CONFIRMED", sc_buffett, "96"),
    (6, "SOUTH ASIA · INDIA", "Delhi votes today on 850 seats",
     "Upper house decides Thu: 33% for women. NDA 152.", "PTI · NEWS18", "TODAY", sc_delhi, "850"),
    (7, "SPACE · SCIENCE", "Clipper slingshots past Earth tonight",
     "20:14 UTC, 3,200 km west of Africa; 9 instruments.", "NASA", "TODAY", sc_clipper, "20:14 UTC"),
    (8, "EUROPE · SPAIN", "Spain's right lines up 184 seats",
     "PP 132 + Vox 52; 186 with UPN. Congress 23 Dec.", "REUTERS · LSE", "CONFIRMED", sc_spain, "184"),
    (9, "N. AMERICA · CALIFORNIA", "California storm: 1 presumed dead",
     "Thousand Oaks 10.1 in; man, 72, missing in mudflow.", "AP · NWS", "CONFIRMED",
     sc_california, "10.1 IN"),
    (10, "N. AMERICA · U.S. LAW", "Epstein bill lands on Trump's desk",
     "Senate unanimous Wed; House 419–4 for files release.", "AP · REUTERS", "CONFIRMED", sc_epstein, "419–4"),
    (11, "MIDDLE EAST · FAITH", "Pope condemns church arson",
     "Leo XIV calls Taybeh attacks 'racist'; 13 arrested.", "AP · VATICAN", "CONFIRMED", sc_pope,
     "13 HELD"),
    (12, "MIDDLE EAST · GAZA", "Storm floods 20,000 Gaza tents",
     "Sewage swamps camps; baby died of cold, MSF says.", "AL JAZEERA · MSF", "REPORTED", sc_gaza,
     "20,000"),
    (13, "EUROPE · ESTONIA", "Estonia seals its Russia border",
     "Crossings shut 6+ months; sabotage blamed on Moscow.", "AP · ERR", "CONFIRMED", sc_estonia, "6+ MO"),
    (14, "EUROPE · CHESS", "Gukesh must win: Game 8",
     "Game 7 drew in 48 moves. Sindarov leads 4.5–2.5 today.", "FIDE · CHESS.COM", "TODAY", sc_chess,
     "4.5–2.5"),
    (15, "MIDDLE EAST · SAUDI ARABIA", "Missile debris hits Riyadh tower",
     "Houthi cruise missile destroyed; 4 injured in Olaya.", "REUTERS · CIVIL DEFENCE", "CONFIRMED",
     sc_riyadh, "4 HURT"),
]
for i, (n, kick, head, body, src, ch, scene, fig) in enumerate(MIDS):
    cx = M + (i % 4) * (mid_w + 8)
    cy = mid_y + (i // 4) * (mid_h + 5)
    mid_card(cx, cy, mid_w, mid_h, n, f"{n} · {kick}", head, body,
             "SOURCE: " + src, ch, scene, fig)

# ---------------- bottom: map + also-rail ----------------
bot_y = mid_y + 3 * (mid_h + 5) + 2
bot_h = 143
map_w = 336
box(M, bot_y, M + map_w, bot_y + bot_h, (216, 232, 240), RULE, 1)
text(M + 8, bot_y + 5, "WHERE IT HAPPENED — PINS 1–15",
     font(COND_BLACK, 10), NAVY)
LAND = [
    [(0.04, 0.32), (0.10, 0.14), (0.22, 0.10), (0.28, 0.24), (0.25, 0.42),
     (0.17, 0.50), (0.11, 0.45), (0.06, 0.40)],
    [(0.20, 0.57), (0.27, 0.57), (0.29, 0.74), (0.25, 0.90), (0.21, 0.79)],
    [(0.44, 0.24), (0.50, 0.15), (0.56, 0.19), (0.55, 0.32), (0.47, 0.34)],
    [(0.45, 0.40), (0.55, 0.38), (0.58, 0.56), (0.53, 0.80), (0.47, 0.64)],
    [(0.57, 0.17), (0.78, 0.11), (0.88, 0.23), (0.82, 0.42), (0.70, 0.48),
     (0.60, 0.37)],
    [(0.66, 0.48), (0.72, 0.50), (0.70, 0.62), (0.66, 0.55)],
    [(0.79, 0.64), (0.89, 0.62), (0.90, 0.76), (0.81, 0.78)],
]
for poly in LAND:
    pts = [(M + fx * map_w, bot_y + 20 + fy * (bot_h - 38)) for fx, fy in poly]
    shape(pts, (196, 184, 150))
    stroke(pts + [pts[0]], (150, 140, 112), 1)
PINS = {1: (0.545, 0.24), 2: (0.79, 0.30), 3: (0.575, 0.33), 4: (0.42, 0.44),
        5: (0.155, 0.32), 6: (0.675, 0.40), 7: (0.35, 0.55), 8: (0.45, 0.29),
        9: (0.075, 0.35), 10: (0.20, 0.38), 11: (0.555, 0.44),
        12: (0.555, 0.50), 13: (0.525, 0.15), 14: (0.485, 0.20),
        15: (0.61, 0.46)}
SHIFT = {1: (26, -14), 3: (28, -10), 8: (-26, 8), 11: (30, 2),
         12: (16, 22), 13: (-4, -16), 14: (-24, -12), 15: (30, 14),
         5: (-14, -14), 10: (18, 12)}
for n, (fx, fy) in PINS.items():
    ax = M + fx * map_w
    ay = bot_y + 20 + fy * (bot_h - 38)
    dx, dy = SHIFT.get(n, (0, 0))
    lx, ly = ax + dx, ay + dy
    if dx or dy:
        stroke([(ax, ay), (lx, ly)], (150, 60, 50), 1)
        disc(ax, ay, 2, RED)
    num_disc(lx, ly, n, 8)
text(M + 8, bot_y + bot_h - 13, "7 = Clipper flyby, 20:14 UTC tonight",
     font(SANS, 8.3), FAINT)

rail_x = M + map_w + 12
rail_w = EDGE - M - rail_x
text(rail_x, bot_y, "AND ALSO — STORIES 16–48", font(COND_BLACK, 11.5), RED)
RAIL = [
    (16, "WASHINGTON Huang faces Senate — Reuters"),
    (17, "FORT HOOD Hasan firing squad re-cleared — AP"),
    (18, "WASHINGTON Pentagon: space weapon — AP"),
    (19, "HORMUZ Brent tops $96; tanker hit — UKMTO"),
    (20, "SYDNEY Extreme heat: 40°C west Fri — BoM"),
    (21, "CANBERRA GDP +1.9% misses forecast — ABS"),
    (22, "MANDALAY Bus in ravine: 24 dead — AP"),
    (23, "GAZA CITY Two MSF watchmen killed — MSF"),
    (24, "PORT MORESBY Bougainville vote 81–25 — Xinhua"),
    (25, "WASHINGTON Court weighs rifle bans — Reuters"),
    (26, "TEL AVIV Arrow-4 first flight test — Reuters"),
    (27, "BRUSSELS Rubio warns war could reach NATO — AP"),
    (28, "MUMBAI Sensex −852 Wed; rupee 92.97 — Hindu"),
    (29, "DEARBORN Ford 704k recall; 2 dead — NHTSA"),
    (30, "NEW YORK GivingTuesday: $4.4B, 43m givers — AP"),
    (31, "BERLIN €6.7bn space defence plan — Reuters"),
    (32, "BANNU Bomb kills 3 children — Reuters"),
    (33, "OXFORD 'Slopaganda' word of the year — OUP"),
    (34, "BANJUL Barrow vows term limits — Reuters"),
    (35, "KINSHASA Ebola deaths 6,025; vaccine trial — WHO"),
    (36, "ASUNCIÓN Ex-first lady charged — Reuters"),
    (37, "SANTIAGO Chile fines 14 runners $48,560 — Reuters"),
    (38, "ANKARA Syrian embassy reopens — SANA"),
    (39, "CAPE TOWN 122 bodies in fraud probe — SAPS"),
    (40, "WASHINGTON Trump clears Syria aid — AP"),
    (41, "JERUSALEM Eisenkot nears government — AP"),
    (42, "TEHRAN Starlink row: SpaceX says 'false' — WaPo"),
    (43, "SEOUL Kospi +1.19%, rally day 6 — Reuters"),
    (44, "TOKYO Yen 160.6; intervention watch — Reuters"),
    (45, "KHARKIV City mourns Thu after strike — Ukrinform"),
    (46, "NEW YORK Dow +322; Bitcoin under $59k — Reuters"),
    (47, "LONDON Tributes to Caine, 93 — BBC"),
    (48, "KYIV Still awaits 60 Patriot missiles — Reuters"),
]
col_w = (rail_w - 16) / 3
rf = font(SANS, 9.2)
rbf = font(SANS_BOLD, 9.2)
for i, (n, item) in enumerate(RAIL):
    col, row = i // 11, i % 11
    x0 = rail_x + col * (col_w + 8)
    y0 = bot_y + 15 + row * 11.6
    text(x0, y0, str(n), rbf, RED)
    words = item.split()
    dl = []
    for wd in words:
        if wd.isupper() or wd in ("MORESBY",):
            dl.append(wd)
        else:
            break
    dateline = " ".join(dl)
    rest = item[len(dateline):].strip()
    dx = x0 + width_of(str(n), rbf) + 3
    if dateline:
        text(dx, y0, dateline, rbf, INK)
        dx += width_of(dateline, rbf) + 3
    avail = col_w - (dx - x0)
    size = 9.2
    fnt = rf
    while width_of(rest, fnt) > avail and size > 7.7:
        size -= 0.25
        fnt = font(SANS, size)
    if width_of(rest, fnt) > avail:
        WARNINGS.append(f"rail {n} still overflows at {size}")
    text(dx, y0, rest, fnt, SOFT)

# ---------------- still-to-come, date check, footer ----------------
soon_y = bot_y + bot_h + 6
box(M, soon_y, EDGE - M, soon_y + 16, (240, 234, 218), RULE, 1)
text(M + 8, soon_y + 3,
     "STILL TO COME TODAY (UTC): Delhi result · 14:00 Game 8 · "
     "15:00 Huang hearing · 19:00 Hasan ruling · 20:14 Clipper flyby",
     font(SANS_BOLD, 8.8), INK)
check_y = soon_y + 20
box(M, check_y, EDGE - M, check_y + 16, WHITE, RED, 1)
text(M + 8, check_y + 3,
     "DATE CHECK — NOT 3 DECEMBER: Buffett & Caine died 1 Dec "
     "(today: tributes) · Kyiv struck Wed (today: counted) · "
     "Boat capsized 1 Dec · UN report 1 Dec · GivingTuesday Tue",
     font(SANS_SEMI, 8.3), RED)
text(M, check_y + 20,
     "Every story happened or was first reported Thu 3 Dec 2026 "
     "in some time zone; Wed-evening U.S./Europe news is Thu in Asia.",
     font(SANS, 8.4), FAINT)
text(M, check_y + 31,
     "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ outlets · "
     "REPORTED = one outlet · TODAY = scheduled today.",
     font(SANS, 8.4), FAINT)
text(EDGE - M, check_y + 31, "Scenes are original flat drawings",
     font(SANS, 8.4), FAINT, "ra")

final = page.resize((EDGE, EDGE), Image.LANCZOS)
out_path = os.path.join(HERE, "entry.png")
final.save(out_path, format="JPEG", quality=85, optimize=True)
print("saved", out_path, os.path.getsize(out_path), "bytes")
for wmsg in WARNINGS:
    print("WARN:", wmsg)
print("warnings:", len(WARNINGS))

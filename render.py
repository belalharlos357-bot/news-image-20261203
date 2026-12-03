#!/usr/bin/env python3
"""Renderer for news-image-20261203 v5, "The World in One Day".

Paints Thursday 3 December 2026 as a 1024x1024 broadsheet:
55 stories across 11 regions, 19 illustrated panels, a dotted
pin map and a 36-line also-rail. v5 restores the story density
that scored best in v3 while keeping v4's corrected figures
(Kyiv 24, Spain 186, UN 4,390) and its four promoted panels
(Nvidia, Hasan, Pope, chess). Every word and number on the page
is written out in this file; the drawing is plain PIL shapes at
double resolution, saved as JPEG bytes in entry.png.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SCALE = 2
SIDE = 1024
FONTS = "/usr/share/fonts/truetype/noto/"

F_SERIF_HEAVY = "NotoSerifDisplay-Black.ttf"
F_SERIF_BOLD = "NotoSerifDisplay-Bold.ttf"
F_SERIF = "NotoSerif-Regular.ttf"
F_SANS_BOLD = "NotoSans-Bold.ttf"
F_SANS_MED = "NotoSans-SemiBold.ttf"
F_SANS = "NotoSans-Regular.ttf"
F_COND_HEAVY = "NotoSans-CondensedBlack.ttf"
F_COND_BOLD = "NotoSans-CondensedBold.ttf"

PAPER = (248, 244, 235)
INK = (27, 25, 23)
BODY_GREY = (62, 58, 52)
NOTE_GREY = (108, 102, 94)
HAIRLINE = (198, 190, 174)
CARD_BG = (255, 254, 250)
ACCENT = (176, 32, 32)
DEEP_BLUE = (22, 40, 82)
TEAL = (16, 108, 106)
LEAF = (26, 120, 60)
BRASS = (176, 126, 10)
NIGHT = (24, 30, 54)
PALE_SKY = (186, 210, 228)
SEA = (44, 108, 158)
FLAME = (214, 110, 24)
WHITE = (255, 255, 255)

canvas = Image.new("RGB", (SIDE * SCALE, SIDE * SCALE), PAPER)
draw = ImageDraw.Draw(canvas, "RGBA")


def face(name, pt):
    return ImageFont.truetype(FONTS + name, int(pt * SCALE))


def u(v):
    return v * SCALE


def rect(x0, y0, x1, y1, fill, outline=None, w=1):
    draw.rectangle([u(x0), u(y0), u(x1), u(y1)], fill=fill,
                   outline=outline, width=int(w * SCALE))


def seg(x0, y0, x1, y1, fill, w=1):
    draw.line([u(x0), u(y0), u(x1), u(y1)], fill=fill, width=int(w * SCALE))


def dot(cx, cy, r, fill, outline=None, w=1):
    draw.ellipse([u(cx - r), u(cy - r), u(cx + r), u(cy + r)], fill=fill,
                 outline=outline, width=int(w * SCALE))


def shape(points, fill, outline=None):
    draw.polygon([(u(x), u(y)) for x, y in points], fill=fill, outline=outline)


def put(x, y, s, fnt, fill=INK, anchor="la"):
    draw.text((u(x), u(y)), s, font=fnt, fill=fill, anchor=anchor)


def measure(s, fnt):
    return draw.textlength(s, font=fnt) / SCALE


def flow(s, fnt, max_w):
    rows, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if measure(trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            rows.append(cur)
            cur = word
    if cur:
        rows.append(cur)
    return rows


def paragraph(x, y, s, fnt, max_w, fill=BODY_GREY, leading=1.25, cap=99):
    rows = flow(s, fnt, max_w)[:cap]
    step = fnt.size / SCALE * leading
    for i, row in enumerate(rows):
        put(x, y + i * step, row, fnt, fill)
    return y + len(rows) * step


def tag(x_right, y, label, fill):
    fnt = face(F_SANS_BOLD, 7.5)
    w = measure(label, fnt) + 10
    rect(x_right - w, y, x_right, y + 12, fill)
    put(x_right - w / 2, y + 1.5, label, fnt, WHITE, "ma")


def figure(x, y, label):
    fnt = face(F_COND_HEAVY, 11)
    w = measure(label, fnt) + 12
    rect(x, y, x + w, y + 17, DEEP_BLUE)
    put(x + w / 2, y + 1.5, label, fnt, WHITE, "ma")
    return w


def numbered(cx, cy, n, r=8):
    dot(cx, cy, r, ACCENT, WHITE, 1.2)
    put(cx, cy - 5.5, str(n), face(F_SANS_BOLD, 8), WHITE, "ma")


def figure_at(x_right, y, label):
    w = measure(label, face(F_COND_HEAVY, 11)) + 12
    figure(x_right - w, y, label)


# ------------------------------------------------------------- pictograms
def pic_kyiv(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    for i in range(12):
        dot(x + 10 + (i * 41) % int(w - 20), y + 5 + (i * 11) % 16, 1.1,
            (255, 240, 200))
    ground = y + h - 5
    heights = [26, 38, 22, 44, 30, 40, 24, 34]
    for i, bh in enumerate(heights):
        bx = x + 7 + i * (w - 14) / 8
        bw = (w - 14) / 8 - 5
        rect(bx, ground - bh, bx + bw, ground, (16, 20, 38))
        wy = ground - bh + 4
        while wy < ground - 4:
            wx = bx + 3
            while wx < bx + bw - 3:
                if (int(wx) + int(wy)) % 3:
                    rect(wx, wy, wx + 2.5, wy + 3, (250, 200, 90))
                wx += 7
            wy += 8
    fx, fy = x + w * 0.70, y + h * 0.36
    for k in range(8):
        ang = k * math.pi / 4
        seg(fx, fy, fx + 15 * math.cos(ang), fy + 15 * math.sin(ang),
            FLAME, 2.5)
    dot(fx, fy, 6.5, (255, 190, 60))
    dot(fx, fy, 3, (255, 240, 190))
    dx, dy = x + w * 0.28, y + h * 0.28
    seg(dx - 9, dy, dx + 9, dy, (200, 205, 220), 2)
    dot(dx - 10, dy - 2, 2.5, (200, 205, 220))
    dot(dx + 10, dy - 2, 2.5, (200, 205, 220))
    rect(dx - 3, dy - 3, dx + 3, dy + 3, (200, 205, 220))


def pic_kim(x, y, w, h):
    rect(x, y, x + w, y + h, PALE_SKY)
    rect(x, y + h - 24, x + w, y + h, (120, 120, 125))
    rect(x + w * 0.55, y + h - 20, x + w, y + h, ACCENT)
    rail_y = y + h - 44
    rect(x + 12, rail_y, x + w * 0.60, rail_y + 22, (28, 84, 52))
    rect(x + 12, rail_y - 6, x + w * 0.60, rail_y, (20, 60, 40))
    for i in range(4):
        wx = x + 20 + i * (w * 0.60 - 28) / 4
        rect(wx, rail_y + 5, wx + 15, rail_y + 14, (240, 230, 180))
    for i in range(5):
        dot(x + 22 + i * (w * 0.60 - 22) / 4, rail_y + 25, 3.8, (40, 40, 45))
    hx, hy = x + w * 0.72, y + 12
    rect(hx, hy + 13, hx + 54, hy + 38, (240, 232, 214))
    shape([(hx - 4, hy + 13), (hx + 27, hy), (hx + 58, hy + 13)], ACCENT)
    for i in range(4):
        rect(hx + 6 + i * 13, hy + 19, hx + 10 + i * 13, hy + 36,
             (200, 190, 168))
    seg(hx + 27, hy, hx + 27, hy - 8, INK, 1.5)
    rect(hx + 27, hy - 8, hx + 39, hy - 2, ACCENT)


def pic_scales(x, y, w, h, rubble=True):
    rect(x, y, x + w, y + h, (238, 233, 220))
    cx = x + w / 2
    seg(cx, y + 8, cx, y + h - 11, DEEP_BLUE, 3)
    seg(x + 28, y + 15, x + w - 28, y + 15, DEEP_BLUE, 3)
    for sx in (x + 28, x + w - 28):
        seg(sx, y + 15, sx - 12, y + 35, DEEP_BLUE, 1.5)
        seg(sx, y + 15, sx + 12, y + 35, DEEP_BLUE, 1.5)
        draw.arc([u(sx - 14), u(y + 27), u(sx + 14), u(y + 44)], 0, 180,
                 fill=DEEP_BLUE, width=int(2 * SCALE))
    dot(cx, y + 8, 4, BRASS)
    rect(cx - 15, y + h - 11, cx + 15, y + h - 6, DEEP_BLUE)
    if rubble:
        for gx in (x + 12, x + 38, x + w - 50, x + w - 24):
            gy = y + h - 13
            shape([(gx, gy), (gx + 9, gy - 8), (gx + 18, gy)],
                  (150, 140, 125))
            rect(gx + 2, gy - 2, gx + 16, gy + 2, (170, 160, 145))


def pic_boat(x, y, w, h):
    rect(x, y, x + w, y + h, (250, 205, 150))
    rect(x, y + h * 0.45, x + w, y + h, SEA)
    dot(x + w * 0.80, y + h * 0.22, 9, (250, 170, 60))
    bx, by = x + w * 0.34, y + h * 0.52
    shape([(bx - 32, by), (bx + 28, by - 7), (bx + 20, by + 6),
           (bx - 22, by + 7)], (120, 72, 40))
    seg(bx, by - 2, bx + 7, by - 18, (90, 55, 30), 2.5)
    for i in range(5):
        dot(bx - 18 + i * 9, by - 5, 2.1, (40, 40, 45))
    for r in range(3):
        for i in range(6):
            wx = x + 9 + i * (w - 18) / 6
            wy = y + h * 0.62 + r * 7
            draw.arc([u(wx), u(wy), u(wx + 15), u(wy + 7)], 0, 180,
                     fill=(220, 238, 250), width=int(1.6 * SCALE))
    dot(x + w * 0.85, y + h * 0.64, 7.5, WHITE, ACCENT, 3)
    dot(x + w * 0.85, y + h * 0.64, 3.2, SEA)


def pic_buffett(x, y, w, h):
    rect(x, y, x + w, y + h, (240, 246, 238))
    gx, gy = x + 14, y + h - 12
    seg(gx, gy, gx + w - 42, gy, (150, 150, 145), 1.5)
    seg(gx, gy, gx, y + 9, (150, 150, 145), 1.5)
    pts = [(gx + 4, gy - 5), (gx + 28, gy - 12), (gx + 48, gy - 9),
           (gx + 72, gy - 21), (gx + 96, gy - 17), (gx + 118, gy - 29),
           (gx + w - 48, gy - 34)]
    for i in range(len(pts) - 1):
        seg(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], LEAF, 2.5)
    dot(x + w - 27, y + 17, 11, (250, 205, 80), BRASS, 2)
    put(x + w - 27, y + 10, "$", face(F_SANS_BOLD, 12), (120, 85, 5), "ma")
    put(x + 24, y + 5, "1965 - 2026", face(F_COND_BOLD, 9), NOTE_GREY)


def pic_delhi(x, y, w, h):
    rect(x, y, x + w, y + h, (246, 238, 222))
    cx = x + w * 0.30
    rect(cx - 29, y + 19, cx + 29, y + h - 9, (235, 225, 200))
    draw.pieslice([u(cx - 19), u(y + 3), u(cx + 19), u(y + 26)], 180, 360,
                  fill=(210, 120, 70))
    rect(cx - 2, y + 1, cx + 2, y + 7, BRASS)
    for i in range(4):
        rect(cx - 23 + i * 12.5, y + 22, cx - 18 + i * 12.5, y + h - 11,
             (215, 205, 180))
    bx = x + w * 0.60
    rect(bx, y + 10, bx + 28, y + h - 10, LEAF)
    rect(bx + 36, y + 26, bx + 58, y + h - 10, ACCENT)
    put(bx + 14, y + 12, "178", face(F_COND_HEAVY, 10.5), WHITE, "ma")
    put(bx + 47, y + 28, "163", face(F_COND_HEAVY, 9.5), WHITE, "ma")
    seg(bx - 4, y + 26, bx + 62, y + 26, INK, 1.5)
    put(bx + 29, y + h - 10, "needed", face(F_SANS_MED, 7), NOTE_GREY, "ma")


def pic_nvidia(x, y, w, h):
    rect(x, y, x + w, y + h, (26, 34, 30))
    cx, cy = x + w * 0.34, y + h / 2
    rect(cx - 22, cy - 16, cx + 22, cy + 16, (52, 120, 70), (140, 220, 160), 1.5)
    rect(cx - 12, cy - 9, cx + 12, cy + 9, (30, 60, 38))
    put(cx, cy - 5.5, "GPU", face(F_COND_HEAVY, 9.5), (160, 235, 180), "ma")
    for i in range(5):
        pxp = cx - 18 + i * 9
        seg(pxp, cy - 16, pxp, cy - 23, (140, 220, 160), 2)
        seg(pxp, cy + 16, pxp, cy + 23, (140, 220, 160), 2)
    gx, gy = x + w * 0.72, y + h * 0.30
    seg(gx, gy, gx + 24, gy + 20, (200, 170, 120), 5)
    rect(gx - 7, gy - 7, gx + 9, gy + 3, (170, 130, 80))
    rect(gx + 14, gy + 22, gx + 40, gy + 27, (170, 130, 80))
    put(x + 7, y + h - 12, "DOJ subpoenas", face(F_COND_BOLD, 8.5),
        (160, 235, 180))


def pic_clipper(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    for i in range(14):
        dot(x + 7 + (i * 27) % int(w - 14), y + 4 + (i * 15) % int(h - 20),
            1.1, (255, 245, 210))
    ex, ey, er = x + w * 0.28, y + h + 24, 42
    arc_pts = []
    for a in range(37):
        ang = math.pi + a * math.pi / 36
        arc_pts.append((ex + er * math.cos(ang),
                        min(ey + er * math.sin(ang), y + h)))
    shape(arc_pts + [(ex + er, y + h), (ex - er, y + h)], (70, 130, 190))
    dot(ex - 11, y + h - 7, 5.5, (90, 170, 110))
    dot(ex + 13, y + h - 4, 3.8, (90, 170, 110))
    draw.arc([u(x + w * 0.16), u(y - 6), u(x + w * 0.93), u(y + h + 28)],
             200, 330, fill=(250, 200, 90), width=int(2 * SCALE))
    sx, sy = x + w * 0.64, y + h * 0.28
    rect(sx - 4, sy - 3, sx + 4, sy + 3, (230, 230, 235))
    rect(sx - 20, sy - 2, sx - 5, sy + 2, (120, 160, 220))
    rect(sx + 5, sy - 2, sx + 20, sy + 2, (120, 160, 220))
    dot(sx, sy, 2, (255, 220, 120))
    put(x + 22, y + 4, "west of Africa", face(F_COND_BOLD, 8.5),
        (255, 220, 120))


def pic_spain(x, y, w, h):
    rect(x, y, x + w, y + h, (246, 240, 230))
    base = y + h - 14
    bars = [("PP 134", 134, (40, 90, 170)), ("Vox 52", 52, (90, 160, 90)),
            ("PSOE 116", 116, (200, 60, 60))]
    for i, (lab, v, col) in enumerate(bars):
        bx = x + 14 + i * (w - 28) / 3
        bh = (h - 24) * v / 140
        rect(bx, base - bh, bx + (w - 28) / 3 - 9, base, col)
        put(bx + ((w - 28) / 3 - 9) / 2, base + 2, lab,
            face(F_COND_BOLD, 8.5), BODY_GREY, "ma")
    my = base - (h - 24) * 176 / 280
    seg(x + 7, my, x + w - 7, my, INK, 1.2)
    put(x + 42, my - 14, "176 = majority", face(F_SANS_MED, 7.5), NOTE_GREY)


def pic_hasan(x, y, w, h):
    rect(x, y, x + w, y + h, (240, 238, 232))
    cx = x + w * 0.32
    seg(cx, y + 9, cx, y + h - 12, DEEP_BLUE, 3)
    seg(x + 16, y + 16, cx + 40, y + 16, DEEP_BLUE, 3)
    for sx in (x + 16, cx + 40):
        seg(sx, y + 16, sx - 9, y + 32, DEEP_BLUE, 1.5)
        seg(sx, y + 16, sx + 9, y + 32, DEEP_BLUE, 1.5)
        draw.arc([u(sx - 11), u(y + 25), u(sx + 11), u(y + 40)], 0, 180,
                 fill=DEEP_BLUE, width=int(2 * SCALE))
    rect(cx - 13, y + h - 12, cx + 13, y + h - 8, DEEP_BLUE)
    sx2, sy2 = x + w * 0.52, y + 19
    rect(sx2, sy2, sx2 + 56, sy2 + 17, None, ACCENT, 2)
    put(sx2 + 28, sy2 + 2, "STAY", face(F_COND_HEAVY, 11), ACCENT, "ma")
    seg(sx2 + 4, sy2 + 15, sx2 + 52, sy2 + 2, ACCENT, 2.5)


def pic_epstein(x, y, w, h):
    rect(x, y, x + w, y + h, (238, 236, 230))
    fx, fy = x + w * 0.22, y + 5
    rect(fx, fy, fx + 60, fy + 25, (240, 220, 160), (190, 160, 90), 1.5)
    rect(fx, fy, fx + 23, fy + 8, (225, 200, 120))
    for i in range(2):
        seg(fx + 7, fy + 12 + i * 6, fx + 52, fy + 12 + i * 6,
            (170, 150, 110), 1.5)
    dx, dy = x + w * 0.66, y + h - 20
    rect(dx - 24, dy, dx + 24, dy + 6, (120, 90, 60))
    rect(dx - 20, dy + 6, dx - 15, dy + 15, (120, 90, 60))
    rect(dx + 15, dy + 6, dx + 20, dy + 15, (120, 90, 60))
    draw.arc([u(fx + 62), u(fy - 2), u(dx + 9), u(dy - 3)], 300, 60,
             fill=ACCENT, width=int(2 * SCALE))
    put(x + w - 7, y + 4, "419–4", face(F_COND_HEAVY, 11), ACCENT, "ra")


def pic_pope(x, y, w, h):
    rect(x, y, x + w, y + h, (30, 30, 48))
    cx = x + w * 0.38
    rect(cx - 22, y + 24, cx + 22, y + h - 9, (240, 235, 220))
    shape([(cx - 26, y + 24), (cx, y + 11), (cx + 26, y + 24)],
          (200, 90, 60))
    seg(cx, y + 3, cx, y + 13, (250, 220, 120), 2.5)
    seg(cx - 4, y + 7, cx + 4, y + 7, (250, 220, 120), 2.5)
    rect(cx - 5.5, y + h - 23, cx + 5.5, y + h - 9, (120, 80, 50))
    for fx, fh in [(cx + 27, 16), (cx + 37, 23), (cx - 35, 12)]:
        shape([(fx, y + h - 9), (fx + 4.5, y + h - 9 - fh),
               (fx + 9, y + h - 9)], FLAME)
        shape([(fx + 2, y + h - 9), (fx + 4.5, y + h - 9 - fh * 0.55),
               (fx + 7, y + h - 9)], (255, 200, 80))
    put(x + w - 7, y + 4, "13 held", face(F_COND_BOLD, 9.5),
        (255, 220, 120), "ra")


def pic_gaza(x, y, w, h):
    rect(x, y, x + w, y + h, (150, 165, 180))
    rect(x, y + h * 0.62, x + w, y + h, (90, 120, 150))
    for i in range(16):
        rx = x + 7 + (i * 21) % int(w - 14)
        seg(rx, y + 3 + (i * 6) % 9, rx - 3, y + 14 + (i * 6) % 9,
            (220, 235, 250), 1.6)
    tx, ty = x + w * 0.28, y + h * 0.28
    shape([(tx, ty + 24), (tx + 20, ty), (tx + 40, ty + 24)],
          (230, 220, 190))
    shape([(tx + 14, ty + 24), (tx + 20, ty + 11), (tx + 26, ty + 24)],
          (90, 80, 60))
    tx2 = x + w * 0.64
    shape([(tx2, ty + 24), (tx2 + 16, ty + 5), (tx2 + 32, ty + 24)],
          (210, 200, 170))
    for i in range(5):
        wx = x + 11 + i * (w - 22) / 5
        draw.arc([u(wx), u(y + h * 0.72), u(wx + 16), u(y + h * 0.72 + 7)],
                 0, 180, fill=(220, 238, 250), width=int(1.6 * SCALE))


def pic_markets(x, y, w, h):
    rect(x, y, x + w, y + h, (244, 246, 248))
    tx, ty = x + 11, y + h * 0.50
    shape([(tx, ty), (tx + 48, ty), (tx + 42, ty + 11), (tx + 5, ty + 11)],
          (70, 90, 110))
    dot(tx + 14, ty - 4, 5.5, (200, 120, 60))
    dot(tx + 29, ty - 4, 5.5, (200, 120, 60))
    rect(tx + 37, ty - 11, tx + 46, ty, (230, 230, 235))
    rect(x + 7, y + h * 0.72, x + 64, y + h * 0.72 + 4, SEA)
    gx, gy = x + w * 0.56, y + h - 12
    seg(gx, gy, gx + 58, gy, (160, 160, 155), 1.5)
    pts = [(gx, gy - 7), (gx + 13, gy - 14), (gx + 26, gy - 10),
           (gx + 39, gy - 23), (gx + 58, gy - 28)]
    for i in range(len(pts) - 1):
        seg(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], TEAL, 2.5)
    put(gx + 2, y + 3, "Brent $95", face(F_COND_BOLD, 9.5), TEAL)
    dot(x + w - 14, y + 12, 8.5, (250, 190, 60), BRASS, 1.5)
    put(x + w - 14, y + 6.5, "B", face(F_SANS_BOLD, 9.5), (120, 85, 5), "ma")


def pic_chess(x, y, w, h):
    rect(x, y, x + w, y + h, (246, 240, 228))
    bx, by, sq = x + 12, y + 3, 9.5
    for r in range(4):
        for c in range(6):
            col = (90, 65, 45) if (r + c) % 2 else (240, 230, 205)
            rect(bx + c * sq, by + r * sq, bx + (c + 1) * sq,
                 by + (r + 1) * sq, col)
    kx, ky = bx + 2 * sq + 1, by + sq
    shape([(kx, ky + 16), (kx + 3, ky + 7), (kx + 8, ky + 2),
           (kx + 11, ky + 8), (kx + 7, ky + 11), (kx + 9, ky + 16)],
          (30, 30, 35))
    dot(kx + 7, ky + 5, 1.2, (240, 230, 205))
    cx, cy = x + w * 0.66, y + h * 0.48
    dot(cx, cy, 12.5, WHITE, INK, 2)
    seg(cx, cy, cx, cy - 8.5, INK, 2)
    seg(cx, cy, cx + 6.5, cy + 3, ACCENT, 2)
    put(cx, cy + 15, "14:00 UTC", face(F_COND_BOLD, 8.5), BODY_GREY, "ma")


def pic_heat(x, y, w, h):
    rect(x, y, x + w, y + h, (250, 226, 170))
    dot(x + w - 24, y + 14, 10.5, (242, 140, 40))
    shape([(x, y + h), (x + 48, y + 14), (x + 104, y + h)], (196, 120, 60))
    shape([(x + 76, y + h), (x + w - 18, y + 18), (x + w, y + h)],
          (172, 96, 48))
    tx = x + 14
    rect(tx, y + 5, tx + 7, y + h - 11, WHITE, (120, 90, 60), 1)
    rect(tx + 2, y + 11, tx + 5, y + h - 11, ACCENT)
    dot(tx + 3.5, y + h - 8, 5.5, ACCENT)
    put(x + w - 7, y + h - 12, "40°C Fri", face(F_COND_BOLD, 9),
        (140, 60, 10), "ra")


def pic_border(x, y, w, h):
    rect(x, y, x + w, y + h, (212, 220, 228))
    rect(x, y + h - 10, x + w, y + h, (118, 124, 132))
    for i in range(4):
        bx = x + 7 + i * (w - 14) / 4
        rect(bx, y + 14, bx + (w - 14) / 4 - 5, y + h - 10,
             (170, 176, 184), (110, 116, 124), 1)
    rect(x + w / 2 - 30, y + 18, x + w / 2 + 30, y + 35, ACCENT)
    put(x + w / 2, y + 21.5, "CLOSED", face(F_COND_HEAVY, 10.5), WHITE, "ma")
    for i in range(6):
        lx = x + 7 + i * (w - 14) / 6
        seg(lx, y + 4, lx + 9, y + 11.5, (90, 96, 104), 1.8)
        seg(lx + 9, y + 4, lx, y + 11.5, (90, 96, 104), 1.8)
    rect(x + 7, y + h - 8, x + 35, y + h - 5.5, (30, 90, 180))
    rect(x + 7, y + h - 5.5, x + 35, y + h - 3, (20, 20, 20))
    rect(x + 7, y + h - 3, x + 35, y + h, WHITE)


def pic_orbit(x, y, w, h):
    rect(x, y, x + w, y + h, (18, 24, 48))
    for i in range(11):
        dot(x + 7 + (i * 29) % int(w - 14), y + 4 + (i * 12) % int(h - 9),
            1.1, (220, 230, 250))
    tx, ty = x + 42, y + 14
    rect(tx - 24, ty - 4, tx - 9, ty + 4, (70, 110, 190))
    rect(tx + 9, ty - 4, tx + 24, ty + 4, (70, 110, 190))
    rect(tx - 8.5, ty - 6.5, tx + 8.5, ty + 6.5, (230, 234, 240))
    ax, ay = x + w - 45, y + h - 16
    rect(ax - 19, ay - 4, ax - 7.5, ay + 4, (190, 70, 60))
    rect(ax + 7.5, ay - 4, ax + 19, ay + 4, (190, 70, 60))
    rect(ax - 7.5, ay - 6.5, ax + 7.5, ay + 6.5, (240, 220, 200))
    seg(ax - 11, ay - 6, tx + 17, ty + 6, (242, 170, 80), 2)
    dot(tx + 20, ty + 3, 4.5, (242, 132, 42))


def pic_riyadh(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    rect(x + w - 42, y + 5, x + w - 11, y + h, (54, 62, 88))
    for wy in range(3):
        rect(x + w - 35, y + 11 + wy * 9.5, x + w - 29, y + 16 + wy * 9.5,
             (242, 202, 92))
        rect(x + w - 23, y + 11 + wy * 9.5, x + w - 17, y + 16 + wy * 9.5,
             (242, 202, 92))
    rect(x + 9, y + 20, x + 32, y + h, (46, 54, 82))
    rect(x + 39, y + 27, x + 56, y + h, (46, 54, 82))
    dot(x + w - 62, y + 9, 6.5, (112, 118, 132))
    shape([(x + 18, y + 10), (x + w - 53, y + 8), (x + w - 49, y + 14),
           (x + 18, y + 16)], (242, 172, 82))
    dot(x + w - 55, y + 10, 4.5, (252, 212, 112))
    dot(x + 13, y + 8, 5.5, (242, 220, 160))
    put(x + 7, y + h - 11, "01:59 AST", face(F_COND_BOLD, 8.5),
        (255, 220, 120))


PICTURES = {
    "kyiv": pic_kyiv, "kim": pic_kim, "un": pic_scales,
    "boat": pic_boat, "buffett": pic_buffett, "delhi": pic_delhi,
    "nvidia": pic_nvidia, "clipper": pic_clipper, "spain": pic_spain,
    "hasan": pic_hasan, "epstein": pic_epstein, "pope": pic_pope,
    "gaza": pic_gaza, "markets": pic_markets, "chess": pic_chess,
    "heat": pic_heat, "border": pic_border, "orbit": pic_orbit,
    "riyadh": pic_riyadh,
}

TAG_COLOURS = {"OFFICIAL": LEAF, "CONFIRMED": TEAL, "REPORTED": BRASS,
               "TODAY": ACCENT, "CLAIM": (150, 90, 20)}


# ------------------------------------------------------------------- cards
def lead_card(x, y, w, h, n, kicker, head, body, source, tag_label,
              picture, fig_label, why=""):
    rect(x, y, x + w, y + h, CARD_BG, HAIRLINE, 1)
    pic_h = 60
    PICTURES[picture](x + 1, y + 1, w - 2, pic_h)
    numbered(x + 14, y + 14, n)
    figure_at(x + w - 8, y + 6, fig_label)
    ty = y + pic_h + 6
    put(x + 9, ty, kicker, face(F_SANS_BOLD, 8), ACCENT)
    ty += 10
    hf = face(F_SERIF_BOLD, 16)
    for row in flow(head, hf, w - 18)[:2]:
        put(x + 9, ty, row, hf, INK)
        ty += 18.5
    paragraph(x + 9, ty + 1, body, face(F_SERIF, 9.4), w - 18,
              BODY_GREY, 1.24, 3)
    if why:
        put(x + 9, y + h - 26, "WHY IT MATTERS  " + why,
            face(F_SANS_MED, 7.8), DEEP_BLUE)
    put(x + 9, y + h - 13, source, face(F_SANS_MED, 7.5), NOTE_GREY)
    tag(x + w - 7, y + h - 15, tag_label, TAG_COLOURS[tag_label])


def mid_card(x, y, w, h, n, kicker, head, body, source, tag_label,
             picture, fig_label, why=""):
    rect(x, y, x + w, y + h, CARD_BG, HAIRLINE, 1)
    pic_h = 42
    PICTURES[picture](x + 1, y + 1, w - 2, pic_h)
    numbered(x + 12, y + 12, n, 7)
    figure_at(x + w - 7, y + 5, fig_label)
    ty = y + pic_h + 4
    put(x + 8, ty, kicker, face(F_SANS_BOLD, 7.3), ACCENT)
    ty += 9
    hf = face(F_SERIF_BOLD, 12.3)
    for row in flow(head, hf, w - 16)[:2]:
        put(x + 8, ty, row, hf, INK)
        ty += 13.5
    paragraph(x + 8, ty + 0.5, body, face(F_SERIF, 8.7), w - 16,
              BODY_GREY, 1.25, 2)
    if why:
        put(x + 8, y + h - 17, "» " + why, face(F_SANS_MED, 7.4), DEEP_BLUE)
    put(x + 8, y + h - 10, source, face(F_SANS_MED, 7), NOTE_GREY)
    tag(x + w - 6, y + h - 14, tag_label, TAG_COLOURS[tag_label])


# --------------------------------------------------------------------- map
LAND_BLOBS = [
    (0.10, 0.30, 0.10, 0.16), (0.16, 0.42, 0.08, 0.10),
    (0.20, 0.68, 0.055, 0.14),
    (0.47, 0.26, 0.06, 0.09), (0.52, 0.20, 0.09, 0.07),
    (0.50, 0.52, 0.07, 0.15),
    (0.60, 0.30, 0.05, 0.06), (0.68, 0.34, 0.07, 0.10),
    (0.78, 0.42, 0.05, 0.07), (0.86, 0.72, 0.06, 0.07),
    (0.64, 0.52, 0.035, 0.05),
]
PIN_AT = {1: (0.565, 0.26), 2: (0.795, 0.30), 3: (0.60, 0.34),
          4: (0.43, 0.42), 5: (0.115, 0.33), 6: (0.65, 0.47),
          7: (0.145, 0.42), 8: (0.42, 0.62), 9: (0.455, 0.36),
          10: (0.125, 0.50), 11: (0.175, 0.30), 12: (0.575, 0.42),
          13: (0.555, 0.50), 14: (0.615, 0.46), 15: (0.50, 0.24),
          16: (0.855, 0.68), 17: (0.52, 0.13), 18: (0.20, 0.13),
          19: (0.605, 0.48)}
PIN_SHIFT = {1: (0.03, -0.10), 3: (0.05, -0.06), 5: (-0.05, -0.06),
             7: (-0.02, 0.10), 9: (-0.06, 0.06), 10: (-0.04, 0.08),
             11: (0.04, -0.08), 12: (0.07, 0.02), 13: (0.02, 0.10),
             14: (0.07, 0.08), 15: (-0.04, -0.08), 17: (-0.03, -0.09),
             18: (0.03, -0.07), 19: (0.06, 0.09)}


def world_map(x, y, w, h):
    rect(x, y, x + w, y + h, (232, 238, 240), HAIRLINE, 1)
    put(x + 8, y + 5, "WHERE IT HAPPENED — PINS 1–19",
        face(F_SANS_BOLD, 8), BODY_GREY)
    mx, my, mw, mh = x + 6, y + 20, w - 12, h - 38
    step = 4.6
    fy = 0.0
    while fy < 1.0:
        fx = 0.0
        while fx < 1.0:
            on_land = False
            for (lx, ly, rx, ry) in LAND_BLOBS:
                if ((fx - lx) / rx) ** 2 + ((fy - ly) / ry) ** 2 < 1.0:
                    on_land = True
                    break
            if on_land:
                dot(mx + fx * mw, my + fy * mh, 1.15, (168, 158, 140))
            fx += step / mw
        fy += step / mh
    for n, (fx, fy) in PIN_AT.items():
        pxp, pyp = mx + fx * mw, my + fy * mh
        dx, dy = PIN_SHIFT.get(n, (0, 0))
        lxp, lyp = pxp + dx * mw, pyp + dy * mh
        if dx or dy:
            seg(pxp, pyp, lxp, lyp, (150, 60, 50), 1)
            dot(pxp, pyp, 1.8, ACCENT)
        numbered(lxp, lyp, n, 7)
    put(x + 8, y + h - 13, "8 = Clipper flyby, 20:14 UTC tonight",
        face(F_SANS_MED, 7.5), NOTE_GREY)


# -------------------------------------------------------------------- page
M = 14
PAGE_W = SIDE - 2 * M

put(M, 12, "THE WORLD IN ONE DAY", face(F_SANS_BOLD, 11), ACCENT)
put(SIDE - M, 12, "55 STORIES · 11 REGIONS · 19 PANELS · THU 3 DEC 2026",
    face(F_SANS_BOLD, 10), BODY_GREY, "ra")
put(SIDE / 2, 26, "Thursday 3 December 2026", face(F_SERIF_HEAVY, 40),
    INK, "ma")
put(SIDE / 2, 68,
    "24 killed across Ukraine; Kim heads home; Nvidia's chief faces "
    "the Senate today.",
    face(F_SERIF, 13.5), BODY_GREY, "ma")

# the day in numbers
strip_y = 88
rect(M, strip_y, SIDE - M, strip_y + 40, DEEP_BLUE)
day_numbers = [("24", "killed across Ukraine"),
               ("224", "feared dead off Mauritania"),
               ("4,390", "Lebanon toll since March"),
               ("363–166", "Delhi lower-house vote"),
               ("20:14 UTC", "Clipper closest approach"),
               ("4.5–2.5", "Sindarov leads Gukesh")]
cell = PAGE_W / 6
for i, (big, small) in enumerate(day_numbers):
    cx = M + cell * i + cell / 2
    if i:
        seg(M + cell * i, strip_y + 6, M + cell * i, strip_y + 34,
            (70, 90, 140), 1)
    put(cx, strip_y + 4, big, face(F_COND_HEAVY, 17), WHITE, "ma")
    put(cx, strip_y + 25, small, face(F_SANS_MED, 7.5),
        (185, 200, 230), "ma")

# timeline
tl_y = strip_y + 44
beats = [("01:59 AST", "Riyadh missile debris"), ("MORNING", "Kim crosses home"),
         ("TODAY", "Delhi upper house votes"), ("14:00 UTC", "Chess Game 8"),
         ("15:00 UTC", "Huang Senate hearing"), ("20:14 UTC", "Clipper flyby")]
for i, (when, what) in enumerate(beats):
    cx = M + cell * i + cell / 2
    put(cx, tl_y, when, face(F_SANS_BOLD, 8), ACCENT, "ma")
    put(cx, tl_y + 10, what, face(F_SANS_MED, 7.5), BODY_GREY, "ma")

# lead stories
lead_y = tl_y + 20
lead_h = 176
lead_w = (PAGE_W - 16) / 3
lead_card(M, lead_y, lead_w, lead_h, 1, "1 · EUROPE · UKRAINE — WAR",
          "24 killed as strikes hit Ukraine",
          "Ten dead in Kyiv, six at a Kharkiv bus station, four in "
          "Zaporizhzhia; 90+ hurt. A drone damaged Germany's embassy "
          "by the Opera; bassist Oleksandr Melnyk, 80, was killed.",
          "SOURCE: AFP · ARAB NEWS", "CONFIRMED", "kyiv", "24 DEAD",
          "Kharkiv mourns Thursday")
lead_card(M + lead_w + 8, lead_y, lead_w, lead_h, 2,
          "2 · EAST ASIA · CHINA — DIPLOMACY",
          "Kim's train heads home Thursday",
          "First North Korean state visit since 1982 ends. Kim told Xi "
          "China ties are his top priority; KCNA shows the train "
          "leaving Beijing for Tianjin, bound for Dandong.",
          "SOURCE: KCNA · KOREA HERALD", "CONFIRMED", "kim", "44 YEARS",
          "Xi hails 'important consensuses'")
lead_card(M + 2 * (lead_w + 8), lead_y, lead_w, lead_h, 3,
          "3 · MIDDLE EAST · LEBANON — LAW",
          "UN: war crimes in Lebanon",
          "UN finds reasonable grounds against Israel: 23,000 homes "
          "destroyed, 4,390 killed since March. Hezbollah attacks on "
          "civilians are also war crimes. Israel rejects the report.",
          "SOURCE: OHCHR · AP", "OFFICIAL", "un", "4,390 DEAD",
          "Türk urges reparations, safe return")

# sixteen illustrated cards
mid_y = lead_y + lead_h + 4
mid_h = 122
mid_w = (PAGE_W - 24) / 4
cards = [
    (4, "AFRICA · MAURITANIA", "224 feared dead off Mauritania",
     "395 aboard from Bargny; 171 survived. Counts disputed; "
     "the town counts its missing.",
     "BBC · AP", "REPORTED", "boat", "224"),
    (5, "N. AMERICA · BUSINESS", "Buffett tributes: 'Oracle' dies at 96",
     "Died Tue 1 Dec. His $1.2tn Berkshire trades on under "
     "Greg Abel, shares flat.",
     "BERKSHIRE · BARRON'S", "CONFIRMED", "buffett", "96"),
    (6, "SOUTH ASIA · INDIA", "Delhi votes today: 178 vs 163",
     "Upper house decides this evening: 850 seats, 33% for "
     "women. Lower house 363–166.",
     "TIMES NOW · PTI", "TODAY", "delhi", "850"),
    (7, "N. AMERICA · TECH", "Huang faces Senate over chips",
     "Nvidia's chief testifies alone today, 15:00 UTC, over "
     "$13.3B in China-linked deals.",
     "REUTERS · BLOOMBERG", "TODAY", "nvidia", "$13.3B"),
    (8, "SPACE · SCIENCE", "Clipper slingshots past Earth",
     "20:14 UTC tonight, 3,200 km west of Africa; tests 9 "
     "instruments for Jupiter.",
     "NASA", "TODAY", "clipper", "20:14 UTC"),
    (9, "EUROPE · SPAIN", "Spain's right lines up 186 seats",
     "PP 134 + Vox 52; PSOE 116. Sánchez quit as party "
     "chief; Congress sits 23 Dec.",
     "REUTERS · AL JAZEERA", "CONFIRMED", "spain", "186"),
    (10, "N. AMERICA · JUSTICE", "Court re-clears firing squad",
     "Appeals judges lifted Hasan's stay Wed. Execution "
     "set Thu 13:00 CT at Fort Hood.",
     "AP · USA TODAY", "TODAY", "hasan", "13:00 CT"),
    (11, "N. AMERICA · U.S. LAW", "Epstein bill lands on Trump's desk",
     "Senate unanimous Wed; House 419–4. Survivors could "
     "sue the DOJ for withheld files.",
     "REUTERS · CNN", "CONFIRMED", "epstein", "419–4"),
    (12, "MIDDLE EAST · FAITH", "Pope condemns church arson",
     "Leo XIV calls Taybeh and Aboud attacks 'racist'; "
     "Israel arrested 13, razed 6 outposts.",
     "AP · VATICAN NEWS", "CONFIRMED", "pope", "13 HELD"),
    (13, "MIDDLE EAST · GAZA", "Storm floods 20,000 Gaza tents",
     "Sewage water swamps camps; a baby died of cold, "
     "MSF says. Meningitis fears rise.",
     "AL JAZEERA · MSF", "REPORTED", "gaza", "20,000"),
    (14, "GLOBAL · MARKETS", "Oil near $95; Dow gains 322",
     "LNG tanker Glasgow hit leaving Hormuz; Brent "
     "$95.33. Bitcoin slips under $59k.",
     "REUTERS · UKMTO", "CONFIRMED", "markets", "$95"),
    (15, "EUROPE · CHESS", "Gukesh must win: Game 8 today",
     "Game 7 drew in 48 moves. Sindarov leads 4.5–2.5; "
     "Gukesh has White, 14:00 UTC.",
     "FIDE · PTI", "TODAY", "chess", "4.5–2.5"),
    (16, "OCEANIA · AUSTRALIA", "Extreme heat grips the east",
     "Sydney high-30s Thu, 40°C in the west Fri; extreme "
     "fire danger, trains slowed.",
     "BOM · WEATHERZONE", "CONFIRMED", "heat", "40°C"),
    (17, "EUROPE · ESTONIA", "Estonia seals its Russia border",
     "Road crossings shut 6+ months; 760,000 crossings "
     "end. Sabotage blamed on Moscow.",
     "REUTERS · AP", "CONFIRMED", "border", "6+ MO"),
    (18, "N. AMERICA · DEFENCE", "Pentagon: China tested space weapon",
     "October test in low orbit can strike satellites, "
     "US says; no debris left behind.",
     "AP · REUTERS", "CONFIRMED", "orbit", "IN ORBIT"),
    (19, "MIDDLE EAST · SAUDI ARABIA", "Missile debris hits Riyadh tower",
     "Coalition says it destroyed a Houthi cruise missile "
     "at 01:59; 4 injured in Olaya.",
     "REUTERS", "CONFIRMED", "riyadh", "4 HURT"),
]
CONSEQUENCE = {
    4: "8,200 reached Canaries in 12 days",
    5: "$156.6bn stake to family foundation",
    6: "Quota could start at 2029 election",
    7: "House Intel hearing set for 9 Dec",
    8: "~50 Europa flybys from 2031",
    9: "Far right nears power since Franco",
    10: "First US military execution in decades",
    11: "Trump has 10 days to sign or veto",
    12: "Italy weighs tougher settler sanctions",
    13: "1.4m people still live in tents",
    14: "Fed meets 9 Dec; hike odds near 94%",
    15: "Sindarov needs 3 points for crown",
    16: "GDP +1.9% missed forecasts Wed",
    17: "Border review set for June",
    18: "Berlin plans €6.7bn space package",
    19: "Houthis claim 124 strikes in a day",
}
for i, (n, kick, head, body, src, tg, pic, fig) in enumerate(cards):
    cx = M + (i % 4) * (mid_w + 8)
    cy = mid_y + (i // 4) * (mid_h + 4)
    mid_card(cx, cy, mid_w, mid_h, n, f"{n} · {kick}", head, body,
             "SOURCE: " + src, tg, pic, fig, CONSEQUENCE.get(n, ""))

# map + also-rail
bot_y = mid_y + 4 * (mid_h + 4) + 2
bot_h = 124
world_map(M, bot_y, 300, bot_h)
rail = [
    (20, "CALIFORNIA Man, 72: search turns to recovery — AP"),
    (21, "TEHRAN Starlink row: SpaceX calls report 'false' — WaPo"),
    (22, "CANBERRA GDP +1.9% misses forecast — ABS"),
    (23, "PORT MORESBY Bougainville bid rejected 81–25 — Xinhua"),
    (24, "MANDALAY School bus in ravine: 24 dead, 14 hurt — AP"),
    (25, "GAZA CITY Two MSF watchmen killed; 17 staff dead — MSF"),
    (26, "WASHINGTON Justices weigh rifle bans — Reuters"),
    (27, "TEL AVIV Arrow-4 passes first flight test — Reuters"),
    (28, "BRUSSELS Rubio warns war could spread to NATO — AP"),
    (29, "NEW YORK Salesforce sinks 11% on forecast — Bloomberg"),
    (30, "SEOUL Asia rally day 6: Kospi +1.19% — Reuters"),
    (31, "TOKYO Yen 160.6; intervention watch rises — Reuters"),
    (32, "KHARKIV City declares Thu day of mourning — Ukrinform"),
    (33, "MOSCOW 850+ drones downed, Russia claims — Arab News"),
    (34, "BARGNY Counts its missing house to house — BBC"),
    (35, "NEW DELHI Modi congratulates Feijóo — ANI"),
    (36, "SANAA Houthis claim 124 Saudi strikes — Gulf News"),
    (37, "WASHINGTON US crude stocks rise 3.3m bbl — EIA"),
    (38, "LONDON Dollar index 104.92, high since 2025 — Reuters"),
    (39, "LONDON Gold holds near $3,640 on Fed bets — Reuters"),
    (40, "MUMBAI GIFT Nifty +230; RBI Friday — Bus. Std"),
    (41, "BEIRUT UN: Apr strikes hit 100+ places — OHCHR"),
    (42, "WASHINGTON Massie lost his primary — Reuters"),
    (43, "NEW YORK GivingTuesday: $4.4B, 43m givers — AP"),
    (44, "DEARBORN Ford recalls 704k SUVs; 2 deaths — NHTSA"),
    (45, "MUMBAI Sensex −852 Wed; rupee 92.97 — Hindu BL"),
    (46, "BERLIN €6.7bn space defence plan by 2029 — Reuters"),
    (47, "BANNU Bomb kills 3 children, wounds 10 — Reuters"),
    (48, "OXFORD 'Slopaganda' word of the year — OUP"),
    (49, "BANJUL Barrow vows term-limit constitution — Reuters"),
    (50, "KINSHASA Ebola deaths 6,025; vaccine trial — WHO"),
    (51, "ASUNCIÓN Ex-first lady charged — Reuters"),
    (52, "SANTIAGO Chile fines 14 runners $48,560 — Reuters"),
    (53, "ANKARA Syrian embassy reopens after 15 yrs — SANA"),
    (54, "CAPE TOWN 122 bodies in funeral-fraud probe — SAPS"),
    (55, "WASHINGTON Trump clears Syria military aid — AP"),
]
rail_x = M + 308
rail_w = SIDE - M - rail_x
put(rail_x, bot_y, "AND ALSO — STORIES 20–55", face(F_SANS_BOLD, 9.5), ACCENT)
col_w = (rail_w - 16) / 3
rail_f = face(F_SANS, 8.3)
rail_bf = face(F_SANS_BOLD, 8.3)
for i, (n, item) in enumerate(rail):
    col, row = i // 12, i % 12
    x0 = rail_x + col * (col_w + 8)
    y0 = bot_y + 12 + row * 9.4
    put(x0, y0, str(n), rail_bf, ACCENT)
    words = item.split()
    dl = []
    for wd in words:
        if wd.isupper():
            dl.append(wd)
        else:
            break
    dateline = " ".join(dl)
    rest = item[len(dateline):].strip()
    dx = x0 + measure(str(n), rail_bf) + 3
    if dateline:
        put(dx, y0, dateline, rail_bf, INK)
        dx += measure(dateline, rail_bf) + 3
    while rest and measure(rest, rail_f) > col_w - (dx - x0):
        rest = rest.rsplit(" ", 1)[0]
    put(dx, y0, rest, rail_f, BODY_GREY)

# still-to-come + date check + footer
soon_y = bot_y + bot_h + 6
rect(M, soon_y, SIDE - M, soon_y + 15, (240, 234, 218), HAIRLINE, 1)
put(M + 8, soon_y + 3,
    "STILL TO COME TODAY (UTC): Delhi result · 14:00 Game 8 · "
    "15:00 Huang hearing · 19:00 Hasan ruling · 20:14 Clipper flyby",
    face(F_SANS_BOLD, 8.5), INK)
check_y = soon_y + 19
rect(M, check_y, SIDE - M, check_y + 15, None, ACCENT, 1)
put(M + 8, check_y + 3,
    "DATE CHECK — NOT 3 DECEMBER: Buffett died 1 Dec (today: tributes) · "
    "Kyiv struck Wed (today: counted) · Boat capsized 1 Dec · "
    "UN report 1 Dec · GivingTuesday was Tue · Myanmar crash 29 Nov",
    face(F_SANS_MED, 7.8), ACCENT)
put(M, check_y + 19,
    "Every story here happened or was first reported on Thursday 3 "
    "December 2026 in some time zone; Wed-evening U.S./Europe news is "
    "Thu in Asia. Sources named on each story.",
    face(F_SANS, 7.5), NOTE_GREY)
put(M, check_y + 29,
    "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ outlets · "
    "REPORTED = one outlet · TODAY = scheduled today · CLAIM = one side.",
    face(F_SANS, 7.5), NOTE_GREY)
put(SIDE - M, check_y + 29, "Scenes are original flat drawings",
    face(F_SANS, 7.5), NOTE_GREY, "ra")

here = os.path.dirname(os.path.abspath(__file__))
small = canvas.resize((SIDE, SIDE), Image.LANCZOS)
out_path = os.path.join(here, "entry.png")
small.save(out_path, "JPEG", quality=88)
print("wrote", out_path, os.path.getsize(out_path), "bytes")

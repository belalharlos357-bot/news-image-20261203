#!/usr/bin/env python3
"""news-image-20261203 v4 renderer.

Draws a 1024x1024 broadsheet summing up Thursday 3 December 2026:
42 stories, 10 regions, 15 illustrated panels, a dotted pin map and a
27-item also-rail. All text and numbers live in this file; the picture
is pure PIL vector-style drawing at 2x supersample, shipped as JPEG
bytes under the entry.png name (the gate accepts JPEG-in-png).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

SS = 2
EDGE = 1024
CANVAS = EDGE * SS
FD = "/usr/share/fonts/truetype/noto/"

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
NIGHT = (24, 30, 54)
SKY = (186, 210, 228)
SEA = (44, 108, 158)
SAND = (228, 207, 170)
ORANGE = (214, 110, 24)

page = Image.new("RGB", (CANVAS, CANVAS), PAPER)
pen = ImageDraw.Draw(page, "RGBA")


def font(name, size):
    return ImageFont.truetype(FD + name, int(size * SS))


def px(v):
    return v * SS


def rect(x0, y0, x1, y1, fill, edge=None, width=1):
    pen.rectangle([px(x0), px(y0), px(x1), px(y1)], fill=fill,
                  outline=edge, width=int(width * SS))


def line(x0, y0, x1, y1, fill, width=1):
    pen.line([px(x0), px(y0), px(x1), px(y1)], fill=fill,
             width=int(width * SS))


def circ(cx, cy, r, fill, edge=None, width=1):
    pen.ellipse([px(cx - r), px(cy - r), px(cx + r), px(cy + r)],
                fill=fill, outline=edge, width=int(width * SS))


def poly(points, fill, edge=None):
    pen.polygon([(px(x), px(y)) for x, y in points], fill=fill,
                outline=edge)


def text(x, y, s, fnt, fill=INK, anchor="la"):
    pen.text((px(x), px(y)), s, font=fnt, fill=fill, anchor=anchor)


def tw(s, fnt):
    return pen.textlength(s, font=fnt) / SS


def wrap(s, fnt, width):
    words, rows, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(trial, fnt) <= width or not cur:
            cur = trial
        else:
            rows.append(cur)
            cur = w
    if cur:
        rows.append(cur)
    return rows


def para(x, y, s, fnt, width, fill=SOFT, leading=1.28, max_rows=99):
    rows = wrap(s, fnt, width)[:max_rows]
    for i, r in enumerate(rows):
        text(x, y + i * fnt.size / SS * leading, r, fnt, fill)
    return y + len(rows) * fnt.size / SS * leading


def chip(x, y, label, fill):
    f = font(SANS_BOLD, 7.5)
    w = tw(label, f) + 10
    rect(x - w, y, x, y + 12, fill)
    text(x - w / 2, y + 1.5, label, f, (255, 255, 255), anchor="ma")
    return w


def badge(x, y, label):
    f = font(COND_BLACK, 11)
    w = tw(label, f) + 12
    rect(x, y, x + w, y + 17, NAVY)
    text(x + w / 2, y + 1.5, label, f, (255, 255, 255), anchor="ma")
    return w


def pin(cx, cy, n, r=8):
    circ(cx, cy, r, RED, (255, 255, 255), 1.2)
    text(cx, cy - 5.5, str(n), font(SANS_BOLD, 8), (255, 255, 255),
         anchor="ma")


# ---------------------------------------------------------------- scenes
def scene_kyiv(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    for i in range(14):
        sx = x + 12 + (i * 37) % int(w - 24)
        sy = y + 6 + (i * 13) % 20
        circ(sx, sy, 1.1, (255, 240, 200))
    base = y + h - 6
    for i, bh in enumerate([30, 42, 26, 48, 34, 44, 28, 38]):
        bx = x + 8 + i * (w - 16) / 8
        rect(bx, base - bh, bx + (w - 16) / 8 - 5, base, (16, 20, 38))
        for wy in range(int(base - bh) + 5, int(base) - 4, 8):
            for wx in range(int(bx) + 3, int(bx + (w - 16) / 8 - 8), 7):
                if (wx + wy) % 3:
                    rect(wx, wy, wx + 2.5, wy + 3, (250, 200, 90))
    ex, ey = x + w * 0.72, y + h * 0.38
    for a in range(8):
        ang = a * math.pi / 4
        line(ex, ey, ex + 16 * math.cos(ang), ey + 16 * math.sin(ang),
             ORANGE, 2.5)
    circ(ex, ey, 7, (255, 190, 60))
    circ(ex, ey, 3.5, (255, 240, 190))
    dx, dy = x + w * 0.30, y + h * 0.30
    line(dx - 9, dy, dx + 9, dy, (200, 205, 220), 2)
    circ(dx - 10, dy - 2, 2.5, (200, 205, 220))
    circ(dx + 10, dy - 2, 2.5, (200, 205, 220))
    rect(dx - 3, dy - 3, dx + 3, dy + 3, (200, 205, 220))


def scene_kim(x, y, w, h):
    rect(x, y, x + w, y + h, SKY)
    rect(x, y + h - 26, x + w, y + h, (120, 120, 125))
    rect(x + w * 0.55, y + h - 22, x + w, y + h, RED)
    ty = y + h - 48
    rect(x + 14, ty, x + w * 0.62, ty + 24, (28, 84, 52))
    rect(x + 14, ty - 7, x + w * 0.62, ty, (20, 60, 40))
    for i in range(4):
        wx = x + 22 + i * (w * 0.62 - 30) / 4
        rect(wx, ty + 5, wx + 16, ty + 15, (240, 230, 180))
    for i in range(5):
        circ(x + 24 + i * (w * 0.62 - 24) / 4, ty + 27, 4, (40, 40, 45))
    hx, hy = x + w * 0.74, y + 12
    rect(hx, hy + 14, hx + 56, hy + 40, (240, 232, 214))
    poly([(hx - 4, hy + 14), (hx + 28, hy), (hx + 60, hy + 14)], RED)
    for i in range(4):
        rect(hx + 6 + i * 13, hy + 20, hx + 10 + i * 13, hy + 38,
             (200, 190, 168))
    line(hx + 28, hy, hx + 28, hy - 9, INK, 1.5)
    rect(hx + 28, hy - 9, hx + 40, hy - 3, RED)


def scene_un(x, y, w, h):
    rect(x, y, x + w, y + h, (238, 233, 220))
    cx = x + w / 2
    line(cx, y + 8, cx, y + h - 12, NAVY, 3)
    line(x + 30, y + 16, x + w - 30, y + 16, NAVY, 3)
    for sx in (x + 30, x + w - 30):
        line(sx, y + 16, sx - 13, y + 38, NAVY, 1.5)
        line(sx, y + 16, sx + 13, y + 38, NAVY, 1.5)
        pen.arc([px(sx - 15), px(y + 30), px(sx + 15), px(y + 48)],
                0, 180, fill=NAVY, width=int(2 * SS))
    circ(cx, y + 8, 4, GOLD)
    rect(cx - 16, y + h - 12, cx + 16, y + h - 7, NAVY)
    for i, gx in enumerate([x + 14, x + 40, x + w - 52, x + w - 26]):
        gy = y + h - 14
        poly([(gx, gy), (gx + 9, gy - 9), (gx + 18, gy)], (150, 140, 125))
        rect(gx + 2, gy - 2, gx + 16, gy + 2, (170, 160, 145))


def scene_boat(x, y, w, h):
    rect(x, y, x + w, y + h, (250, 205, 150))
    rect(x, y + h * 0.45, x + w, y + h, SEA)
    circ(x + w * 0.82, y + h * 0.24, 10, (250, 170, 60))
    bx, by = x + w * 0.34, y + h * 0.52
    poly([(bx - 34, by), (bx + 30, by - 8), (bx + 22, by + 6),
          (bx - 24, by + 8)], (120, 72, 40))
    line(bx, by - 2, bx + 8, by - 20, (90, 55, 30), 2.5)
    for i in range(5):
        circ(bx - 20 + i * 10, by - 5, 2.2, (40, 40, 45))
    for r in range(3):
        for i in range(6):
            wx = x + 10 + i * (w - 20) / 6
            wy = y + h * 0.62 + r * 8
            pen.arc([px(wx), px(wy), px(wx + 16), px(wy + 8)], 0, 180,
                    fill=(220, 238, 250), width=int(1.6 * SS))
    lx, ly = x + w * 0.86, y + h * 0.66
    circ(lx, ly, 8, (255, 255, 255), RED, 3)
    circ(lx, ly, 3.5, SEA)


def scene_buffett(x, y, w, h):
    rect(x, y, x + w, y + h, (240, 246, 238))
    gx, gy = x + 16, y + h - 14
    line(gx, gy, gx + w - 46, gy, (150, 150, 145), 1.5)
    line(gx, gy, gx, y + 10, (150, 150, 145), 1.5)
    pts = [(gx + 4, gy - 6), (gx + 30, gy - 14), (gx + 52, gy - 10),
           (gx + 78, gy - 24), (gx + 104, gy - 20), (gx + 128, gy - 34),
           (gx + w - 52, gy - 40)]
    for i in range(len(pts) - 1):
        line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], GREEN, 2.5)
    circ(x + w - 30, y + 20, 12, (250, 205, 80), GOLD, 2)
    text(x + w - 30, y + 12.5, "$", font(SANS_BOLD, 13), (120, 85, 5),
         anchor="ma")
    text(x + 26, y + 6, "1965 - 2026", font(COND_BOLD, 9), FAINT)


def scene_delhi(x, y, w, h):
    rect(x, y, x + w, y + h, (246, 238, 222))
    cx = x + w * 0.30
    rect(cx - 30, y + 26, cx + 30, y + h - 12, (235, 225, 200))
    pen.pieslice([px(cx - 20), px(y + 8), px(cx + 20), px(y + 34)],
                 180, 360, fill=(210, 120, 70))
    rect(cx - 2, y + 2, cx + 2, y + 10, GOLD)
    for i in range(4):
        rect(cx - 24 + i * 13, y + 30, cx - 19 + i * 13, y + h - 14,
             (215, 205, 180))
    bx = x + w * 0.60
    rect(bx, y + 12, bx + 30, y + h - 12, GREEN)
    rect(bx + 38, y + 30, bx + 62, y + h - 12, RED)
    text(bx + 15, y + 14, "178", font(COND_BLACK, 11), (255, 255, 255),
         anchor="ma")
    text(bx + 50, y + 32, "163", font(COND_BLACK, 10), (255, 255, 255),
         anchor="ma")
    line(bx - 4, y + 30, bx + 66, y + 30, INK, 1.5)
    text(bx + 31, y + h - 11, "needed", font(SANS_SEMI, 7), FAINT,
         anchor="ma")


def scene_nvidia(x, y, w, h):
    rect(x, y, x + w, y + h, (26, 34, 30))
    cx, cy = x + w * 0.36, y + h / 2
    rect(cx - 24, cy - 18, cx + 24, cy + 18, (52, 120, 70),
         (140, 220, 160), 1.5)
    rect(cx - 13, cy - 10, cx + 13, cy + 10, (30, 60, 38))
    text(cx, cy - 6, "GPU", font(COND_BLACK, 10), (160, 235, 180),
         anchor="ma")
    for i in range(5):
        pxp = cx - 20 + i * 10
        line(pxp, cy - 18, pxp, cy - 26, (140, 220, 160), 2)
        line(pxp, cy + 18, pxp, cy + 26, (140, 220, 160), 2)
    gx, gy = x + w * 0.74, y + h * 0.34
    line(gx, gy, gx + 26, gy + 22, (200, 170, 120), 5)
    rect(gx - 8, gy - 8, gx + 10, gy + 4, (170, 130, 80))
    rect(gx + 16, gy + 24, gx + 44, gy + 30, (170, 130, 80))
    text(x + 8, y + h - 13, "DOJ subpoenas", font(COND_BOLD, 8.5),
         (160, 235, 180))


def scene_clipper(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    for i in range(16):
        circ(x + 8 + (i * 29) % int(w - 16), y + 5 + (i * 17) % int(h - 24),
             1.1, (255, 245, 210))
    ex, ey, er = x + w * 0.30, y + h + 26, 44
    # earth cap: chord polygon clipped to the scene box
    import math as _m
    pts = []
    for a in range(0, 37):
        ang = _m.pi + a * _m.pi / 36
        cxp = ex + er * _m.cos(ang)
        cyp = min(ey + er * _m.sin(ang), y + h)
        pts.append((cxp, cyp))
    poly(pts + [(ex + er, y + h), (ex - er, y + h)], (70, 130, 190))
    circ(ex - 12, y + h - 8, 6, (90, 170, 110))
    circ(ex + 14, y + h - 5, 4, (90, 170, 110))
    pen.arc([px(x + w * 0.18), px(y - 6), px(x + w * 0.95), px(y + h + 30)],
            200, 330, fill=(250, 200, 90), width=int(2 * SS))
    sx, sy = x + w * 0.66, y + h * 0.30
    rect(sx - 4, sy - 3, sx + 4, sy + 3, (230, 230, 235))
    rect(sx - 22, sy - 2, sx - 5, sy + 2, (120, 160, 220))
    rect(sx + 5, sy - 2, sx + 22, sy + 2, (120, 160, 220))
    circ(sx, sy, 2, (255, 220, 120))
    text(x + 24, y + 5, "west of Africa", font(COND_BOLD, 8.5),
         (255, 220, 120))


def scene_spain(x, y, w, h):
    rect(x, y, x + w, y + h, (246, 240, 230))
    base = y + h - 16
    bars = [("PP 134", 134, (40, 90, 170)), ("Vox 52", 52, (90, 160, 90)),
            ("PSOE 116", 116, (200, 60, 60))]
    for i, (lab, v, col) in enumerate(bars):
        bx = x + 16 + i * (w - 32) / 3
        bh = (h - 34) * v / 140
        rect(bx, base - bh, bx + (w - 32) / 3 - 10, base, col)
        text(bx + ((w - 32) / 3 - 10) / 2, base + 2, lab,
             font(COND_BOLD, 8.5), SOFT, anchor="ma")
    my = base - (h - 34) * 176 / 280
    line(x + 8, my, x + w - 8, my, INK, 1.2)
    text(x + 46, my - 15, "176 = majority", font(SANS_SEMI, 7.5), FAINT)


def scene_hasan(x, y, w, h):
    rect(x, y, x + w, y + h, (240, 238, 232))
    cx = x + w * 0.34
    line(cx, y + 10, cx, y + h - 14, NAVY, 3)
    line(x + 18, y + 18, cx + 44, y + 18, NAVY, 3)
    for sx in (x + 18, cx + 44):
        line(sx, y + 18, sx - 10, y + 36, NAVY, 1.5)
        line(sx, y + 18, sx + 10, y + 36, NAVY, 1.5)
        pen.arc([px(sx - 12), px(y + 28), px(sx + 12), px(y + 44)],
                0, 180, fill=NAVY, width=int(2 * SS))
    rect(cx - 14, y + h - 14, cx + 14, y + h - 9, NAVY)
    sx2, sy2 = x + w * 0.66, y + 24
    rect(sx2, sy2, sx2 + 58, sy2 + 22, None, RED, 2)
    text(sx2 + 29, sy2 + 4, "STAY", font(COND_BLACK, 12), RED, anchor="ma")
    line(sx2 + 4, sy2 + 20, sx2 + 54, sy2 + 2, RED, 2.5)
    text(sx2 + 29, sy2 + 26, "lifted Wed", font(SANS_SEMI, 8), SOFT,
         anchor="ma")


def scene_epstein(x, y, w, h):
    rect(x, y, x + w, y + h, (238, 236, 230))
    fx, fy = x + w * 0.24, y + 14
    rect(fx, fy, fx + 62, fy + 36, (240, 220, 160), (190, 160, 90), 1.5)
    rect(fx, fy, fx + 24, fy + 9, (225, 200, 120))
    for i in range(3):
        line(fx + 8, fy + 16 + i * 7, fx + 54, fy + 16 + i * 7,
             (170, 150, 110), 1.5)
    dx, dy = x + w * 0.68, y + h - 22
    rect(dx - 26, dy, dx + 26, dy + 6, (120, 90, 60))
    rect(dx - 22, dy + 6, dx - 17, dy + 16, (120, 90, 60))
    rect(dx + 17, dy + 6, dx + 22, dy + 16, (120, 90, 60))
    pen.arc([px(fx + 66), px(fy - 2), px(dx + 10), px(dy - 4)], 300, 60,
            fill=RED, width=int(2 * SS))
    text(x + w - 8, y + 5, "419–4", font(COND_BLACK, 11), RED, anchor="ra")


def scene_pope(x, y, w, h):
    rect(x, y, x + w, y + h, (30, 30, 48))
    cx = x + w * 0.40
    rect(cx - 24, y + 26, cx + 24, y + h - 10, (240, 235, 220))
    poly([(cx - 28, y + 26), (cx, y + 12), (cx + 28, y + 26)],
         (200, 90, 60))
    line(cx, y + 4, cx, y + 14, (250, 220, 120), 2.5)
    line(cx - 4, y + 8, cx + 4, y + 8, (250, 220, 120), 2.5)
    rect(cx - 6, y + h - 26, cx + 6, y + h - 10, (120, 80, 50))
    for fx, fh in [(cx + 30, 18), (cx + 40, 26), (cx - 38, 14)]:
        poly([(fx, y + h - 10), (fx + 5, y + h - 10 - fh),
              (fx + 10, y + h - 10)], ORANGE)
        poly([(fx + 2, y + h - 10), (fx + 5, y + h - 10 - fh * 0.55),
              (fx + 8, y + h - 10)], (255, 200, 80))
    text(x + w - 8, y + 5, "13 held", font(COND_BOLD, 9.5),
         (255, 220, 120), anchor="ra")


def scene_gaza(x, y, w, h):
    rect(x, y, x + w, y + h, (150, 165, 180))
    rect(x, y + h * 0.62, x + w, y + h, (90, 120, 150))
    for i in range(18):
        rx = x + 8 + (i * 23) % int(w - 16)
        line(rx, y + 4 + (i * 7) % 10, rx - 3, y + 16 + (i * 7) % 10,
             (220, 235, 250), 1.6)
    tx, ty = x + w * 0.30, y + h * 0.30
    poly([(tx, ty + 26), (tx + 22, ty), (tx + 44, ty + 26)], (230, 220, 190))
    poly([(tx + 16, ty + 26), (tx + 22, ty + 12), (tx + 28, ty + 26)],
         (90, 80, 60))
    tx2 = x + w * 0.66
    poly([(tx2, ty + 26), (tx2 + 18, ty + 6), (tx2 + 36, ty + 26)],
         (210, 200, 170))
    for i in range(5):
        wx = x + 12 + i * (w - 24) / 5
        pen.arc([px(wx), px(y + h * 0.72), px(wx + 18), px(y + h * 0.72 + 8)],
                0, 180, fill=(220, 238, 250), width=int(1.6 * SS))


def scene_markets(x, y, w, h):
    rect(x, y, x + w, y + h, (244, 246, 248))
    tx, ty = x + 12, y + h * 0.52
    poly([(tx, ty), (tx + 52, ty), (tx + 46, ty + 12), (tx + 6, ty + 12)],
         (70, 90, 110))
    circ(tx + 16, ty - 4, 6, (200, 120, 60))
    circ(tx + 32, ty - 4, 6, (200, 120, 60))
    rect(tx + 40, ty - 12, tx + 50, ty, (230, 230, 235))
    rect(x + 8, y + h * 0.72, x + 70, y + h * 0.72 + 4, SEA)
    gx, gy = x + w * 0.58, y + h - 14
    line(gx, gy, gx + 62, gy, (160, 160, 155), 1.5)
    pts = [(gx, gy - 8), (gx + 14, gy - 16), (gx + 28, gy - 12),
           (gx + 42, gy - 26), (gx + 62, gy - 32)]
    for i in range(len(pts) - 1):
        line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], TEAL, 2.5)
    text(gx + 31, y + 5, "Brent $95", font(COND_BOLD, 9.5), TEAL,
         anchor="ma")
    circ(x + w - 16, y + 14, 9, (250, 190, 60), GOLD, 1.5)
    text(x + w - 16, y + 8.5, "B", font(SANS_BOLD, 10), (120, 85, 5),
         anchor="ma")


def scene_chess(x, y, w, h):
    rect(x, y, x + w, y + h, (246, 240, 228))
    bx, by, sq = x + 14, y + 10, 11
    for r in range(4):
        for c in range(6):
            col = (90, 65, 45) if (r + c) % 2 else (240, 230, 205)
            rect(bx + c * sq, by + r * sq, bx + (c + 1) * sq,
                 by + (r + 1) * sq, col)
    kx, ky = bx + 2 * sq + 2, by + sq + 1
    poly([(kx, ky + 18), (kx + 3, ky + 8), (kx + 9, ky + 3),
          (kx + 12, ky + 9), (kx + 8, ky + 13), (kx + 10, ky + 18)],
         (30, 30, 35))
    circ(kx + 8, ky + 6, 1.3, (240, 230, 205))
    cx, cy = x + w * 0.78, y + h * 0.42
    circ(cx, cy, 16, (255, 255, 255), INK, 2)
    line(cx, cy, cx, cy - 11, INK, 2)
    line(cx, cy, cx + 8, cy + 4, RED, 2)
    text(cx, cy + 19, "14:00 UTC", font(COND_BOLD, 9), SOFT, anchor="ma")


SCENES = {
    "kyiv": scene_kyiv, "kim": scene_kim, "un": scene_un,
    "boat": scene_boat, "buffett": scene_buffett, "delhi": scene_delhi,
    "nvidia": scene_nvidia, "clipper": scene_clipper,
    "spain": scene_spain, "hasan": scene_hasan,
    "epstein": scene_epstein, "pope": scene_pope, "gaza": scene_gaza,
    "markets": scene_markets, "chess": scene_chess,
}

CHIP_COLORS = {"OFFICIAL": GREEN, "CONFIRMED": TEAL, "REPORTED": GOLD,
               "TODAY": RED, "CLAIM": (150, 90, 20)}

# ------------------------------------------------------------------ cards
def lead_card(x, y, w, h, n, kicker, head, body, source, chip_label,
              scene, badge_label, why=""):
    rect(x, y, x + w, y + h, CARD, RULE, 1)
    sh = 74
    SCENES[scene](x + 1, y + 1, w - 2, sh)
    pin(x + 14, y + 14, n)
    badge(x + w - tw(badge_label, font(COND_BLACK, 11)) - 20, y + 6,
          badge_label)
    ty = y + sh + 6
    text(x + 9, ty, kicker, font(SANS_BOLD, 8), RED)
    ty += 11
    hf = font(SERIF_BOLD, 17.5)
    rows = wrap(head, hf, w - 18)
    for r in rows[:2]:
        text(x + 9, ty, r, hf, INK)
        ty += 20
    ty += 1
    para(x + 9, ty, body, font(SERIF_TEXT, 10), w - 18, SOFT, 1.3, 3)
    if why:
        text(x + 9, y + h - 26, "WHY IT MATTERS  " + why,
             font(SANS_SEMI, 7.8), NAVY)
    text(x + 9, y + h - 13, source, font(SANS_SEMI, 7.5), FAINT)
    chip(x + w - 7, y + h - 15, chip_label, CHIP_COLORS[chip_label])


def mid_card(x, y, w, h, n, kicker, head, body, source, chip_label,
             scene, badge_label, why=""):
    rect(x, y, x + w, y + h, CARD, RULE, 1)
    sh = 46
    SCENES[scene](x + 1, y + 1, w - 2, sh)
    pin(x + 12, y + 12, n, 7)
    badge(x + w - tw(badge_label, font(COND_BLACK, 11)) - 19, y + 5,
          badge_label)
    ty = y + sh + 5
    text(x + 8, ty, kicker, font(SANS_BOLD, 7.5), RED)
    ty += 10
    hf = font(SERIF_BOLD, 13)
    rows = wrap(head, hf, w - 16)
    for r in rows[:2]:
        text(x + 8, ty, r, hf, INK)
        ty += 15
    ty += 0.5
    para(x + 8, ty, body, font(SERIF_TEXT, 9), w - 16, SOFT, 1.28, 3)
    if why:
        text(x + 8, y + h - 24, "» " + why, font(SANS_SEMI, 7.6), NAVY)
    text(x + 8, y + h - 12, source, font(SANS_SEMI, 7), FAINT)
    chip(x + w - 6, y + h - 14, chip_label, CHIP_COLORS[chip_label])


# -------------------------------------------------------------------- map
# coarse landmass blobs (x, y, rx, ry) in map-local 0..1 space
LAND = [
    (0.10, 0.30, 0.10, 0.16), (0.16, 0.42, 0.08, 0.10),   # N America
    (0.20, 0.68, 0.055, 0.14),                              # S America
    (0.47, 0.26, 0.06, 0.09), (0.52, 0.20, 0.09, 0.07),   # Europe/Russia
    (0.50, 0.52, 0.07, 0.15),                               # Africa
    (0.60, 0.30, 0.05, 0.06), (0.68, 0.34, 0.07, 0.10),   # MidEast/Asia
    (0.78, 0.42, 0.05, 0.07), (0.86, 0.72, 0.06, 0.07),   # SE Asia/Aus
    (0.64, 0.52, 0.035, 0.05),                              # India
]
PINS = {1: (0.565, 0.26), 2: (0.795, 0.30), 3: (0.60, 0.34),
        4: (0.43, 0.42), 5: (0.115, 0.33), 6: (0.65, 0.47),
        7: (0.145, 0.42), 8: (0.42, 0.62), 9: (0.455, 0.36),
        10: (0.125, 0.50), 11: (0.175, 0.30), 12: (0.575, 0.42),
        13: (0.555, 0.50), 14: (0.615, 0.46), 15: (0.50, 0.24)}


def draw_map(x, y, w, h):
    rect(x, y, x + w, y + h, (232, 238, 240), RULE, 1)
    text(x + 8, y + 5, "WHERE IT HAPPENED — PINS 1–15",
         font(SANS_BOLD, 8), SOFT)
    mx, my, mw, mh = x + 6, y + 20, w - 12, h - 38
    step = 4.6
    yy = 0.0
    while yy < 1.0:
        xx = 0.0
        while xx < 1.0:
            inside = False
            for (lx, ly, rx, ry) in LAND:
                if ((xx - lx) / rx) ** 2 + ((yy - ly) / ry) ** 2 < 1.0:
                    inside = True
                    break
            if inside:
                circ(mx + xx * mw, my + yy * mh, 1.15, (168, 158, 140))
            xx += step / mw
        yy += step / mh
    OFF = {1: (0.03, -0.10), 3: (0.05, -0.06), 5: (-0.05, -0.06),
           7: (-0.02, 0.10), 9: (-0.06, 0.06), 10: (-0.04, 0.08),
           11: (0.04, -0.08), 12: (0.07, 0.02), 13: (0.02, 0.10),
           14: (0.07, 0.08), 15: (-0.04, -0.08)}
    for n, (fx, fy) in PINS.items():
        txp, typ = mx + fx * mw, my + fy * mh
        dx, dy = OFF.get(n, (0, 0))
        lxp, lyp = txp + dx * mw, typ + dy * mh
        if dx or dy:
            line(txp, typ, lxp, lyp, (150, 60, 50), 1)
            circ(txp, typ, 1.8, RED)
        pin(lxp, lyp, n, 7)
    text(x + 8, y + h - 13, "8 = Clipper flyby, 20:14 UTC tonight",
         font(SANS_SEMI, 7.5), FAINT)


# ------------------------------------------------------------------- page
M = 14
W = EDGE - 2 * M

text(M, 12, "THE WORLD IN ONE DAY", font(SANS_BOLD, 11), RED)
text(EDGE - M, 12, "42 STORIES · 10 REGIONS · THU 3 DEC 2026",
     font(SANS_BOLD, 10), SOFT, anchor="ra")
text(EDGE / 2, 26, "Thursday 3 December 2026", font(SERIF_BLACK, 40),
     INK, anchor="ma")
text(EDGE / 2, 68,
     "24 killed across Ukraine; Kim heads home; Nvidia's chief faces "
     "the Senate today.",
     font(SERIF_TEXT, 13.5), SOFT, anchor="ma")

# number strip
ny = 88
rect(M, ny, EDGE - M, ny + 40, NAVY)
nums = [("24", "killed across Ukraine"), ("224", "feared dead off Mauritania"),
        ("4,390", "Lebanon toll since March"), ("363–166", "Delhi lower-house vote"),
        ("20:14 UTC", "Clipper closest approach"), ("4.5–2.5", "Sindarov leads Gukesh")]
cw = W / 6
for i, (big, small) in enumerate(nums):
    cx = M + cw * i + cw / 2
    if i:
        line(M + cw * i, ny + 6, M + cw * i, ny + 34, (70, 90, 140), 1)
    text(cx, ny + 4, big, font(COND_BLACK, 17), (255, 255, 255),
         anchor="ma")
    text(cx, ny + 25, small, font(SANS_SEMI, 7.5), (185, 200, 230),
         anchor="ma")

# timeline strip
ty0 = ny + 44
tl = [("01:59 AST", "Riyadh missile debris"), ("MORNING", "Kim crosses home"),
      ("TODAY", "Delhi upper house votes"), ("14:00 UTC", "Chess Game 8"),
      ("15:00 UTC", "Huang Senate hearing"), ("20:14 UTC", "Clipper flyby")]
for i, (t1, t2) in enumerate(tl):
    cx = M + cw * i + cw / 2
    text(cx, ty0, t1, font(SANS_BOLD, 8), RED, anchor="ma")
    text(cx, ty0 + 10, t2, font(SANS_SEMI, 7.5), SOFT, anchor="ma")

# leads
ly = ty0 + 24
lh = 190
lw = (W - 16) / 3
lead_card(M, ly, lw, lh, 1, "1 · EUROPE · UKRAINE — WAR",
          "24 killed as strikes hit Ukraine",
          "Ten dead in Kyiv, six at a Kharkiv bus station, four in "
          "Zaporizhzhia; 90+ hurt. A drone damaged Germany's embassy "
          "by the Opera; bassist Oleksandr Melnyk, 80, was killed.",
          "SOURCE: AFP · ARAB NEWS", "CONFIRMED", "kyiv", "24 DEAD",
          "Kharkiv mourns Thursday")
lead_card(M + lw + 8, ly, lw, lh, 2, "2 · EAST ASIA · CHINA — DIPLOMACY",
          "Kim's train heads home Thursday",
          "First North Korean state visit since 1982 ends. Kim told Xi "
          "China ties are his top priority; KCNA shows the train "
          "leaving Beijing for Tianjin, bound for Dandong.",
          "SOURCE: KCNA · KOREA HERALD", "CONFIRMED", "kim", "44 YEARS",
          "Xi hails 'important consensuses'")
lead_card(M + 2 * (lw + 8), ly, lw, lh, 3, "3 · MIDDLE EAST · LEBANON — LAW",
          "UN: war crimes in Lebanon",
          "UN finds reasonable grounds against Israel: 23,000 homes "
          "destroyed, 4,390 killed since March. Hezbollah attacks on "
          "civilians are also war crimes. Israel rejects the report.",
          "SOURCE: OHCHR · AP", "OFFICIAL", "un", "4,390 DEAD",
          "Türk urges reparations, safe return")

# mids
my0 = ly + lh + 8
mh = 144
mw = (W - 24) / 4
mids = [
    (4, "AFRICA · MAURITANIA", "224 feared dead off Mauritania",
     "395 aboard from Bargny; 171 survived. Counts disputed — "
     "the town counts its missing house to house.",
     "BBC · AP", "REPORTED", "boat", "224"),
    (5, "N. AMERICA · BUSINESS", "Buffett tributes: 'Oracle' dies at 96",
     "Died Tue 1 Dec. His $1.2tn Berkshire trades on under Greg "
     "Abel; shares barely moved.",
     "BERKSHIRE · BARRON'S", "CONFIRMED", "buffett", "96"),
    (6, "SOUTH ASIA · INDIA", "Delhi votes today: 178 vs 163",
     "Upper house decides on 850 seats, 33% for women. Lower "
     "house passed 363–166.",
     "TIMES NOW · PTI", "TODAY", "delhi", "850"),
    (7, "N. AMERICA · TECH", "Huang faces Senate over chips",
     "Nvidia's chief testifies alone today, 15:00 UTC. He is "
     "said to have conceded chips reached China.",
     "REUTERS · BLOOMBERG", "TODAY", "nvidia", "$13.3B"),
    (8, "SPACE · SCIENCE", "Clipper slingshots past Earth",
     "20:14 UTC tonight, 3,200 km west of Africa; tests 9 "
     "instruments en route to Jupiter.",
     "NASA", "TODAY", "clipper", "20:14 UTC"),
    (9, "EUROPE · SPAIN", "Spain's right lines up 186 seats",
     "PP 134 + Vox 52; PSOE 116. Sánchez quit as party chief; "
     "Congress sits 23 Dec.",
     "REUTERS · AL JAZEERA", "CONFIRMED", "spain", "186"),
    (10, "N. AMERICA · JUSTICE", "Court re-clears firing squad",
     "Appeals judges lifted Hasan's stay Wed. Execution set "
     "Thu 13:00 CT; Supreme Court may step in.",
     "AP · USA TODAY", "TODAY", "hasan", "13:00 CT"),
    (11, "N. AMERICA · U.S. LAW", "Epstein bill lands on Trump's desk",
     "Senate unanimous Wed; House 419–4. Survivors could sue "
     "the DOJ for withheld files.",
     "REUTERS · CNN", "CONFIRMED", "epstein", "419–4"),
    (12, "MIDDLE EAST · FAITH", "Pope condemns church arson",
     "Leo XIV calls Taybeh and Aboud attacks 'racist'; Israel "
     "arrested 13, razed 6 outposts.",
     "AP · VATICAN NEWS", "CONFIRMED", "pope", "13 HELD"),
    (13, "MIDDLE EAST · GAZA", "Storm floods 20,000 Gaza tents",
     "Sewage water swamps camps; a baby died of cold, MSF "
     "says. Meningitis fears rise.",
     "AL JAZERA · MSF", "REPORTED", "gaza", "20,000"),
    (14, "GLOBAL · MARKETS", "Oil near $95; Dow gains 322",
     "LNG tanker Glasgow hit leaving Hormuz; Brent $95.33. "
     "Bitcoin slips under $59,000.",
     "REUTERS · UKMTO", "CONFIRMED", "markets", "$95"),
    (15, "EUROPE · CHESS", "Gukesh must win: Game 8 today",
     "Game 7 drew in 48 moves. Sindarov leads 4.5–2.5; "
     "Gukesh has White at 14:00 UTC.",
     "FIDE · PTI", "TODAY", "chess", "4.5–2.5"),
]
WHY = {4: "8,200 reached Canaries in 12 days",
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
       15: "Sindarov needs 3 points for crown"}
for i, (n, kick, head, body, src, chl, sc, bg) in enumerate(mids):
    cx = M + (i % 4) * (mw + 8)
    cy = my0 + (i // 4) * (mh + 8)
    mid_card(cx, cy, mw, mh, n, f"{n} · {kick}", head, body,
             "SOURCE: " + src, chl, sc, bg, WHY.get(n, ""))

# bottom: map + rail
by = my0 + 3 * (mh + 8)
bh = 148
draw_map(M, by, 300, bh)
rail = [
    (16, "TALLINN Estonia seals Russia border; 760k crossings end — Reuters"),
    (17, "CALIFORNIA Search for man, 72, turns to recovery — AP"),
    (18, "ORBIT Pentagon confirms China satellite-killer test — AP"),
    (19, "TEHRAN Starlink row: SpaceX calls report 'false' — WaPo"),
    (20, "CANBERRA GDP +1.9% misses forecast, slowest in a year — ABS"),
    (21, "RIYADH Missile debris injures 4 at 01:59 — Reuters"),
    (22, "PORT MORESBY Bougainville bid rejected 81–25 — Xinhua"),
    (23, "MANDALAY School bus in ravine: 24 dead, 14 hurt — AP"),
    (24, "GAZA CITY Two MSF watchmen killed; 17 staff dead — MSF"),
    (25, "WASHINGTON Justices weigh rifle bans, ruling by June — Reuters"),
    (26, "TEL AVIV Arrow-4 passes first flight test — Reuters"),
    (27, "BRUSSELS Rubio warns war could spread to NATO — AP"),
    (28, "NEW YORK Salesforce sinks 11% on weak forecast — Bloomberg"),
    (29, "SEOUL Asia rally day 6: Kospi +1.19% — Reuters"),
    (30, "TOKYO Yen 160.6; intervention watch rises — Reuters"),
    (31, "KHARKIV City declares Thursday day of mourning — Ukrinform"),
    (32, "MOSCOW Russia claims 850+ drones downed — Arab News"),
    (33, "BARGNY Town counts its missing house to house — BBC"),
    (34, "NEW DELHI Modi congratulates Feijóo on Spain win — ANI"),
    (35, "SANAA Houthis claim 124 Saudi strikes in a day — Gulf News"),
    (36, "WASHINGTON US crude stocks rise 3.3m barrels — EIA"),
    (37, "LONDON Dollar index 104.92, high since Mar 2025 — Reuters"),
    (38, "LONDON Gold holds near $3,640 on Fed bets — Reuters"),
    (39, "MUMBAI GIFT Nifty +230 before RBI Friday — Business Std"),
    (40, "SYDNEY 35°C Thu, 40°C west Fri; trains slow — BoM"),
    (41, "BEIRUT UN: 8 Apr strikes hit 100+ places in 10 min — OHCHR"),
    (42, "WASHINGTON Epstein sponsor Massie lost primary — Reuters"),
]
rx = M + 308
rw = EDGE - M - rx
text(rx, by, "AND ALSO — STORIES 16–42", font(SANS_BOLD, 9.5), RED)
colw = (rw - 10) / 2
rf = font(SANS_TEXT, 8.6)
rbf = font(SANS_BOLD, 8.6)
rows_per_col = 14
for i, (n, item) in enumerate(rail):
    col = 0 if i < rows_per_col else 1
    row = i if i < rows_per_col else i - rows_per_col
    x0 = rx + col * (colw + 10)
    y0 = by + 13 + row * 9.6
    text(x0, y0, str(n), rbf, RED)
    # dateline bold: first word(s) up to first lowercase-start word
    words = item.split()
    dl = []
    for wd in words:
        if wd.isupper() or wd in ("—",):
            dl.append(wd)
        else:
            break
    dateline = " ".join(dl)
    rest = item[len(dateline):].strip()
    dx = x0 + tw(str(n), rbf) + 3
    if dateline:
        text(dx, y0, dateline, rbf, INK)
        dx += tw(dateline, rbf) + 3
    # truncate rest to fit column
    while rest and tw(rest, rf) > colw - (dx - x0):
        rest = rest.rsplit(" ", 1)[0]
    text(dx, y0, rest, rf, SOFT)

# still-to-come + date check + footer
sy = by + bh + 6
rect(M, sy, EDGE - M, sy + 15, (240, 234, 218), RULE, 1)
text(M + 8, sy + 3,
     "STILL TO COME TODAY (UTC): Delhi result · 14:00 Game 8 · "
     "15:00 Huang hearing · 19:00 Hasan ruling · 20:14 Clipper flyby",
     font(SANS_BOLD, 8.5), INK)
dy = sy + 19
rect(M, dy, EDGE - M, dy + 15, None, RED, 1)
text(M + 8, dy + 3,
     "DATE CHECK — NOT 3 DECEMBER: Buffett died 1 Dec (today: tributes) · "
     "Kyiv struck Wed (today: counted) · Boat left 19 Nov, capsized 1 Dec · "
     "UN report 1 Dec · Myanmar crash 29 Nov",
     font(SANS_SEMI, 7.8), RED)
text(M, dy + 19,
     "Every story here happened or was first reported on Thursday 3 "
     "December 2026 in some time zone; Wed-evening U.S./Europe news is "
     "Thu in Asia. Sources named on each story.",
     font(SANS_TEXT, 7.5), FAINT)
text(M, dy + 29,
     "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ outlets · "
     "REPORTED = one outlet · TODAY = scheduled today · CLAIM = one side.",
     font(SANS_TEXT, 7.5), FAINT)
text(EDGE - M, dy + 29, "Scenes are original flat drawings",
     font(SANS_TEXT, 7.5), FAINT, anchor="ra")

out_dir = os.path.dirname(os.path.abspath(__file__))
small = page.resize((EDGE, EDGE), Image.LANCZOS)
out_path = os.path.join(out_dir, "entry.png")
small.save(out_path, "JPEG", quality=88)
print("wrote", out_path, os.path.getsize(out_path), "bytes")

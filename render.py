#!/usr/bin/env python3
"""Render news-image-20261203 entry: '44 YEARS' editorial poster, 1024x1024."""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample
W = 1024 * S
F = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(F + name, int(size * S))

BLACK = "NotoSansDisplay-Black.ttf"
XBLACK = "NotoSans-Black.ttf"
CB = "NotoSans-CondensedBold.ttf"
CBLK = "NotoSans-CondensedBlack.ttf"
BOLD = "NotoSans-Bold.ttf"
SEMI = "NotoSans-SemiBold.ttf"
REG = "NotoSans-Regular.ttf"

INK   = (9, 14, 26)
PANEL = (16, 26, 46)
PAPER = (245, 241, 230)
GOLD  = (242, 183, 5)
RED   = (199, 28, 44)
DRED  = (140, 18, 32)
STONE = (198, 202, 212)
DSTONE= (120, 126, 142)
SIL   = (6, 8, 16)
TEAL  = (38, 122, 158)
LTEAL = (110, 190, 220)
SAFF  = (244, 147, 31)
GREEN = (28, 138, 76)
MAG   = (214, 51, 132)
GREY  = (150, 158, 175)

img = Image.new("RGB", (W, W), INK)
d = ImageDraw.Draw(img, "RGBA")

def X(v): return v * S
def rect(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline, width=int(width * S))
def poly(pts, fill, outline=None, width=1):
    d.polygon([(X(x), X(y)) for x, y in pts], fill=fill, outline=outline, width=int(width * S))
def line(pts, fill, width=2):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=int(width * S))
def ell(x0, y0, x1, y1, fill, outline=None, width=1):
    d.ellipse([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline, width=int(width * S))
def txt(x, y, s, fnt, fill=PAPER, anchor="la", tracking=0):
    if tracking == 0:
        d.text((X(x), X(y)), s, font=fnt, fill=fill, anchor=anchor)
        return d.textbbox((X(x), X(y)), s, font=fnt, anchor=anchor)
    # manual tracking: draw char by char
    widths = [d.textlength(c, font=fnt) for c in s]
    total = sum(widths) + tracking * S * (len(s) - 1)
    if anchor.startswith("m"):
        cx = X(x) - total / 2
    elif anchor.startswith("r"):
        cx = X(x) - total
    else:
        cx = X(x)
    va = anchor[1] if len(anchor) > 1 else "a"
    for c, wch in zip(s, widths):
        d.text((cx, X(y)), c, font=fnt, fill=fill, anchor="l" + va)
        cx += wch + tracking * S
    return (cx - tracking * S,)

def star(cx, cy, r, fill, rot=-90):
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    poly(pts, fill)

# ---------------- masthead ----------------
txt(40, 26, "THURSDAY", font(CB, 21), GOLD, "la", tracking=6)
txt(984, 26, "THE WORLD IN ONE DAY", font(CB, 21), GREY, "ra", tracking=3)
txt(38, 52, "3 DECEMBER 2026", font(BLACK, 74), PAPER, "la", tracking=1)
rect(40, 140, 984, 144, RED)

# ---------------- main scene: Great Hall ----------------
# sky glow
for i in range(60):
    a = int(70 * (1 - i / 60))
    rect(40, 156 + i * 3, 984, 159 + i * 3, (60, 30, 40, a))
# pediment + entablature
poly([(150, 216), (874, 216), (512, 164)], STONE)
rect(140, 216, 884, 234, STONE)
rect(140, 234, 884, 242, DSTONE)
# columns
for i in range(9):
    cx = 178 + i * 83.5
    rect(cx - 15, 242, cx + 15, 372, STONE)
    rect(cx + 6, 242, cx + 15, 372, DSTONE)
    rect(cx - 19, 236, cx + 19, 244, STONE)
    rect(cx - 19, 366, cx + 19, 374, STONE)
rect(140, 374, 884, 384, DSTONE)
# dark hall interior behind figures
rect(300, 242, 724, 374, (24, 16, 26))

# flags
def flag_china(x, y, w=118, h=78):
    line([(x, y - 6), (x, y + h + 150)], (200, 205, 215), 4)
    rect(x, y, x + w, y + h, (222, 30, 38))
    star(x + 24, y + 22, 13, GOLD)
    for dx, dy in [(46, 10), (54, 22), (54, 36), (46, 46)]:
        star(x + dx, y + dy, 5.5, GOLD)
def flag_nk(x, y, w=118, h=78):
    line([(x + w, y - 6), (x + w, y + h + 150)], (200, 205, 215), 4)
    rect(x, y, x + w, y + h, (237, 28, 36))
    rect(x, y, x + w, y + 13, (2, 72, 160))
    rect(x, y + h - 13, x + w, y + h, (2, 72, 160))
    rect(x, y + 13, x + w, y + 18, PAPER)
    rect(x, y + h - 18, x + w, y + h - 13, PAPER)
    ell(x + 14, y + 20, x + 52, y + 58, PAPER)
    star(x + 33, y + 39, 14, (237, 28, 36))
flag_china(58, 168)
flag_nk(848, 168)

# red carpet that is a railway (perspective)
poly([(232, 606), (792, 606), (588, 392), (436, 392)], RED)
poly([(512, 606), (792, 606), (588, 392), (512, 392)], DRED)
# rails converging
line([(330, 606), (478, 392)], (225, 230, 240), 5)
line([(694, 606), (546, 392)], (225, 230, 240), 5)
# sleepers
for t in [0.06, 0.18, 0.32, 0.48, 0.66, 0.86]:
    y = 606 - t * (606 - 392)
    xl = 330 + (478 - 330) * t - 26 * (1 - t)
    xr = 694 - (694 - 546) * t + 26 * (1 - t)
    line([(xl, y), (xr, y)], (90, 10, 18), 7 - t * 3)

# armoured train entering from the left: carriage + locomotive
tx, ty = 40, 462
rect(tx, ty + 4, tx + 104, ty + 60, (18, 22, 34))                       # carriage
for i in range(2):
    rect(tx + 14 + i * 44, ty + 17, tx + 42 + i * 44, ty + 39, GOLD)
rect(tx + 112, ty, tx + 212, ty + 60, (18, 22, 34))                     # locomotive
poly([(tx + 212, ty + 6), (tx + 250, ty + 28), (tx + 250, ty + 60), (tx + 212, ty + 60)], (18, 22, 34))
rect(tx + 112, ty - 12, tx + 196, ty, (18, 22, 34))
rect(tx + 220, ty - 6, tx + 238, ty + 6, (18, 22, 34))                  # cab stack
for i in range(2):
    rect(tx + 126 + i * 40, ty + 15, tx + 152 + i * 40, ty + 37, GOLD)
rect(tx + 220, ty + 24, tx + 244, ty + 42, GOLD)
poly([(tx + 250, ty + 34), (tx + 286, ty + 46), (tx + 250, ty + 52)], (255, 220, 120, 90))  # headlight beam
for wx in [tx + 28, tx + 78, tx + 134, tx + 186, tx + 228]:
    ell(wx - 11, ty + 54, wx + 11, ty + 76, SIL)
    ell(wx - 4, ty + 61, wx + 4, ty + 69, (90, 96, 110))
line([(tx - 6, ty + 78), (tx + 262, ty + 78)], (225, 230, 240), 4)
txt(tx + 6, ty + 90, "1,300 KM BY ARMOURED TRAIN", font(CB, 17), GREY, "la", tracking=1)

# two statesmen silhouettes shaking hands
def statesman(cx, base, flip):
    # legs
    poly([(cx - 20, base), (cx - 6, base), (cx - 4, base - 66), (cx - 16, base - 66)], SIL)
    poly([(cx + 6, base), (cx + 20, base), (cx + 16, base - 66), (cx + 4, base - 66)], SIL)
    # torso
    poly([(cx - 26, base - 60), (cx + 26, base - 60), (cx + 21, base - 128), (cx - 21, base - 128)], SIL)
    # head
    ell(cx - 15, base - 162, cx + 15, base - 130, SIL)
    # outer arm down
    line([(cx - flip * 22, base - 120), (cx - flip * 30, base - 66)], SIL, 13)
    # handshake arm to centre
    line([(cx + flip * 20, base - 118), (512, base - 96)], SIL, 13)
    # rim light
    line([(cx - flip * 24, base - 124), (cx - flip * 26, base - 62)], (255, 205, 90), 3)
statesman(452, 468, 1)
statesman(572, 468, -1)
ell(503, 362, 521, 380, SIL)  # clasped hands

# giant number
txt(760, 268, "44", font(BLACK, 150), GOLD, "ma")
txt(760, 412, "YEARS", font(CBLK, 44), PAPER, "ma", tracking=8)
txt(760, 458, "SINCE 1982", font(CB, 20), GREY, "ma", tracking=3)

# headline
txt(512, 622, "KIM IN BEIJING", font(BLACK, 56), PAPER, "ma", tracking=2)
txt(512, 684, "First North Korean state visit to China since 1982. A 21-gun salute,", font(SEMI, 22), (210, 214, 224), "ma")
txt(512, 712, "ties “tightened” — as Moscow and Washington are left waiting.", font(SEMI, 22), (210, 214, 224), "ma")

# ---------------- bottom panels ----------------
PY = 752
rect(40, PY, 500, 972, PANEL)
rect(524, PY, 984, 972, PANEL)
rect(40, PY, 500, PY + 4, TEAL)
rect(524, PY, 984, PY + 4, SAFF)

# --- Death Valley panel ---
# mountains + water
poly([(52, 872), (150, 806), (238, 872)], (74, 60, 66))
poly([(190, 872), (300, 792), (400, 872)], (94, 74, 76))
poly([(340, 872), (430, 816), (492, 872)], (74, 60, 66))
rect(52, 872, 492, 916, TEAL)
for i, (rx, ry, rw) in enumerate([(90, 884, 60), (210, 896, 80), (330, 882, 54), (150, 906, 70), (380, 900, 64)]):
    line([(rx, ry), (rx + rw, ry)], LTEAL, 3)
# rain streaks (keep clear of the number zone, top-right)
import random
random.seed(3)
for _ in range(40):
    rx = random.uniform(56, 330); ry = random.uniform(770, 856)
    line([(rx, ry), (rx - 5, ry + 16)], (150, 200, 230, 160), 2)
# submerged park sign
sign = Image.new("RGBA", (int(210 * S), int(110 * S)), (0, 0, 0, 0))
sd = ImageDraw.Draw(sign)
sd.rectangle([0, 0, 210 * S, 56 * S], fill=(96, 62, 34, 255))
sd.rectangle([0, 0, 210 * S, 56 * S], outline=(230, 220, 200, 255), width=int(3 * S))
sd.text((105 * S, 28 * S), "DEATH VALLEY", font=font(CBLK, 26), fill=(245, 241, 230, 255), anchor="mm")
sd.rectangle([98 * S, 56 * S, 112 * S, 110 * S], fill=(70, 46, 26, 255))
sign = sign.rotate(8, expand=True, resample=Image.BICUBIC)
img.paste(sign, (int(58 * S), int(826 * S)), sign)
d = ImageDraw.Draw(img, "RGBA")
rect(52, 892, 492, 916, (38, 122, 158, 120))  # water over sign base
txt(478, 764, "2.37″", font(BLACK, 58), LTEAL, "ra")
txt(56, 922, "A YEAR'S RAIN IN ONE DAY", font(CBLK, 27), PAPER, "la", tracking=1)
txt(56, 951, "Wettest day ever in the driest place — LA emergency.", font(REG, 16), (196, 202, 214), "la")

# --- India panel ---
# parliament dome silhouette
gx = 640
rect(gx - 96, 862, gx + 96, 884, (64, 52, 44))            # base block
for i in range(6):
    cx = gx - 80 + i * 32
    rect(cx - 6, 866, cx + 6, 884, (110, 92, 70))          # lit windows
rect(gx - 40, 842, gx + 40, 864, (64, 52, 44))             # drum
d.pieslice([X(gx - 46), X(786), X(gx + 46), X(850)], 180, 360, fill=(88, 70, 54))
rect(gx - 3, 774, gx + 3, 790, GOLD)
ell(gx - 6, 766, gx + 6, 778, GOLD)
for sx in [gx - 78, gx + 78]:                              # flanking cupolas
    d.pieslice([X(sx - 18), X(826), X(sx + 18), X(856)], 180, 360, fill=(88, 70, 54))
    rect(sx - 2, 818, sx + 2, 828, GOLD)
rect(gx - 108, 884, gx + 108, 890, (64, 52, 44))
# seat dots: 1 in 3 reserved
rows, cols = 3, 34
x0, y0, dx, dy = 548, 900, 12.4, 11
for r in range(rows):
    for c in range(cols):
        idx = r * cols + c
        col = MAG if idx % 3 == 0 else (120, 128, 146)
        ell(x0 + c * dx - 3.4, y0 + r * dy - 3.4, x0 + c * dx + 3.4, y0 + r * dy + 3.4, col)
txt(966, 764, "850", font(BLACK, 58), SAFF, "ra")
txt(966, 830, "SEATS", font(CBLK, 24), PAPER, "ra", tracking=4)
txt(540, 930, "33% OF SEATS FOR WOMEN", font(CBLK, 26), PAPER, "la", tracking=1)
txt(540, 956, "Up by half — Lok Sabha 363–166, Rajya Sabha today.", font(REG, 16), (196, 202, 214), "la")

# footer
txt(40, 984, "Reported 3 Dec 2026 · Sources: Reuters · Yonhap · CSIS · FOX Weather/NWS · Times of India", font(REG, 14.5), (120, 128, 146), "la")
txt(984, 984, "make.fun daily", font(REG, 14.5), (120, 128, 146), "ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("/home/hatch/workspace/makefun/newsimg1203-src/entry.png", optimize=True)
print("saved")

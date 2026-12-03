#!/usr/bin/env python3
"""Render news-image-20261203 v2: dense broadsheet, 44 stories, 1024x1024."""
import math, random
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024 * S
F = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(F + name, int(size * S))

SERIF_BLK = "NotoSerifDisplay-Black.ttf"
SERIF_B = "NotoSerifDisplay-Bold.ttf"
SERIF = "NotoSerif-Regular.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_SB = "NotoSans-SemiBold.ttf"
SANS = "NotoSans-Regular.ttf"
COND_B = "NotoSans-CondensedBold.ttf"
COND_BLK = "NotoSans-CondensedBlack.ttf"

PAPER = (247, 243, 233)
INK = (26, 24, 22)
MUT = (105, 100, 92)
RED = (178, 34, 34)
NAVY = (24, 42, 84)
TEAL = (18, 110, 108)
GOLD = (184, 134, 11)
GREEN = (28, 122, 62)
RULE = (196, 188, 172)
SKY = (188, 210, 226)
NIGHT = (28, 34, 58)
SAND = (226, 205, 168)
SEA = (46, 110, 158)

img = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(img, "RGBA")
def X(v): return v * S
def rect(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline, width=int(width * S))
def poly(pts, fill):
    d.polygon([(X(x), X(y)) for x, y in pts], fill=fill)
def line(pts, fill, width=2):
    d.line([(X(x), X(y)) for x, y in pts], fill=fill, width=int(width * S))
def ell(x0, y0, x1, y1, fill, outline=None, width=1):
    d.ellipse([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline, width=int(width * S))
def txt(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((X(x), X(y)), s, font=fnt, fill=fill, anchor=anchor)
def tw(s, fnt):
    return d.textlength(s, font=fnt) / S
def wrap(s, fnt, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def block(x, y, s, fnt, maxw, lh, fill=INK, maxlines=99):
    for i, ln in enumerate(wrap(s, fnt, maxw)[:maxlines]):
        txt(x, y + i * lh, ln, fnt, fill)
    return y + min(len(wrap(s, fnt, maxw)), maxlines) * lh
def chip(x, y, s, fill):
    f = font(COND_B, 10)
    w = tw(s, f) + 10
    rect(x, y, x + w, y + 15, fill)
    txt(x + w / 2, y + 7.5, s, f, (255, 255, 255), "mm")
    return x + w
def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36); rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    poly(pts, fill)

M = 28
CW = 1024 - 2 * M

# ---------- masthead ----------
line([(M, 16), (1024 - M, 16)], INK, 2)
txt(M, 22, "THE WORLD IN ONE DAY", font(COND_BLK, 13), RED)
txt(1024 - M, 22, "44 STORIES · 10 REGIONS · 14 PANELS", font(COND_B, 12), MUT, "ra")
txt(512, 38, "Thursday 3 December 2026", font(SERIF_BLK, 58), INK, "ma")
txt(512, 104, "Kim heads home from Beijing; Kyiv mourns 14; a missile over Riyadh — the day in one page.", font(SERIF, 16.5), (70, 66, 60), "ma")
rect(M, 128, 1024 - M, 160, (255, 255, 255), RULE, 1)
for i, (n, lab) in enumerate([("44", "STORIES"), ("10", "REGIONS"), ("14", "DRAWN PANELS"), ("20+", "SOURCES")]):
    cx = M + CW * (i + 0.5) / 4
    txt(cx - 34, 144, n, font(COND_BLK, 21), RED, "mm")
    txt(cx + 6, 144, lab, font(COND_B, 12), INK, "lm")
    if i: line([(M + CW * i / 4, 134), (M + CW * i / 4, 156)], RULE, 1)
# timeline strip
rect(M, 166, 1024 - M, 196, NAVY)
tl = [("OVERNIGHT", "Riyadh missile"), ("MORNING", "Kim departs"), ("MIDDAY", "Delhi votes"), ("AFTERNOON", "Estonia blocks"), ("EVENING", "Epstein bill"), ("TONIGHT", "Chess Game 8")]
for i, (a, b) in enumerate(tl):
    x = M + 10 + i * (CW - 20) / 6
    txt(x, 170, a, font(COND_B, 9.5), (240, 200, 90))
    txt(x, 182, b, font(SANS_SB, 10.5), (255, 255, 255))

# ---------- scenes ----------
def scene_kyiv(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    for i, (bx, bw, bh) in enumerate([(10, 42, 62), (58, 34, 44), (150, 48, 70), (210, 36, 50), (255, 44, 66)]):
        rect(x + bx, y + h - bh, x + bx + bw, y + h, (44, 52, 78))
        for wy in range(3):
            for wx in range(2):
                rect(x + bx + 7 + wx * 16, y + h - bh + 8 + wy * 16, x + bx + 13 + wx * 16, y + h - bh + 14 + wy * 16, (240, 200, 90))
    ell(x + w - 52, y + 10, x + w - 22, y + 40, (240, 190, 80))
    ell(x + 118, y + 14, x + 168, y + 38, (90, 96, 112))
    ell(x + 128, y + h - 26, x + 162, y + h - 8, (240, 130, 40))
    poly([(x + 100, y + h), (x + 118, y + h - 34), (x + 136, y + h)], (44, 52, 78))
    ell(x + 112, y + h - 44, x + 124, y + h - 32, (44, 52, 78))

def scene_kim(x, y, w, h):
    rect(x, y, x + w, y + h, (214, 226, 234))
    rect(x, y + h - 22, x + w, y + h, (178, 40, 48))
    # hall
    poly([(x + w - 128, y + 34), (x + w - 8, y + 34), (x + w - 68, y + 12)], (150, 140, 120))
    rect(x + w - 124, y + 34, x + w - 12, y + h - 22, (196, 186, 162))
    for i in range(4):
        rect(x + w - 112 + i * 26, y + 42, x + w - 102 + i * 26, y + h - 24, (120, 110, 90))
    # train
    ty = y + h - 52
    rect(x + 8, ty, x + 168, ty + 28, (34, 92, 60))
    rect(x + 8, ty, x + 168, ty + 6, (240, 235, 220))
    for i in range(6):
        rect(x + 16 + i * 25, ty + 11, x + 32 + i * 25, ty + 22, (240, 220, 150))
    for wx in [28, 70, 112, 150]:
        ell(x + wx - 7, ty + 26, x + wx + 7, ty + 40, (30, 30, 30))
    line([(x + 2, ty + 42), (x + 180, ty + 42)], (90, 90, 90), 3)
    star(x + w - 68, y + 20, 6, RED)

def scene_un(x, y, w, h):
    rect(x, y, x + w, y + h, (222, 232, 240))
    rect(x + 14, y + 14, x + 150, y + h - 14, (255, 255, 255), RULE, 1)
    for i in range(5):
        line([(x + 24, y + 26 + i * 12), (x + 140, y + 26 + i * 12)], (150, 155, 165), 3)
    line([(x + 28, y + 26), (x + 96, y + 26)], RED, 4)
    # scales
    cx = x + w - 70
    line([(cx, y + 18), (cx, y + h - 22)], (60, 60, 60), 4)
    line([(cx - 44, y + 26), (cx + 44, y + 26)], (60, 60, 60), 4)
    for sx in [cx - 44, cx + 44]:
        line([(sx, y + 26), (sx - 14, y + 48)], (60, 60, 60), 2)
        line([(sx, y + 26), (sx + 14, y + 48)], (60, 60, 60), 2)
        d.pieslice([X(sx - 18), X(y + 40), X(sx + 18), X(y + 58)], 0, 180, fill=GOLD)
    rect(cx - 24, y + h - 22, cx + 24, y + h - 16, (60, 60, 60))

def scene_boat(x, y, w, h):
    rect(x, y, x + w, y + h, SEA)
    for i in range(4):
        line([(x + 6, y + 12 + i * 14), (x + w - 6, y + 12 + i * 14)], (110, 170, 210), 2)
    poly([(x + 26, y + h - 18), (x + w - 40, y + h - 18), (x + w - 62, y + h - 34), (x + 48, y + h - 34)], (120, 72, 40))
    line([(x + w / 2, y + h - 34), (x + w / 2, y + 8)], (90, 60, 30), 3)
    ell(x + w - 44, y + 12, x + w - 16, y + 40, (255, 255, 255))
    ell(x + w - 38, y + 18, x + w - 22, y + 34, SEA)
    for a in [0, 90, 180, 270]:
        px = x + w - 30 + 11 * math.cos(math.radians(a)); py = y + 26 + 11 * math.sin(math.radians(a))
        ell(px - 5, py - 5, px + 5, py + 5, RED)

def scene_tanker(x, y, w, h):
    rect(x, y, x + w, y + h, (206, 224, 236))
    ell(x + 34, y + 6, x + 56, y + 28, (245, 200, 80))
    txt(x + 98, y + 2, "$96", font(SERIF_BLK, 15), RED)
    rect(x, y + h - 18, x + w, y + h, SEA)
    poly([(x + 12, y + h - 18), (x + w - 24, y + h - 18), (x + w - 42, y + h - 30), (x + 32, y + h - 30)], (30, 44, 66))
    for i in range(3):
        ell(x + 46 + i * 32, y + h - 34, x + 70 + i * 32, y + h - 21, (220, 150, 70))
    rect(x + w - 50, y + h - 46, x + w - 36, y + h - 28, (240, 240, 240))
    rect(x + w - 50, y + h - 46, x + w - 36, y + h - 40, RED)
    mx, my = x + w - 22, y + h - 10
    ell(mx - 7, my - 7, mx + 7, my + 7, (30, 30, 30))
    for a in range(0, 360, 45):
        line([(mx, my), (mx + 11 * math.cos(math.radians(a)), my + 11 * math.sin(math.radians(a)))], (30, 30, 30), 2)

def scene_india(x, y, w, h):
    rect(x, y, x + w, y + h, (240, 226, 196))
    cx = x + w / 2
    d.pieslice([X(cx - 30), X(y + 4), X(cx + 30), X(y + 32)], 180, 360, fill=(150, 110, 70))
    rect(cx - 2, y + 2, cx + 2, y + 12, GOLD)
    rect(x + 18, y + 24, x + w - 18, y + h - 18, (190, 160, 115))
    for i in range(7):
        rect(x + 28 + i * 22, y + 28, x + 36 + i * 22, y + h - 22, (240, 230, 200))
    rect(x + 10, y + h - 18, x + w - 10, y + h - 4, NAVY)
    txt(cx, y + h - 11, "850 SEATS", font(COND_BLK, 13), (255, 255, 255), "mm")

def scene_border(x, y, w, h):
    rect(x, y, x + w, y + h, (214, 220, 226))
    rect(x, y + h - 16, x + w, y + h, (120, 126, 134))
    for i in range(4):
        rect(x + 8 + i * 46, y + 18, x + 42 + i * 46, y + h - 16, (168, 174, 182), (110, 116, 124), 1)
    rect(x + w / 2 - 34, y + 24, x + w / 2 + 34, y + 44, RED)
    txt(x + w / 2, y + 34, "CLOSED", font(COND_BLK, 14), (255, 255, 255), "mm")
    for i in range(6):
        line([(x + 10 + i * 32, y + 52), (x + 26 + i * 32, y + 62)], (90, 96, 104), 2)

def scene_epstein(x, y, w, h):
    rect(x, y, x + w, y + h, (226, 232, 238))
    poly([(x + 16, y + 26), (x + w - 16, y + 26), (x + w / 2, y + 8)], (170, 176, 186))
    for i in range(5):
        rect(x + 30 + i * 30, y + 28, x + 38 + i * 30, y + h - 24, (240, 242, 246))
    rect(x + 12, y + h - 22, x + w - 12, y + h - 8, NAVY)
    txt(x + w / 2, y + h - 15, "TO TRUMP'S DESK", font(COND_BLK, 11), (255, 255, 255), "mm")

def scene_bus(x, y, w, h):
    rect(x, y, x + w, y + h, (196, 220, 200))
    poly([(x, y + h), (x + 60, y + 18), (x + 120, y + h)], (110, 150, 105))
    poly([(x + 90, y + h), (x + w - 30, y + 26), (x + w, y + h)], (90, 130, 90))
    bx, by = x + 56, y + 14
    rect(bx, by, bx + 78, by + 22, (206, 60, 50))
    for i in range(4):
        rect(bx + 6 + i * 20, by + 5, bx + 20 + i * 20, by + 15, (240, 240, 220))
    ell(bx + 10, by + 19, bx + 24, by + 33, (30, 30, 30))
    ell(bx + 54, by + 19, bx + 68, by + 33, (30, 30, 30))

def scene_storm(x, y, w, h):
    rect(x, y, x + w, y + h, (40, 58, 86))
    poly([(x, y + h - 24), (x + 50, y + 22), (x + 100, y + h - 24)], (70, 62, 66))
    poly([(x + 80, y + h - 24), (x + w - 30, y + 28), (x + w, y + h - 24)], (90, 76, 78))
    rect(x, y + h - 24, x + w, y + h, (38, 122, 158))
    random.seed(7)
    for _ in range(26):
        rx = random.uniform(x + 4, x + w - 10); ry = random.uniform(y + 4, y + h - 34)
        line([(rx, ry), (rx - 4, ry + 12)], (150, 200, 230), 2)
    rect(x + 34, y + h - 38, x + 106, y + h - 22, (110, 72, 36))
    txt(x + 70, y + h - 30, "DEATH VALLEY", font(COND_B, 9), (255, 255, 255), "mm")

def scene_msf(x, y, w, h):
    rect(x, y, x + w, y + h, (236, 228, 210))
    rect(x + 16, y + 18, x + 112, y + h - 10, (255, 255, 255), RULE, 1)
    rect(x + 56, y + 27, x + 74, y + 47, RED)
    rect(x + 49, y + 33, x + 81, y + 41, RED)
    rect(x + 124, y + h - 30, x + w - 14, y + h - 12, (255, 255, 255), RULE, 1)
    rect(x + 146, y + h - 27, x + 156, y + h - 16, RED)
    rect(x + 142, y + h - 24, x + 160, y + h - 20, RED)
    ell(x + 134, y + h - 16, x + 146, y + h - 4, (40, 40, 40))
    ell(x + w - 34, y + h - 16, x + w - 22, y + h - 4, (40, 40, 40))

def scene_bougainville(x, y, w, h):
    rect(x, y, x + w, y + h, (222, 234, 216))
    poly([(x + 20, y + h - 14), (x + w / 2, y + 16), (x + w - 20, y + h - 14)], (90, 140, 80))
    rect(x + w - 64, y + 8, x + w - 8, y + 30, NAVY)
    txt(x + w - 36, y + 19, "VOTE", font(COND_BLK, 12), (255, 255, 255), "mm")
    txt(x + 30, y + 6, "97.7%", font(SERIF_BLK, 15), RED)

def scene_chess(x, y, w, h):
    rect(x, y, x + w, y + h, (238, 230, 210))
    s = 11
    for r in range(4):
        for c in range(6):
            col = (60, 54, 48) if (r + c) % 2 else (250, 246, 236)
            rect(x + 12 + c * s, y + 12 + r * s, x + 12 + (c + 1) * s, y + 12 + (r + 1) * s, col)
    ell(x + 30, y + 8, x + 44, y + 22, (250, 246, 236), (60, 54, 48), 1)
    ell(x + w - 56, y + 10, x + w - 16, y + 50, (255, 255, 255), (60, 54, 48), 2)
    line([(x + w - 36, y + 30), (x + w - 36, y + 18)], (60, 54, 48), 2)
    line([(x + w - 36, y + 30), (x + w - 26, y + 34)], (60, 54, 48), 2)
    txt(x + 96, y + h - 15, "2.5-4.5", font(COND_BLK, 11), RED)

def scene_riyadh(x, y, w, h):
    rect(x, y, x + w, y + h, NIGHT)
    rect(x + w - 58, y + 8, x + w - 18, y + h, (52, 60, 86))
    for wy in range(4):
        rect(x + w - 50, y + 16 + wy * 13, x + w - 42, y + 22 + wy * 13, (240, 200, 90))
        rect(x + w - 34, y + 16 + wy * 13, x + w - 26, y + 22 + wy * 13, (240, 200, 90))
    rect(x + 12, y + 30, x + 44, y + h, (44, 52, 78))
    rect(x + 54, y + 44, x + 78, y + h, (44, 52, 78))
    ell(x + w - 84, y + 6, x + w - 52, y + 26, (110, 116, 130))
    poly([(x + 30, y + 16), (x + w - 70, y + 14), (x + w - 66, y + 20), (x + 30, y + 22)], (240, 170, 80))
    ell(x + w - 72, y + 10, x + w - 60, y + 22, (250, 210, 110))

# ---------- card helpers ----------
def lead_card(x, y, w, num, kick, head, body, src, chip_s, chip_c, scene):
    scene(x, y, w, 88)
    ell(x + 8, y + 8, x + 28, y + 28, RED)
    txt(x + 18, y + 18, str(num), font(SANS_B, 12), (255, 255, 255), "mm")
    yy = y + 96
    txt(x, yy, kick, font(COND_BLK, 11), RED)
    yy = block(x, yy + 15, head, font(SERIF_B, 21), w, 24, INK, 2)
    yy = block(x, yy + 2, body, font(SANS, 12), w, 15, (60, 56, 50), 3)
    txt(x, yy + 3, src, font(SANS, 9.5), MUT)
    chip(x + w - tw(chip_s, font(COND_B, 10)) - 10, yy + 1, chip_s, chip_c)
    return yy + 20

def mid_card(x, y, w, num, kick, head, body, src, scene):
    scene(x, y, w, 54)
    ell(x + 6, y + 6, x + 22, y + 22, RED)
    txt(x + 14, y + 14, str(num), font(SANS_B, 10), (255, 255, 255), "mm")
    yy = y + 60
    txt(x, yy, kick, font(COND_BLK, 9), RED)
    yy = block(x, yy + 12, head, font(SERIF_B, 14.5), w, 17, INK, 3)
    yy = block(x, yy + 1, body, font(SANS, 10), w, 12.5, (60, 56, 50), 3)
    txt(x, yy + 2, src, font(SANS, 8.5), MUT)
    return yy + 14

# leads
ly = 204
lw = (CW - 20) / 3
ends = []
ends.append(lead_card(M, ly, lw, 1, "1 · EUROPE · UKRAINE — WAR", "Kyiv and Kharkiv mourn 14 after strikes",
    "Eight killed in Kyiv, six at a Kharkiv bus station; a drone hit Germany's embassy and the opera lost a musician.", "SOURCE: REUTERS", "CONFIRMED", GREEN, scene_kyiv))
ends.append(lead_card(M + lw + 10, ly, lw, 2, "2 · EAST ASIA · CHINA — DIPLOMACY", "Kim ends Beijing visit, heads home",
    "First North Korean state visit since 1982 closes with Xi pledging closer ties; Kim returns by armoured train.", "SOURCE: REUTERS · KCNA", "THU", TEAL, scene_kim))
ends.append(lead_card(M + 2 * (lw + 10), ly, lw, 3, "3 · MIDDLE EAST · LEBANON — LAW", "UN: Israel war crimes in Lebanon",
    "UN finds reasonable grounds; Hezbollah attacks on civilians also war crimes, as Beirut protests a second night.", "SOURCE: OHCHR · REUTERS", "OFFICIAL", NAVY, scene_un))
my = max(ends) + 8
line([(M, my - 4), (1024 - M, my - 4)], RULE, 1)

mw = (CW - 28) / 5
row1 = [
    (4, "AFRICA · MAURITANIA", "Boat toll put at 224 dead", "395 aboard from Senegal; only 171 survived off Nouadhibou.", "BBC", scene_boat),
    (5, "MIDDLE EAST · HORMUZ", "Tanker hit; oil tops $96", "LNG ship struck leaving Hormuz; Iran claims two mine hits.", "UKMTO · OILPRICE", scene_tanker),
    (6, "SOUTH ASIA · INDIA", "Delhi votes on 850 seats", "Upper house decides Thursday; lower house passed 363–166.", "TIMES OF INDIA", scene_india),
    (7, "EUROPE · ESTONIA", "Russia border shut tight", "Concrete blocks seal crossings indefinitely over sabotage.", "AP · ERR", scene_border),
    (8, "N. AMERICA · U.S.", "Epstein bill reaches Trump", "Senate passes files bill; estate's $35m deal approved.", "AP", scene_epstein),
]
e1 = [mid_card(M + i * (mw + 7), my, mw, n, k, hd, b, s, sc) for i, (n, k, hd, b, s, sc) in enumerate(row1)]
my2 = max(e1) + 6
line([(M, my2 - 4), (1024 - M, my2 - 4)], RULE, 1)
row2 = [
    (9, "S.E. ASIA · MYANMAR", "Bus crash kills at least 24", "School bus plunges into a ravine; students among dead.", "AP", scene_bus),
    (10, "N. AMERICA · CALIFORNIA", "Storm floods the south", "Newsom declares emergency; Death Valley's wettest day.", "NWS · FOX WEATHER", scene_storm),
    (11, "MIDDLE EAST · GAZA", "Two MSF staff killed", "Strike hits marked Gaza clinic; MSF condemns deaths.", "MSF", scene_msf),
    (12, "OCEANIA · BOUGAINVILLE", "PNG rejects independence", "Parliament votes 81–25 against the 97.7% referendum.", "REUTERS · XINHUA", scene_bougainville),
    (13, "EUROPE · GENEVA", "Gukesh faces Game 8", "Champion trails Sindarov 2.5–4.5 in world title match.", "CHESS.COM", scene_chess),
]
e2 = [mid_card(M + i * (mw + 7), my2, mw, n, k, hd, b, s, sc) for i, (n, k, hd, b, s, sc) in enumerate(row2)]
# Riyadh as a wide strip card under row2? Instead fold into bottom-left map area top: place as 14th panel beside map
by = max(e2) + 8
line([(M, by - 4), (1024 - M, by - 4)], RULE, 1)

# ---------- bottom: Riyadh panel + map + also list ----------
# Riyadh panel (14th)
rx, rw = M, 300
scene_riyadh(rx, by, rw, 54)
ell(rx + 6, by + 6, rx + 22, by + 22, RED)
txt(rx + 14, by + 14, "14", font(SANS_B, 10), (255, 255, 255), "mm")
txt(rx, by + 60, "MIDDLE EAST · SAUDI ARABIA — THU 2 A.M.", font(COND_BLK, 9), RED)
yy = block(rx, by + 72, "Houthi missile debris hits Riyadh tower", font(SERIF_B, 15), rw, 18, INK, 2)
yy = block(rx, yy + 1, "Coalition says it destroyed a cruise missile; boom and smoke over Olaya.", font(SANS, 10), rw, 12.5, (60, 56, 50), 2)
txt(rx, yy + 2, "SOURCE: REUTERS", font(SANS, 8.5), MUT)

# map under Riyadh
mapy = yy + 16
rect(rx, mapy, rx + rw, mapy + 60, (214, 230, 238))
land = (196, 186, 152)
poly([(rx + 18, mapy + 22), (rx + 62, mapy + 12), (rx + 78, mapy + 30), (rx + 56, mapy + 48), (rx + 30, mapy + 42)], land)  # N America
poly([(rx + 66, mapy + 50), (rx + 88, mapy + 48), (rx + 92, mapy + 68), (rx + 74, mapy + 74)], land)  # S America
poly([(rx + 140, mapy + 16), (rx + 176, mapy + 12), (rx + 182, mapy + 28), (rx + 148, mapy + 32)], land)  # Europe
poly([(rx + 142, mapy + 36), (rx + 176, mapy + 34), (rx + 184, mapy + 56), (rx + 162, mapy + 70), (rx + 146, mapy + 54)], land)  # Africa
poly([(rx + 186, mapy + 14), (rx + 262, mapy + 12), (rx + 272, mapy + 34), (rx + 232, mapy + 46), (rx + 196, mapy + 36)], land)  # Asia
poly([(rx + 238, mapy + 56), (rx + 268, mapy + 54), (rx + 270, mapy + 68), (rx + 244, mapy + 70)], land)  # Oceania
pins = [(1, 168, 24), (2, 252, 26), (3, 188, 34), (4, 138, 44), (5, 196, 40), (6, 222, 38), (7, 162, 18), (8, 46, 26), (9, 238, 44), (10, 30, 30), (11, 190, 42), (12, 276, 58), (13, 152, 24), (14, 200, 44)]
for n, px, py in pins:
    ell(rx + px - 6, mapy + py - 6, rx + px + 6, mapy + py + 6, RED)
    txt(rx + px, mapy + py, str(n), font(SANS_B, 7), (255, 255, 255), "mm")
txt(rx, mapy + 64, "WHERE IT HAPPENED — PINS 1–14", font(COND_B, 9), MUT)

# also list
ax = M + 316
aw = 1024 - M - ax
txt(ax, by, "AND ALSO — STORIES 15–44", font(COND_BLK, 12), RED)
also = [
    "15 Rubio warns Ukraine war may spill over — Reuters",
    "16 Kyiv seeks 60 Patriot interceptors held in U.S. — Reuters",
    "17 Latvia tightens Russia border, keeps it open — Reuters",
    "18 Germany plans €6.7bn space defence package — SZ/NDR",
    "19 Nvidia's Huang faces Senate hearing Thursday — Reuters",
    "20 U.S. Treasury moves on bank over Iran deals — Reuters",
    "21 Trump clears Syria for U.S. military aid — Reuters",
    "22 Syrian embassy reopens in Ankara — Arab News",
    "23 Israel demolishes six settler outposts — Reuters",
    "24 Eisenkot's path to oust Netanyahu narrows — Reuters",
    "25 Hezbollah backers protest in Beirut again — Reuters",
    "26 Lebanon sends Assad adviser to France — Al Jazeera",
    "27 UAE quits Sudan peace Quad — Reuters",
    "28 Senegal asks TikTok to cut boat posts — Reuters",
    "29 Bomb kills 3 schoolchildren in Pakistan — Reuters",
    "30 Mexico lawmakers camp inside election HQ — Reuters",
    "31 Floods sweep Tijuana in Pacific storm — Reuters",
    "32 Paraguay ex-first lady charged — Reuters",
    "33 Gambia's Barrow vows term limits — Reuters",
    "34 Chile fines French runners $50k — Reuters",
    "35 Slovakia evacuates Roma after deadly fire — Reuters",
    "36 Nobel Peace chief denied new term — Reuters",
    "37 Court clears Fort Hood execution — Reuters",
    "38 Gaza storm puts 200,000 children at risk — Save Children",
    "39 Houthi drone kills 4 children in Yemen — Arab News",
    "40 Yen slides to 161.47, 4-month low — Argus",
    "41 Dow gains a 7th day; gold near $3,660 — Argus",
    "42 KOSPI rises 1.22% for fifth gain — Argus",
    "43 'Slopaganda' is Oxford's word of 2026 — OUP",
    "44 Congo Ebola deaths pass 6,000 — WHO via Argus",
]
colw = aw / 2 - 6
f_also = font(SANS, 9.8)
for i, s in enumerate(also):
    cx = ax + (0 if i < 15 else colw + 12)
    cy = by + 18 + (i % 15) * 12.2
    # bold number
    num, rest = s.split(" ", 1)
    txt(cx, cy, num, font(SANS_B, 9.8), RED)
    txt(cx + 20, cy, rest, f_also, INK)

fy = mapy + 78
rect(M, fy, 1024 - M, fy + 30, (255, 255, 255), RULE, 1)
txt(M + 8, fy + 4, "DATE CHECK — NOT 3 DECEMBER:", font(COND_BLK, 9.5), RED)
txt(M + 8, fy + 16, "Buffett died 1 Dec · Alaska 7.5 quake 29 Nov · Kim arrived 1 Dec (today: he leaves) · UN report published 1 Dec (today: fallout) · Fed meets 9 Dec.", font(SANS, 9.5), (60, 56, 50))
txt(M, fy + 36, "Every story happened or was first reported Thu 3 Dec 2026 in some time zone. Wed-evening U.S./Europe news is Thu in Asia. Sources named on each story.", font(SANS, 9), MUT)
txt(1024 - M, fy + 36, "Scenes are original flat drawings · make.fun daily", font(SANS, 9), MUT, "ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save("/home/hatch/workspace/makefun/newsimg1203-v2-src/entry.png", format="JPEG", quality=80, optimize=True)
import os
print("saved", os.path.getsize("/home/hatch/workspace/makefun/newsimg1203-v2-src/entry.png"))

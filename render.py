#!/usr/bin/env python3
"""Render the v9 front page for news-image-20261203.

Outcomes edition, second refresh: Thursday 3 December 2026 with every
result that has since landed (Game 8 draw, NASA Clipper confirmation,
Huang's admission, revised Kyiv/Gaza/Mauritania tolls) plus four
clearly-labelled Friday outcomes in the rail. Draws a 2048x2048
broadsheet with PIL flat scenes, downsamples to a 1024x1024 PNG
written as entry.png. Deterministic: no clock, no randomness, no
network in the image path. Run twice, get identical bytes.
"""
import io
import os
import time

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
S = 2  # supersample factor: draw at 2048, ship at 1024
W = 1024 * S
H = 1024 * S

CREAM = (246, 241, 231)
INK = (24, 24, 28)
NAVY = (23, 36, 64)
RED = (178, 34, 34)
GOLD = (214, 164, 32)
TEAL = (31, 111, 120)
SAND = (222, 205, 168)
SKY = (150, 190, 220)
NIGHT = (18, 24, 52)
GREEN = (46, 110, 62)
GREY = (110, 108, 104)
LIGHT = (255, 253, 248)
BROWN = (110, 70, 40)


def font(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), int(size * S))


SERIF_BLACK = "NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "NotoSerifDisplay-Bold.ttf"
SERIF = "NotoSerif-Regular.ttf"
SANS = "NotoSans-Regular.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_SB = "NotoSans-SemiBold.ttf"
COND_B = "NotoSans-CondensedBold.ttf"
COND_BLK = "NotoSans-CondensedBlack.ttf"


def txt(d, xy, s, f, fill=INK, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def rect(d, box, fill, outline=None, width=1):
    d.rectangle([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
                fill=fill, outline=outline, width=int(width * S))


def line(d, pts, fill=INK, width=1):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=int(width * S))


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse([box[0] * S, box[1] * S, box[2] * S, box[3] * S],
              fill=fill, outline=outline, width=int(width * S))


def poly(d, pts, fill):
    d.polygon([(x * S, y * S) for x, y in pts], fill=fill)


def text_w(d, s, f):
    return d.textlength(s, font=f) / S


def wrap(d, s, f, max_w):
    words = s.split()
    rows, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(d, trial, f) <= max_w or not cur:
            cur = trial
        else:
            rows.append(cur)
            cur = w
    if cur:
        rows.append(cur)
    return rows


def badge(d, x, y, s, fsize=15):
    """Red numeral badge pinned to a scene's top-right corner."""
    f = font(COND_BLK, fsize)
    w = text_w(d, s, f) + 12
    rect(d, (x - w, y, x, y + fsize + 9), RED)
    txt(d, (x - w / 2, y + 4), s, f, fill=(255, 255, 255), anchor="ma")
    return w


def chip(d, x, y, s, fill):
    f = font(SANS_B, 6.5)
    w = text_w(d, s, f) + 10
    rect(d, (x - w, y, x, y + 11), fill)
    txt(d, (x - w / 2, y + 2), s, f, fill=(255, 255, 255), anchor="ma")


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), NIGHT)
    for i, (bx, bw, bh) in enumerate([(8, 34, 58), (48, 26, 78), (80, 40, 66),
                                      (196, 30, 84), (232, 42, 60), (280, 30, 72)]):
        rect(d, (x + bx, y + h - bh, x + bx + bw, y + h), (38, 48, 86))
        for wy in range(int(y + h - bh + 8), int(y + h - 6), 12):
            for wx in range(int(x + bx + 5), int(x + bx + bw - 5), 9):
                if (wx * 7 + wy * 3) % 5:
                    rect(d, (wx, wy, wx + 4, wy + 5), (240, 205, 110))
    ellipse(d, (x + 150, y + 18, x + 196, y + 64), (245, 180, 60))
    ellipse(d, (x + 158, y + 26, x + 188, y + 56), (250, 205, 90))
    poly(d, [(x + 168, y + 40), (x + 178, y + 40), (x + 173, y + 78)], (250, 220, 130))
    ellipse(d, (x + 160, y + 74, x + 186, y + 86), (200, 90, 40))


def scene_delhi(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (250, 226, 190))
    ellipse(d, (x + w - 70, y + 8, x + w - 34, y + 44), (245, 180, 60))
    base = y + h - 16
    rect(d, (x + 30, base - 6, x + w - 30, base), (150, 90, 60))
    for i in range(7):
        cx = x + 52 + i * 38
        rect(d, (cx, base - 46, cx + 12, base - 6), (170, 105, 70))
    rect(d, (x + 24, base - 56, x + w - 24, base - 46), (150, 90, 60))
    poly(d, [(x + w / 2 - 44, base - 56), (x + w / 2 + 44, base - 56),
             (x + w / 2, base - 84)], (120, 70, 45))
    rect(d, (x + w / 2 - 3, base - 96, x + w / 2 + 3, base - 82), (120, 70, 45))
    poly(d, [(x + w / 2 + 3, base - 96), (x + w / 2 + 26, base - 91),
             (x + w / 2 + 3, base - 86)], (240, 140, 40))


def scene_kim(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (190, 215, 235))
    ellipse(d, (x + w - 86, y + 10, x + w - 46, y + 50), (245, 180, 60))
    rect(d, (x, y + h - 26, x + w, y + h), (120, 90, 70))
    rect(d, (x, y + h - 34, x + w, y + h - 26), (90, 70, 55))
    for i in range(9):
        rect(d, (x + 14 + i * 36, y + h - 30, x + 26 + i * 36, y + h - 24), (70, 55, 45))
    rect(d, (x + 44, y + h - 76, x + 240, y + h - 34), (34, 92, 52))
    rect(d, (x + 44, y + h - 76, x + 240, y + h - 68), (220, 60, 50))
    for i in range(6):
        rect(d, (x + 56 + i * 30, y + h - 62, x + 76 + i * 30, y + h - 46), (225, 235, 240))
    rect(d, (x + 240, y + h - 66, x + 272, y + h - 34), (28, 76, 44))
    for cx in (70, 110, 160, 205, 252):
        ellipse(d, (x + cx - 8, y + h - 40, x + cx + 8, y + h - 24), (30, 30, 34))
    rect(d, (x + 282, y + h - 84, x + 288, y + h - 34), (90, 70, 55))
    poly(d, [(x + 288, y + h - 84), (x + 312, y + h - 78), (x + 288, y + h - 72)], RED)


def scene_boat(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (120, 180, 210))
    rect(d, (x, y + h - 30, x + w, y + h), (40, 100, 150))
    for i in range(6):
        yy = y + h - 24 + (i % 2) * 8
        line(d, [(x + 8 + i * 32, yy), (x + 22 + i * 32, yy - 5), (x + 36 + i * 32, yy)],
             fill=(200, 225, 240), width=2)
    poly(d, [(x + 40, y + h - 34), (x + 150, y + h - 34), (x + 132, y + h - 14),
             (x + 58, y + h - 14)], BROWN)
    rect(d, (x + 92, y + h - 62, x + 96, y + h - 34), (90, 60, 35))
    poly(d, [(x + 96, y + h - 62), (x + 96, y + h - 38), (x + 124, y + h - 38)], (245, 240, 225))
    ellipse(d, (x + 160, y + 10, x + 182, y + 32), (245, 180, 60))


def scene_thermo(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (252, 214, 170))
    ellipse(d, (x + 116, y + 26, x + 142, y + 52), (245, 160, 50))
    cx = x + 54
    rect(d, (cx - 9, y + 10, cx + 9, y + h - 26), (255, 255, 255), outline=(150, 90, 60), width=1.5)
    rect(d, (cx - 5, y + 22, cx + 5, y + h - 26), RED)
    ellipse(d, (cx - 16, y + h - 42, cx + 16, y + h - 10), RED, outline=(150, 90, 60), width=1.5)
    for i, lab in enumerate(["2.3°", "2.0°", "1.5°"]):
        yy = y + 20 + i * 20
        line(d, [(cx + 12, yy), (cx + 26, yy)], fill=(150, 90, 60), width=1.5)
        txt(d, (cx + 29, yy - 5), lab, font(SANS_B, 8), fill=(150, 60, 40))


def scene_un(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (225, 232, 240))
    base = y + h - 12
    rect(d, (x + 16, base - 5, x + w - 16, base), NAVY)
    for i in range(6):
        cx = x + 30 + i * 30
        rect(d, (cx, base - 40, cx + 10, base - 5), NAVY)
    poly(d, [(x + 10, base - 40), (x + w - 10, base - 40), (x + w / 2, base - 62)], NAVY)
    ellipse(d, (x + w / 2 - 14, base - 34, x + w / 2 + 14, base - 6), GOLD)


def scene_clipper(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), NIGHT)
    for i in range(26):
        sx = x + (i * 53) % int(w - 12) + 6
        sy = y + (i * 37) % int(h - 16) + 6
        ellipse(d, (sx, sy, sx + 2.5, sy + 2.5), (235, 240, 250))
    ellipse(d, (x + 118, y + h - 46, x + 196, y + h + 32), (70, 140, 200))
    ellipse(d, (x + 132, y + h - 38, x + 168, y + h - 8), (90, 170, 110))
    line(d, [(x + 20, y + 16), (x + 96, y + 40), (x + 140, y + h - 44)], fill=(240, 200, 110), width=2)
    poly(d, [(x + 128, y + h - 52), (x + 146, y + h - 46), (x + 132, y + h - 40)], (240, 200, 110))
    rect(d, (x + 30, y + 10, x + 62, y + 22), (200, 210, 225))
    rect(d, (x + 62, y + 13, x + 74, y + 19), GOLD)
    # confirmation tick: NASA has the spacecraft healthy after the pass
    line(d, [(x + 150, y + 14), (x + 158, y + 24), (x + 174, y + 6)], fill=(120, 220, 140), width=3)


def scene_senate(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (238, 232, 218))
    base = y + h - 10
    rect(d, (x + 14, base - 5, x + w - 14, base), (120, 110, 95))
    for i in range(5):
        cx = x + 30 + i * 34
        rect(d, (cx, base - 36, cx + 9, base - 5), (150, 140, 120))
    poly(d, [(x + 8, base - 36), (x + w - 8, base - 36), (x + w / 2, base - 54)], (120, 110, 95))
    ellipse(d, (x + w / 2 - 10, base - 30, x + w / 2 + 10, base - 10), (90, 80, 70))
    rect(d, (x + w / 2 - 14, base - 10, x + w / 2 + 14, base - 5), (60, 60, 70))


def scene_chess(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (240, 236, 224))
    # board, left: 8x8 with the two kings' pieces still on it
    bx, by, sq = x + 8, y + 3, 6.4
    for r in range(8):
        for c in range(8):
            fill = (245, 238, 220) if (r + c) % 2 == 0 else (150, 105, 70)
            rect(d, (bx + c * sq, by + r * sq, bx + (c + 1) * sq, by + (r + 1) * sq), fill)
    rect(d, (bx, by, bx + 8 * sq, by + 8 * sq), None, outline=BROWN, width=1.5)
    # white king, low on the board (champion Gukesh, still winless)
    kx, ky = bx + 3.5 * sq, by + 7.6 * sq
    poly(d, [(kx - 6, ky), (kx + 6, ky), (kx + 3.5, ky - 11), (kx - 3.5, ky - 11)], (252, 250, 244))
    line(d, [(kx - 6, ky), (kx - 3.5, ky - 11), (kx + 3.5, ky - 11), (kx + 6, ky)], fill=BROWN, width=1.2)
    line(d, [(kx, ky - 17), (kx, ky - 10)], fill=BROWN, width=2)
    line(d, [(kx - 3.5, ky - 14), (kx + 3.5, ky - 14)], fill=BROWN, width=2)
    # black queen, high on the board (challenger Sindarov, two points clear)
    qx, qy = bx + 5.5 * sq, by + 2.6 * sq
    poly(d, [(qx - 6, qy), (qx + 6, qy), (qx + 3.5, qy - 10), (qx - 3.5, qy - 10)], (35, 32, 40))
    for dx in (-4.5, 0, 4.5):
        ellipse(d, (qx + dx - 2, qy - 15, qx + dx + 2, qy - 11), GOLD)
    # score pips, right: Sindarov 5, Gukesh 3 (eight games, draws halved)
    px = x + 70
    txt(d, (px, y + 7), "SINDAROV", font(SANS_B, 7.5), fill=INK)
    for i in range(5):
        rect(d, (px + i * 12, y + 17, px + i * 12 + 9, y + 26), GOLD, outline=(170, 130, 30), width=1)
    txt(d, (px, y + 30), "GUKESH", font(SANS_B, 7.5), fill=INK)
    for i in range(3):
        rect(d, (px + i * 12, y + 40, px + i * 12 + 9, y + 49), NAVY)
    txt(d, (px + 66, y + 40), "41 MOVES", font(COND_BLK, 9.5), fill=RED)


def scene_court(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (235, 228, 210))
    cx = x + w / 2
    rect(d, (cx - 3, y + 12, cx + 3, y + h - 26), (110, 85, 55))
    rect(d, (cx - 52, y + 16, cx + 52, y + 21), (110, 85, 55))
    for sx in (cx - 52, cx + 52):
        line(d, [(sx, y + 21), (sx - 12, y + 36)], fill=(110, 85, 55), width=1.5)
        line(d, [(sx, y + 21), (sx + 12, y + 36)], fill=(110, 85, 55), width=1.5)
        poly(d, [(sx - 14, y + 36), (sx + 14, y + 36), (sx, y + 44)], (150, 120, 75))
    rect(d, (cx - 30, y + h - 26, cx + 30, y + h - 20), (110, 85, 55))
    txt(d, (cx, y + h - 18), "SAT 13:00 CT", font(COND_BLK, 9), fill=RED, anchor="ma")


def scene_buffett(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (240, 246, 238))
    pts = [(x + 16, y + h - 18), (x + 58, y + h - 30), (x + 96, y + h - 26),
           (x + 134, y + h - 48), (x + 168, y + 16)]
    line(d, pts, fill=GREEN, width=3)
    poly(d, [(x + 168, y + 12), (x + 178, y + 24), (x + 160, y + 26)], GREEN)
    ellipse(d, (x + 84, y + 12, x + 112, y + 40), GOLD, outline=(170, 130, 30), width=1.5)
    txt(d, (x + 98, y + 17), "$", font(SERIF_BLACK, 15), fill=(120, 90, 20), anchor="ma")


def scene_spain(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (245, 243, 238))
    bars = [("PP 132", 132, (60, 110, 180)), ("Vox 52", 52, (90, 160, 90)),
            ("PSOE 116", 116, (200, 70, 60))]
    for i, (lab, v, c) in enumerate(bars):
        yy = y + 12 + i * 20
        rect(d, (x + 52, yy, x + 52 + v * 0.95, yy + 13), c)
        txt(d, (x + 48, yy + 2), lab, font(SANS_B, 7.5), fill=INK, anchor="ra")
    mx = x + 52 + 176 * 0.95
    line(d, [(mx, y + 8), (mx, y + h - 8)], fill=RED, width=2)
    txt(d, (mx, y + h - 8), "176", font(SANS_B, 7), fill=RED, anchor="ma")


def scene_gaza(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (205, 218, 228))
    rect(d, (x, y + h - 22, x + w, y + h), (110, 140, 165))
    for i in range(5):
        tx = x + 12 + i * 38
        poly(d, [(tx, y + h - 22), (tx + 17, y + h - 48), (tx + 34, y + h - 22)],
             (238, 232, 215))
    for i in range(14):
        rx = x + 8 + (i * 29) % int(w - 16)
        line(d, [(rx, y + 8 + (i % 3) * 7), (rx - 4, y + 20 + (i % 3) * 7)],
             fill=(90, 130, 170), width=1.5)


SCENES = {
    "kyiv": scene_kyiv, "delhi": scene_delhi, "kim": scene_kim,
    "boat": scene_boat, "thermo": scene_thermo, "un": scene_un,
    "clipper": scene_clipper, "senate": scene_senate, "chess": scene_chess,
    "court": scene_court, "buffett": scene_buffett, "spain": scene_spain,
    "gaza": scene_gaza,
}

LEADS = [
    dict(n=1, kicker="EUROPE · UKRAINE — WAR", scene="kyiv", badge="33 IN 3 DAYS",
         head="Day 3 of strikes: 5 dead in Kyiv",
         body="Oasis mall hit 08:27: 4 dead, 12 hurt; 5th killed across Kyiv. 33 civilians in 3 days — UN: Kyiv's fiercest raids since 2022.",
         src="AP · Ukrinform", chip="CONFIRMED", chip_c=GREEN, region="EUROPE"),
    dict(n=2, kicker="SOUTH ASIA · INDIA — VOTE", scene="delhi", badge="177–65",
         head="Delhi votes 850 seats, 33% women",
         body="Upper house passes delimitation 177–65 Thu. Now 14 state assemblies must ratify; opposition cries 'manufactured majority'.",
         src="PTI · Telegraph", chip="CONFIRMED", chip_c=GREEN, region="SOUTH ASIA"),
    dict(n=3, kicker="EAST ASIA · CHINA — DIPLOMACY", scene="kim", badge="44 YRS",
         head="Kim ends Beijing visit, heads home",
         body="Thu in Tianjin: dairy plant and port tour, seen off by Wang Huning. Train crossed home Fri dawn; Xi pledges deeper trade.",
         src="KCNA · Reuters", chip="CONFIRMED", chip_c=GREEN, region="EAST ASIA"),
]

MIDS = [
    dict(n=4, kicker="AFRICA · MAURITANIA", scene="boat", badge="224",
         head="224 missing off Mauritania",
         body="118 bodies recovered; 176 reached shore. Bargny counts 395 aboard; IOM verifies 100+ dead.",
         src="BBC · IOM", chip="REPORTED", chip_c=(150, 110, 40), region="AFRICA"),
    dict(n=5, kicker="GLOBAL · CLIMATE", scene="thermo", badge="2.05°C",
         head="November: first month over 2°C",
         body="Copernicus: Nov averaged 2.05°C over pre-industrial; peak 2.30°C.",
         src="Copernicus · AFP", chip="OFFICIAL", chip_c=NAVY, region="GLOBAL"),
    dict(n=6, kicker="MIDDLE EAST · LEBANON", scene="un", badge="3,798",
         head="UN: Israel war crimes in Lebanon",
         body="188-page report: 60 villages, 23,000 homes razed; 3,798 counted dead.",
         src="OHCHR · AP", chip="OFFICIAL", chip_c=NAVY, region="MIDDLE EAST"),
    dict(n=7, kicker="SPACE · SCIENCE", scene="clipper", badge="3,228 KM",
         head="Clipper nails Earth slingshot",
         body="NASA confirms Thu 20:14 UTC pass at 3,228 km; craft healthy, 9 instruments calibrated. Jupiter 2030.",
         src="NASA · JPL", chip="OFFICIAL", chip_c=NAVY, region="SPACE"),
    dict(n=8, kicker="N. AMERICA · TECH", scene="senate", badge="UNDER OATH",
         head="Huang admits chips reached China",
         body="Senate Thu: 'computers are being smuggled with our chips in it.' Agrees to forensic exam of his devices.",
         src="WSJ · CNN", chip="CONFIRMED", chip_c=GREEN, region="N. AMERICA"),
    dict(n=9, kicker="EUROPE · SWITZERLAND — CHESS", scene="chess", badge="5–3",
         head="Sindarov holds Gukesh, leads 5–3",
         body="Game 8 drawn in 41 moves Thu; champion still winless. Sindarov needs 2.5 pts from 6 games.",
         src="Chess.com · PTI", chip="CONFIRMED", chip_c=GREEN, region="EUROPE"),
    dict(n=10, kicker="N. AMERICA · U.S. LAW", scene="court", badge="1961",
         head="Hasan faces firing squad Saturday",
         body="Supreme Court weighs emergency stay; Army set Sat 13:00 CT. First US military execution since 1961.",
         src="AP · Reuters", chip="CONFIRMED", chip_c=GREEN, region="N. AMERICA"),
    dict(n=11, kicker="N. AMERICA · BUSINESS", scene="buffett", badge="96",
         head="Buffett tributes: 'Oracle' dies at 96",
         body="Died Tue 1 Dec. His $1.2tn Berkshire trades on under Abel.",
         src="Berkshire · AP", chip="CONFIRMED", chip_c=GREEN, region="N. AMERICA"),
    dict(n=12, kicker="EUROPE · SPAIN", scene="spain", badge="184",
         head="Spain's right lines up 184 seats",
         body="PP 132 + Vox 52; 186 with UPN. PSOE 116; majority 176. Congress meets 23 Dec.",
         src="Interior · LSE", chip="CONFIRMED", chip_c=GREEN, region="EUROPE"),
    dict(n=13, kicker="MIDDLE EAST · GAZA", scene="gaza", badge="22,500",
         head="Storm floods 22,500 Gaza tents",
         body="Boy, 5, drowns; 5,000 families hit. Fri: camps declared disaster zones; MSF begs entry for tents.",
         src="Al Jazeera · Reuters", chip="REPORTED", chip_c=(150, 110, 40), region="MIDDLE EAST"),
]

RAIL = [
    ("Moscow: envoys summoned over 'fake' Macron–Burnham transcript — Reuters", "EUROPE"),
    ("Riyadh 01:59 AST: Houthi missile debris; 4 hurt — Reuters", "MIDDLE EAST"),
    ("Mandalay: bus slides into ravine, 24 dead — AP", "SE ASIA"),
    ("Gaza City: strike kills 2 MSF staff at clinic — MSF", "MIDDLE EAST"),
    ("Washington: Pentagon confirms China space-weapon test — AP", "N. AMERICA"),
    ("Hormuz: Brent tops $96; tanker hit near strait — UKMTO", "MIDDLE EAST"),
    ("Taybeh: no arrests Thu over church arsons; Pope condemns — AP", "MIDDLE EAST"),
    ("Washington: Epstein II bill awaits Trump; 10-day clock — AP", "N. AMERICA"),
    ("Detroit: Ford recalls 704,152 SUVs after 2 deaths — NHTSA", "N. AMERICA"),
    ("New York: GivingTuesday $4.4bn, 43m givers — AP", "N. AMERICA"),
    ("Cape Town: 122 bodies in funeral-home probe — SAPS", "AFRICA"),
    ("Port Moresby: PNG rejects Bougainville bid 81–25 — Reuters", "OCEANIA"),
    ("Jerusalem: Eisenkot bloc 48 of 61 needed; deadline 6 Dec — AP", "MIDDLE EAST"),
    ("Tel Aviv: Arrow-4 missile defence first flight test — Reuters", "MIDDLE EAST"),
    ("London: tributes to Michael Caine, died Tue at 93 — BBC", "EUROPE"),
    ("Spotify: Bad Bunny tops Wrapped 5th time, 19.5bn streams — AP", "GLOBAL"),
    ("Kinshasa: Ebola toll 6,025; vaccine trial starts — WHO", "AFRICA"),
    ("Oxford: 'slopaganda' named Word of the Year — OUP", "EUROPE"),
    ("Seoul: KOSPI rises 1.22%, fifth gain — Argus", "EAST ASIA"),
    ("Tokyo: yen at 160.6; intervention watch — Reuters", "EAST ASIA"),
    ("New York Thu: Dow slips 100, snapping 7-day win streak — Yahoo", "N. AMERICA"),
    ("Asunción: ex-first lady Leticia Ocampos charged — Reuters", "S. AMERICA"),
    ("Ankara: Syrian embassy reopens after 13 years — SANA", "MIDDLE EAST"),
    ("Bannu: bomb hits school rickshaws, 3 children dead — Reuters", "SOUTH ASIA"),
    ("Mumbai Thu: Sensex slips 263 pts ahead of RBI — Hindu", "SOUTH ASIA"),
    ("Sydney Thu: Hay 41.6°C, west 39.3°C; fire bans — BoM", "OCEANIA"),
    ("FRI · Mumbai: RBI hikes 50bp to 6%; Sensex −405→+429 — RBI", "SOUTH ASIA"),
    ("FRI · Washington: US sheds 6,000 jobs in Nov; jobless 4.0% — BLS", "N. AMERICA"),
    ("FRI · Geneva: Game 9 under way; Sindarov White — FIDE", "EUROPE"),
    ("FRI · Sydney: airport hits 41.1°C; total fire bans — BoM", "OCEANIA"),
]

STRIP = [
    ("33", "killed in Ukraine in 3 days"),
    ("177–65", "Delhi upper-house vote"),
    ("2.05°C", "November, first month over 2°"),
    ("224", "missing off Mauritania"),
    ("5–3", "Sindarov leads Gukesh"),
    ("3,228 KM", "Clipper Earth pass, confirmed"),
]

TIMELINE = [
    ("01:59 AST", "Riyadh missile"),
    ("08:27", "Kyiv mall hit"),
    ("09:16 UTC", "Delhi passes 177–65"),
    ("15:00 UTC", "Huang Senate hearing"),
    ("16:44 UTC", "Game 8 drawn"),
    ("20:14 UTC", "Clipper flyby"),
]

PINS = {1: (200, 46), 2: (262, 84), 3: (292, 60), 4: (150, 96), 5: (120, 40),
        6: (214, 66), 7: (330, 30), 8: (66, 58), 9: (182, 60), 10: (52, 44),
        11: (44, 66), 12: (164, 38), 13: (206, 84)}

TOTAL_STORIES = len(LEADS) + len(MIDS) + len(RAIL)
TOTAL_SCENES = len(LEADS) + len(MIDS)

SCENE_TIMES = {}


def card(d, c, x, y, w, scene_h, head_size, body_size, lead=False):
    text_h = 102 if lead else 94
    rect(d, (x, y, x + w, y + scene_h + text_h), LIGHT,
         outline=(205, 198, 182), width=1)
    t0 = time.perf_counter()
    SCENES[c["scene"]](d, x, y, w, scene_h)
    SCENE_TIMES[c["scene"]] = time.perf_counter() - t0
    badge(d, x + w - 6, y + 6, c["badge"], fsize=16 if lead else 13)
    ty = y + scene_h + 6
    txt(d, (x + 8, ty), f"{c['n']} · {c['kicker']}", font(SANS_B, 7), fill=RED)
    ty += 10.5
    hf = font(SERIF_BLACK, head_size)
    head_rows = wrap(d, c["head"], hf, w - 16)
    assert len(head_rows) <= 2, (c["n"], head_rows)
    for row in head_rows:
        txt(d, (x + 8, ty), row, hf)
        ty += head_size + 2.5
    bf = font(SANS, body_size)
    rows = wrap(d, c["body"], bf, w - 16)
    assert len(rows) <= 3, (c["n"], rows)
    for row in rows:
        txt(d, (x + 8, ty), row, bf, fill=(52, 52, 58))
        ty += body_size + 2.2
    by = y + scene_h + text_h - 14
    assert ty <= by - 2, (c["n"], ty, by)
    txt(d, (x + 8, by), f"SOURCE: {c['src']}", font(SANS_SB, 6.5), fill=GREY)
    chip(d, x + w - 6, by - 1, c["chip"], c["chip_c"])


def draw_map(d, x, y, w, h):
    rect(d, (x, y, x + w, y + h), (238, 233, 218), outline=(205, 198, 182), width=1)
    blobs = [(30, 40, 120, 95), (150, 30, 215, 80), (235, 45, 300, 95),
             (120, 95, 185, 150), (250, 105, 320, 155), (40, 110, 95, 150)]
    for (bx, by, bx2, by2) in blobs:
        ellipse(d, (x + bx, y + by, x + bx2, y + by2), SAND)
    for n, (px, py) in PINS.items():
        c = RED if n <= 3 else NAVY
        ellipse(d, (x + px - 8, y + py - 8, x + px + 8, y + py + 8), c)
        txt(d, (x + px, y + py - 5), str(n), font(SANS_B, 7.5),
            fill=(255, 255, 255), anchor="ma")


def main():
    t_start = time.perf_counter()
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 22
    # region accounting first: masthead numbers must match the data
    counts = {}
    for c in LEADS + MIDS:
        counts[c["region"]] = counts.get(c["region"], 0) + 1
    for _, r in RAIL:
        counts[r] = counts.get(r, 0) + 1
    order = ["EUROPE", "MIDDLE EAST", "N. AMERICA", "AFRICA", "EAST ASIA",
             "SOUTH ASIA", "SE ASIA", "OCEANIA", "S. AMERICA", "GLOBAL", "SPACE"]
    assert sum(counts.values()) == TOTAL_STORIES, counts
    assert len(counts) == 11, counts
    assert TOTAL_STORIES == 43 and TOTAL_SCENES == 13, (TOTAL_STORIES, TOTAL_SCENES)
    # masthead
    txt(d, (M, 10), "THE WORLD IN ONE DAY", font(SANS_B, 10), fill=NAVY)
    txt(d, (1024 - M, 10), f"{TOTAL_STORIES} STORIES · 11 REGIONS · THU 3 DEC 2026",
        font(SANS_B, 10), fill=NAVY, anchor="ra")
    txt(d, (M, 24), "Thursday 3 December 2026", font(SERIF_BLACK, 44))
    deck = ("Day 3 of strikes kills 5 in Kyiv · Delhi votes 177–65 · "
            "Sindarov holds Gukesh 5–3 · Clipper nails its slingshot")
    assert text_w(d, deck, font(SERIF_BOLD, 13.5)) <= 1024 - 2 * M, "deck too wide"
    txt(d, (M, 76), deck, font(SERIF_BOLD, 13.5), fill=(52, 52, 58))
    line(d, [(M, 98), (1024 - M, 98)], fill=INK, width=2.5)
    # number strip
    rect(d, (M, 104, 1024 - M, 140), NAVY)
    colw = (1024 - 2 * M) / 6
    for i, (big, small) in enumerate(STRIP):
        cx = M + colw * i + colw / 2
        txt(d, (cx, 108), big, font(SERIF_BLACK, 17), fill=(255, 255, 255), anchor="ma")
        txt(d, (cx, 128), small, font(SANS, 7), fill=(200, 208, 225), anchor="ma")
    # region pills
    px = M
    for r in order:
        label = f"{r} {counts[r]}"
        f = font(SANS_B, 7.5)
        wdt = text_w(d, label, f) + 12
        rect(d, (px, 146, px + wdt, 160), LIGHT, outline=(205, 198, 182), width=1)
        txt(d, (px + wdt / 2, 149), label, f, fill=NAVY, anchor="ma")
        px += wdt + 5
    assert px - 5 <= 1024 - M, px
    # timeline
    ty = 166
    txt(d, (M, ty), "THURSDAY, AS IT HAPPENED (UTC)", font(SANS_B, 7.5), fill=RED)
    line(d, [(M, ty + 16), (1024 - M, ty + 16)], fill=(180, 172, 155), width=1.5)
    for i, (t, lab) in enumerate(TIMELINE):
        cx = M + (1024 - 2 * M) * (i + 0.5) / len(TIMELINE)
        ellipse(d, (cx - 3, ty + 13, cx + 3, ty + 19), RED)
        txt(d, (cx, ty + 21), t, font(SANS_B, 7), fill=NAVY, anchor="ma")
        txt(d, (cx, ty + 30), lab, font(SANS, 7), fill=(52, 52, 58), anchor="ma")
    # leads
    ly = 206
    lw = (1024 - 2 * M - 16) / 3
    for i, c in enumerate(LEADS):
        card(d, c, M + i * (lw + 8), ly, lw, 92, 17, 9, lead=True)
    # mids 5x2
    my = ly + 92 + 102 + 10
    mw = (1024 - 2 * M - 32) / 5
    for i, c in enumerate(MIDS):
        r, col = divmod(i, 5)
        card(d, c, M + col * (mw + 8), my + r * (58 + 94 + 8), mw, 58, 12.5, 8)
    # map + rail
    by = my + 2 * (58 + 94 + 8) + 6
    txt(d, (M, by), "WHERE IT HAPPENED — PINS 1–13", font(SANS_B, 8), fill=NAVY)
    draw_map(d, M, by + 13, 360, 168)
    txt(d, (M, by + 185), "Red = leads 1–3. Pin 7 = Clipper, 20:14 UTC.",
        font(SANS, 7.5), fill=GREY)
    rx = M + 376
    txt(d, (rx, by), f"AND ALSO — STORIES 14–{TOTAL_STORIES}", font(SANS_B, 8), fill=NAVY)
    rf = font(SANS, 7.5)
    colw2 = (1024 - M - rx - 10) / 2
    rows_per_col = (len(RAIL) + 1) // 2
    spacing = 12.6
    assert by + 13 + (rows_per_col - 1) * spacing + 9 <= by + 200, "rail overflows"
    for i, (s, _) in enumerate(RAIL):
        col, row = divmod(i, rows_per_col)
        xx = rx + col * (colw2 + 10)
        yy = by + 13 + row * spacing
        line_text = f"{14 + i} {s}"
        assert text_w(d, line_text, rf) <= colw2, (14 + i, line_text)
        txt(d, (xx, yy), line_text, rf, fill=(40, 40, 46))
    # date check + footer
    fy = by + 200
    rect(d, (M, fy, 1024 - M, fy + 34), (250, 246, 238), outline=(205, 198, 182), width=1)
    txt(d, (M + 8, fy + 5), "DATE CHECK — NOT 3 DECEMBER NEWS:", font(SANS_B, 8), fill=RED)
    txt(d, (M + 8, fy + 17),
        "Buffett & Caine died Tue 1 Dec (Thu: tributes) · Boat capsized 1 Dec · Church arsons 1 Dec (Thu: no arrests) · UN report out 1 Dec · Hasan execution Sat 5 Dec · FRI = Friday outcomes.",
        font(SANS, 7.5), fill=(52, 52, 58))
    txt(d, (M, fy + 40),
        "Every story happened or was first reported Thu 3 Dec 2026 unless date-noted. Outcomes in: Delhi result, Game 8 draw, Huang admission, Clipper confirmed.",
        font(SANS, 7.5), fill=GREY)
    txt(d, (M, fy + 52),
        "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ outlets · REPORTED = one outlet. Scenes are original flat drawings, not photographs.",
        font(SANS, 7.5), fill=GREY)
    txt(d, (M, fy + 64), f"{TOTAL_STORIES} stories · 11 regions · {TOTAL_SCENES} drawn scenes. Sources named on every story.",
        font(SANS_B, 8), fill=NAVY)
    # ship: real PNG bytes in entry.png (extension and content agree)
    out = img.resize((1024, 1024), Image.LANCZOS)
    buf = io.BytesIO()
    out.save(buf, format="PNG", optimize=True)
    data = buf.getvalue()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not PNG data"
    assert len(data) <= 1024 * 1024, len(data)
    with open(os.path.join(HERE, "entry.png"), "wb") as fh:
        fh.write(data)
    total = time.perf_counter() - t_start
    slowest = max(SCENE_TIMES.items(), key=lambda kv: kv[1])
    print(f"entry.png {len(data)} bytes")
    print(f"render total {total:.3f}s; slowest scene {slowest[0]} {slowest[1]*1000:.1f}ms")


if __name__ == "__main__":
    main()

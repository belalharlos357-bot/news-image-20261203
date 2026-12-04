#!/usr/bin/env python3
"""news-image-20261203 v10 renderer.

Draws Thursday 3 December 2026 as one 1024x1024 broadsheet image:
43 stories, 11 regions, 13 drawn scenes. Written fresh for v10;
v9 supplied facts and geometry targets only.

v10 changes vs v9: chess Game 9 upgraded from "under way" to the
landed result (41-move draw, Sindarov 5.5-3.5 Gukesh, dual-sourced),
Hasan/Epstein rail lines refreshed to their Friday status, and a
clearly marked US_CLOSE_SLOT reserved for the Friday US close
(21:00Z) so the top level can fill it at 05:00 CST and re-render.
Nothing intraday is printed as a close.
"""
import hashlib
import os
import struct
import time

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
OUT = os.path.join(HERE, "entry.png")

# --- Friday US close slot -------------------------------------------------
# Top level fills these three strings after the 21:00Z close, then
# re-runs this file, re-pins the sha256 in main.ts and re-verifies.
# Until then the slot renders as an explicit placeholder, never as a
# fabricated close.
US_CLOSE_SLOT = "[US_CLOSE_SLOT]"
US_CLOSE_LINE = (
    "FRI US CLOSE " + US_CLOSE_SLOT + ": fills 21:00Z - slot held, no intraday print"
)

# --- palette / type -------------------------------------------------------
PAPER = (247, 243, 234)
INK = (24, 24, 38)
NAVY = (27, 42, 82)
RED = (178, 34, 34)
GOLD = (176, 124, 32)
TEAL = (18, 110, 110)
GREY = (96, 96, 108)
RULE = (196, 188, 172)
CARD = (255, 253, 247)
SCENE_BG = (232, 228, 216)

S = 2  # supersample factor; final image is 1024x1024


def F(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), size * S)


SERIF_BLACK = "NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "NotoSerifDisplay-Bold.ttf"
SANS = "NotoSans-Regular.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_SB = "NotoSans-SemiBold.ttf"
COND_B = "NotoSans-CondensedBold.ttf"
COND_K = "NotoSans-CondensedBlack.ttf"


# --- story data -----------------------------------------------------------
# Panel: (region, head, badge, body, source, scene)
PANELS = [
    ("EUROPE", "KYIV, DAY 3: MALL HIT AT 08:27", "33",
     "Oasis mall: 4 dead, 12 hurt; 1 more killed across Kyiv, 36 wounded "
     "citywide. 33 civilians dead in 3 days; Wed toll 24. UN: fiercest "
     "raids on Kyiv since 2022.",
     "AP / Ukrinform / UN", "kyiv"),
    ("SOUTH ASIA", "DELHI VOTES 177-65", "177-65",
     "Rajya Sabha passes delimitation Thu: ceiling 550 to 850, 33% women's "
     "seats from 2029. Needs 14 of 28 state assemblies, then presidential "
     "assent. Opposition: 'manufactured majority'.",
     "PTI / The Wire", "delhi"),
    ("EAST ASIA", "KIM ENDS BEIJING VISIT", "44 YRS",
     "First North Korean state visit since 1982. Thu: Tianjin dairy plant "
     "and port tour, seen off by Wang Huning. Xi-Kim hail 'new important "
     "consensuses'.",
     "KCNA / Reuters", "kim"),
    ("GLOBAL", "NOVEMBER BREAKS 2C", "2.05C",
     "First month above 2C vs 1850-1900 (ERA5). Nov 28 peaked 2.30C - "
     "a distant threshold crossed in one month.",
     "Copernicus / AFP", "climate"),
    ("AFRICA", "224 MISSING OFF MAURITANIA", "224",
     "395 aboard; boat ran dry 6 days out. 118 bodies recovered, 176 "
     "ashore; IOM verifies 100+ dead.",
     "IOM / BBC", "boat"),
    ("MIDDLE EAST", "UN: 3,798 COUNTED DEAD", "3,798",
     "OHCHR counts 3,798 dead; 60 villages hit, 23,000 homes damaged - "
     "a war's cost, village by village.",
     "OHCHR / AP", "lebanon"),
    ("SPACE", "CLIPPER NAILS SLINGSHOT", "3,228 KM",
     "NASA confirms Thu 20:14 UTC flyby at 3,228 km; craft healthy, 9 "
     "instruments calibrated. Jupiter Apr 2030.",
     "NASA / JPL", "clipper"),
    ("NORTH AMERICA", "HUANG, UNDER OATH", "3+ HRS",
     "'Computers are being smuggled with our chips in it' - sworn "
     "Senate testimony; agrees to forensic exam.",
     "WSJ / CNN", "chip"),
    ("SPORT", "GAME 9: GUKESH ESCAPES", "5.5-3.5",
     "41-move draw: engines had Sindarov winning; his errors let "
     "Gukesh escape. Needs 2 wins in 5. G10 Sun.",
     "PTI / Chess.com", "chess"),
    ("NORTH AMERICA", "SAT 13:00 CT: FIRING SQUAD", "1961",
     "10th Circuit cleared Wed; Army set Sat 5 Dec. SCOTUS stay "
     "pending Fri noon. First since 1961.",
     "AP / USA Today", "court"),
    ("MIDDLE EAST", "22,500 TENTS DAMAGED", "22,500",
     "22,500 tents, 67 sites, 5,000 families flooded Thu. Boy, 5, "
     "drowned Wed. MSF: shortage is permission.",
     "Gaza Media Office / MSF", "tents"),
    ("EUROPE", "SPAIN: RIGHT 184 SEATS", "184",
     "PP 132 + Vox 52 = 184 (186 with UPN); PSOE 116; majority 176. "
     "Congress convenes 23 Dec.",
     "Interior count / CGTN", "spain"),
    ("OCEANIA", "SYDNEY SWELTERS 41.6C", "41.6C",
     "Hay 41.6C, Western Sydney 39.3C Thu under total fire bans; "
     "heatwave rolls into Friday.",
     "BoM / Reuters", "heat"),
]

# Rail: (region, line). FRI = Friday follow-up, never a Thursday claim.
RAIL = [
    ("MIDDLE EAST", "RIYADH 01:59 AST: Houthi missile destroyed, 4 hurt - Reuters"),
    ("EUROPE", "MOSCOW: envoys summoned over 'transcript'; Paris: forgery - Reuters"),
    ("MIDDLE EAST", "TAYBEH: church torched; Pope: 'racist'; no arrests by Thu - AP"),
    ("NORTH AMERICA", "EPSTEIN II: 419-4 + unanimous Senate; Trump Fri: 'not sent yet'"),
    ("SOUTH ASIA", "SENSEX Thu close -263 to 83,367 (Wed -852 fixed) - PTI"),
    ("NORTH AMERICA", "DOW Thu 51,157, -100 (-0.20%), ends 7-day streak - Yahoo"),
    ("EUROPE", "ESTONIA: Russia road crossings shut 6+ months - AP/ERR"),
    ("NORTH AMERICA", "CALIFORNIA: 10.11in rain; man, 72, presumed dead - AP/NWS"),
    ("NORTH AMERICA", "PENTAGON: China space-weapon programme advances - officials"),
    ("EUROPE", "BERLIN: 6.7bn-euro space-defence package - Reuters"),
    ("NORTH AMERICA", "FORD recalls 704,152 SUVs after 2 deaths - NHTSA"),
    ("NORTH AMERICA", "GIVINGTUESDAY: $4.4bn from 43m people - AP"),
    ("SOUTH ASIA", "BANNU: bomb kills 3 children, wounds 10 - Reuters"),
    ("AFRICA", "DR CONGO Ebola: 6,025 dead / 12,254 cases; trial begins - WHO"),
    ("AFRICA", "CAPE TOWN: 122 bodies in funeral-fraud probe - SAPS"),
    ("MIDDLE EAST", "ANKARA: Syrian embassy reopens after ~15 years - SANA"),
    ("SOUTH AMERICA", "PARAGUAY: ex-first lady Ocampos charged - Reuters"),
    ("SOUTH AMERICA", "CHILE fines 14 runners 50m pesos, Tarapaca Giant - Reuters"),
    ("AFRICA", "GAMBIA: Barrow vows term limits if re-elected Sat - Reuters"),
    ("EUROPE", "OXFORD WORD OF 2026: 'slopaganda' - OUP"),
    ("NORTH AMERICA", "BUFFETT tributes Dec 2-3 after retirement news - WSJ"),
    ("MIDDLE EAST", "WASHINGTON clears Syria for US military aid - AP"),
    ("SPORT", "FRI GENEVA: Game 10 Sun 6 Dec, Gukesh White - FIDE"),
    ("SOUTH ASIA", "FRI RBI +50bp to 6.00% (5-1); Sensex -405 to +429 - RBI"),
    ("NORTH AMERICA", "FRI US JOBS: Nov -6,000 (exp +85-90k); jobless 4.0% - BLS"),
    ("OCEANIA", "FRI SYDNEY: airport 41.1C; total fire bans - BoM"),
    ("MIDDLE EAST", "FRI GAZA: camps declared disaster zones - emergency cttee"),
    ("EAST ASIA", "FRI KIM: train crosses home at dawn - KCNA/Reuters"),
    ("NORTH AMERICA", "FRI FALLOUT: Gensler: Huang 'bombed' hearing - CNA"),
    ("NORTH AMERICA", US_CLOSE_LINE),
]

REGIONS = [
    "EUROPE", "SOUTH ASIA", "EAST ASIA", "MIDDLE EAST", "AFRICA",
    "NORTH AMERICA", "SOUTH AMERICA", "OCEANIA", "SPACE", "GLOBAL",
    "SPORT",
]

NUMBERS = [
    ("33", "DEAD IN 3 DAYS"),
    ("177-65", "DELHI VOTE"),
    ("2.05C", "NOVEMBER"),
    ("224", "MISSING AT SEA"),
    ("5.5-3.5", "CHESS, GAME 9"),
    ("3,228 KM", "CLIPPER FLYBY"),
]

TIMELINE = [
    ("08:27", "Kyiv mall hit"),
    ("09:16Z", "Delhi vote"),
    ("14:00Z", "Game 8 drawn"),
    ("15:00Z", "Huang testifies"),
    ("20:14Z", "Clipper pass"),
    ("FRI", "G9 drawn 41"),
]


def region_counts():
    counts = {r: 0 for r in REGIONS}
    for region, *_ in PANELS:
        counts[region] += 1
    for region, _line in RAIL:
        counts[region] += 1
    return counts


def wrap(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# --- scenes (flat drawn icons, one per panel) -----------------------------
def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y + h * 0.45, x + w * 0.62, y + h], fill=(120, 110, 96))
    d.polygon([(x, y + h * 0.45), (x + w * 0.31, y + h * 0.28),
               (x + w * 0.62, y + h * 0.45)], fill=(90, 82, 70))
    for i in range(3):
        d.rectangle([x + w * (0.08 + i * 0.18), y + h * 0.58,
                     x + w * (0.19 + i * 0.18), y + h * 0.78],
                    fill=(240, 200, 90))
    d.line([x + w * 0.95, y + h * 0.08, x + w * 0.45, y + h * 0.4],
           fill=RED, width=3 * S)
    d.ellipse([x + w * 0.9, y + h * 0.02, x + w * 0.99, y + h * 0.14],
              fill=INK)
    for i in range(3):
        d.ellipse([x + w * (0.3 + i * 0.08), y + h * (0.12 - i * 0.03),
                   x + w * (0.42 + i * 0.08), y + h * (0.3 - i * 0.03)],
                  fill=(150, 148, 145))


def scene_delhi(d, x, y, w, h):
    d.arc([x + w * 0.3, y + h * 0.05, x + w * 0.7, y + h * 0.55],
          180, 360, fill=NAVY, width=4 * S)
    d.rectangle([x + w * 0.25, y + h * 0.32, x + w * 0.75, y + h * 0.42],
                fill=NAVY)
    for i in range(5):
        d.rectangle([x + w * (0.28 + i * 0.1), y + h * 0.42,
                     x + w * (0.33 + i * 0.1), y + h * 0.85], fill=NAVY)
    d.rectangle([x + w * 0.2, y + h * 0.85, x + w * 0.8, y + h * 0.92],
                fill=NAVY)
    d.rectangle([x + w * 0.78, y + h * 0.45, x + w * 0.95, y + h * 0.85],
                outline=RED, width=3 * S)
    d.line([x + w * 0.82, y + h * 0.6, x + w * 0.87, y + h * 0.72],
           fill=RED, width=3 * S)
    d.line([x + w * 0.87, y + h * 0.72, x + w * 0.93, y + h * 0.52],
           fill=RED, width=3 * S)


def scene_kim(d, x, y, w, h):
    d.line([x, y + h * 0.85, x + w, y + h * 0.85], fill=INK, width=3 * S)
    for i in range(6):
        d.line([x + w * (0.05 + i * 0.16), y + h * 0.82,
                x + w * (0.11 + i * 0.16), y + h * 0.9], fill=INK, width=2 * S)
    d.rectangle([x + w * 0.15, y + h * 0.45, x + w * 0.8, y + h * 0.78],
                fill=(52, 84, 52))
    d.rectangle([x + w * 0.8, y + h * 0.55, x + w * 0.92, y + h * 0.78],
                fill=(40, 66, 40))
    for i in range(4):
        d.rectangle([x + w * (0.22 + i * 0.14), y + h * 0.55,
                     x + w * (0.3 + i * 0.14), y + h * 0.68],
                    fill=(245, 220, 130))
    d.line([x + w * 0.3, y + h * 0.45, x + w * 0.3, y + h * 0.15],
           fill=INK, width=2 * S)
    d.polygon([(x + w * 0.3, y + h * 0.15), (x + w * 0.48, y + h * 0.2),
               (x + w * 0.3, y + h * 0.26)], fill=RED)


def scene_climate(d, x, y, w, h):
    d.rectangle([x + w * 0.42, y + h * 0.08, x + w * 0.58, y + h * 0.7],
                outline=INK, width=3 * S)
    d.rectangle([x + w * 0.46, y + h * 0.2, x + w * 0.54, y + h * 0.7],
                fill=RED)
    d.ellipse([x + w * 0.36, y + h * 0.62, x + w * 0.64, y + h * 0.95],
              fill=RED, outline=INK, width=3 * S)
    d.line([x + w * 0.2, y + h * 0.3, x + w * 0.8, y + h * 0.3],
           fill=GOLD, width=3 * S)
    for i in range(4):
        d.line([x + w * 0.58, y + h * (0.15 + i * 0.13),
                x + w * 0.66, y + h * (0.15 + i * 0.13)], fill=INK, width=2 * S)


def scene_boat(d, x, y, w, h):
    for row in range(2):
        pts = []
        for i in range(13):
            pts.append((x + w * i / 12,
                        y + h * (0.72 + row * 0.13)
                        + (6 if i % 2 else -6) * S))
        d.line(pts, fill=TEAL, width=3 * S)
    d.polygon([(x + w * 0.2, y + h * 0.55), (x + w * 0.8, y + h * 0.55),
               (x + w * 0.68, y + h * 0.72), (x + w * 0.32, y + h * 0.72)],
              fill=(96, 64, 40))
    d.line([x + w * 0.5, y + h * 0.55, x + w * 0.5, y + h * 0.18],
           fill=INK, width=3 * S)
    d.polygon([(x + w * 0.5, y + h * 0.18), (x + w * 0.5, y + h * 0.5),
               (x + w * 0.68, y + h * 0.5)], fill=(240, 236, 224),
              outline=INK, width=2 * S)


def scene_lebanon(d, x, y, w, h):
    for i, (bx, bw, bh) in enumerate([(0.05, 0.24, 0.55), (0.35, 0.26, 0.75),
                                      (0.67, 0.26, 0.45)]):
        d.rectangle([x + w * bx, y + h * (1 - bh), x + w * (bx + bw),
                     y + h * 0.95], fill=(150, 128, 100))
        d.polygon([(x + w * bx, y + h * (1 - bh)),
                   (x + w * (bx + bw / 2), y + h * (0.88 - bh)),
                   (x + w * (bx + bw), y + h * (1 - bh))],
                  fill=(110, 84, 60))
        d.rectangle([x + w * (bx + bw * 0.35), y + h * (1 - bh * 0.55),
                     x + w * (bx + bw * 0.65), y + h * 0.95], fill=INK)
    d.line([x + w * 0.4, y + h * 0.3, x + w * 0.52, y + h * 0.55],
           fill=RED, width=3 * S)


def scene_clipper(d, x, y, w, h):
    d.arc([x - w * 0.2, y + h * 0.35, x + w * 0.7, y + h * 1.5],
          200, 330, fill=TEAL, width=5 * S)
    d.rectangle([x + w * 0.55, y + h * 0.3, x + w * 0.72, y + h * 0.48],
                 fill=GOLD, outline=INK, width=2 * S)
    d.rectangle([x + w * 0.72, y + h * 0.34, x + w * 0.95, y + h * 0.44],
                 fill=NAVY)
    d.line([x + w * 0.6, y + h * 0.48, x + w * 0.6, y + h * 0.62],
           fill=INK, width=2 * S)
    d.line([x + w * 0.5, y + h * 0.15, x + w * 0.62, y + h * 0.28],
           fill=(30, 140, 60), width=4 * S)
    d.line([x + w * 0.62, y + h * 0.28, x + w * 0.85, y + h * 0.05],
           fill=(30, 140, 60), width=4 * S)


def scene_chip(d, x, y, w, h):
    d.rectangle([x + w * 0.3, y + h * 0.25, x + w * 0.7, y + h * 0.75],
                 fill=NAVY, outline=INK, width=3 * S)
    d.rectangle([x + w * 0.42, y + h * 0.38, x + w * 0.58, y + h * 0.62],
                 fill=GOLD)
    for i in range(4):
        d.line([x + w * (0.34 + i * 0.1), y + h * 0.25,
                x + w * (0.34 + i * 0.1), y + h * 0.12], fill=INK, width=2 * S)
        d.line([x + w * (0.34 + i * 0.1), y + h * 0.75,
                x + w * (0.34 + i * 0.1), y + h * 0.88], fill=INK, width=2 * S)
    d.line([x + w * 0.78, y + h * 0.2, x + w * 0.9, y + h * 0.35],
           fill=RED, width=4 * S)
    d.rectangle([x + w * 0.74, y + h * 0.1, x + w * 0.94, y + h * 0.2],
                 fill=(96, 64, 40))


def scene_chess(d, x, y, w, h):
    bx, by, bs = x + w * 0.08, y + h * 0.08, min(w * 0.55, h * 0.84)
    cell = bs / 4
    for r in range(4):
        for c in range(4):
            fill = (240, 236, 224) if (r + c) % 2 == 0 else (110, 96, 78)
            d.rectangle([bx + c * cell, by + r * cell,
                         bx + (c + 1) * cell, by + (r + 1) * cell], fill=fill)
    d.rectangle([bx, by, bx + bs, by + bs], outline=INK, width=3 * S)
    # king (white) and queen (dark) glyphs as simple crowns
    kx, ky = bx + cell * 0.5, by + cell * 3.5
    d.ellipse([kx - cell * 0.22, ky - cell * 0.22, kx + cell * 0.22,
               ky + cell * 0.22], fill=(255, 255, 255), outline=INK, width=2 * S)
    qx, qy = bx + cell * 2.5, by + cell * 0.5
    d.ellipse([qx - cell * 0.22, qy - cell * 0.22, qx + cell * 0.22,
               qy + cell * 0.22], fill=INK)
    # score pips: 5.5 vs 3.5 -> 11 half-pips vs 7 (kept below badge zone)
    for i in range(11):
        d.ellipse([x + w * 0.68, y + h * (0.34 + i * 0.055),
                   x + w * 0.76, y + h * (0.34 + i * 0.055) + 7 * S],
                  fill=(30, 140, 60))
    for i in range(7):
        d.ellipse([x + w * 0.83, y + h * (0.34 + i * 0.055),
                   x + w * 0.91, y + h * (0.34 + i * 0.055) + 7 * S],
                  fill=RED)


def scene_court(d, x, y, w, h):
    d.line([x + w * 0.5, y + h * 0.1, x + w * 0.5, y + h * 0.8],
           fill=INK, width=3 * S)
    d.line([x + w * 0.2, y + h * 0.22, x + w * 0.8, y + h * 0.22],
           fill=INK, width=3 * S)
    for cx in (0.2, 0.8):
        d.line([x + w * cx, y + h * 0.22, x + w * (cx - 0.08), y + h * 0.45],
               fill=INK, width=2 * S)
        d.line([x + w * cx, y + h * 0.22, x + w * (cx + 0.08), y + h * 0.45],
               fill=INK, width=2 * S)
        d.arc([x + w * (cx - 0.1), y + h * 0.38, x + w * (cx + 0.1),
               y + h * 0.55], 0, 180, fill=GOLD, width=4 * S)
    d.rectangle([x + w * 0.38, y + h * 0.8, x + w * 0.62, y + h * 0.88],
                 fill=INK)


def scene_tents(d, x, y, w, h):
    for i, tx in enumerate([0.05, 0.38, 0.7]):
        d.polygon([(x + w * tx, y + h * 0.85), (x + w * (tx + 0.14),
                   y + h * 0.45), (x + w * (tx + 0.28), y + h * 0.85)],
                  fill=(210, 204, 188), outline=INK, width=2 * S)
    for i in range(6):
        rx = x + w * (0.08 + i * 0.16)
        d.line([rx, y + h * 0.08, rx - 6 * S, y + h * 0.3],
               fill=TEAL, width=2 * S)
    pts = [(x + w * i / 12, y + h * 0.9 + (4 if i % 2 else -4) * S)
           for i in range(13)]
    d.line(pts, fill=TEAL, width=3 * S)


def scene_spain(d, x, y, w, h):
    cx, cy, r = x + w * 0.5, y + h * 0.95, h * 0.85
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180, 180 + 184 / 350 * 180,
               fill=NAVY)
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 180 + 184 / 350 * 180, 360,
               fill=RED)
    d.pieslice([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55],
               180, 360, fill=SCENE_BG)


def scene_heat(d, x, y, w, h):
    d.ellipse([x + w * 0.3, y + h * 0.08, x + w * 0.62, y + h * 0.45],
              fill=(232, 140, 30))
    for ang in range(0, 360, 45):
        import math
        x1 = x + w * 0.46 + math.cos(math.radians(ang)) * w * 0.2
        y1 = y + h * 0.26 + math.sin(math.radians(ang)) * h * 0.24
        x2 = x + w * 0.46 + math.cos(math.radians(ang)) * w * 0.27
        y2 = y + h * 0.26 + math.sin(math.radians(ang)) * h * 0.32
        d.line([x1, y1, x2, y2], fill=(232, 140, 30), width=3 * S)
    d.polygon([(x + w * 0.55, y + h * 0.95), (x + w * 0.72, y + h * 0.55),
               (x + w * 0.82, y + h * 0.78), (x + w * 0.9, y + h * 0.95)],
              fill=RED)


SCENES = {
    "kyiv": scene_kyiv, "delhi": scene_delhi, "kim": scene_kim,
    "climate": scene_climate, "boat": scene_boat, "lebanon": scene_lebanon,
    "clipper": scene_clipper, "chip": scene_chip, "chess": scene_chess,
    "court": scene_court, "tents": scene_tents, "spain": scene_spain,
    "heat": scene_heat,
}


# --- layout ---------------------------------------------------------------
def draw_card(d, x, y, w, h, panel, lead):
    region, head, badge, body, source, scene = panel
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2 * S)
    scene_h = 86 * S if lead else 48 * S
    d.rectangle([x + 4 * S, y + 4 * S, x + w - 4 * S, y + 4 * S + scene_h],
                fill=SCENE_BG)
    SCENES[scene](d, x + 10 * S, y + 8 * S, w - 20 * S, scene_h - 8 * S)
    # badge
    bf = F(COND_K, 17 if lead else 14)
    bw = d.textlength(badge, font=bf) + 14 * S
    d.rectangle([x + w - bw - 6 * S, y + 6 * S, x + w - 6 * S,
                 y + 6 * S + 24 * S], fill=RED)
    d.text((x + w - bw / 2 - 6 * S, y + 18 * S), badge, font=bf,
           fill=(255, 255, 255), anchor="mm")
    # region tag (drawn last, on a solid chip so scene art never covers it)
    rf = F(COND_B, 9)
    tw = d.textlength(region, font=rf)
    d.rectangle([x + 6 * S, y + 6 * S, x + 14 * S + tw, y + 22 * S],
                fill=PAPER, outline=RULE, width=1 * S)
    d.text((x + 10 * S, y + 9 * S), region, font=rf, fill=NAVY)
    ty = y + 8 * S + scene_h
    hf = F(SERIF_BOLD, 15 if lead else 12)
    head_lines = wrap(d, head, hf, w - 16 * S)
    assert len(head_lines) <= 2, f"head overflow: {head}"
    for ln in head_lines:
        d.text((x + 8 * S, ty), ln, font=hf, fill=INK)
        ty += 18 * S if lead else 15 * S
    ty += 2 * S
    bf2 = F(SANS, 11 if lead else 10)
    body_lines = wrap(d, body, bf2, w - 16 * S)
    max_body = 4 if lead else 4
    assert len(body_lines) <= max_body, f"body overflow: {head} {len(body_lines)}"
    for ln in body_lines:
        d.text((x + 8 * S, ty), ln, font=bf2, fill=(40, 40, 52))
        ty += 13.5 * S if lead else 12 * S
    src_y = y + h - 16 * S
    assert ty <= src_y, f"body/source collision: {head}"
    d.text((x + 8 * S, src_y), source, font=F(SANS_SB, 8), fill=GREY)


def render():
    t0 = time.time()
    counts = region_counts()
    assert sum(counts.values()) == 43, counts
    assert len(counts) == 11
    assert len(PANELS) == 13, "13 drawn scenes"
    assert len(RAIL) == 30
    assert len(PANELS) + len(RAIL) == 43

    img = Image.new("RGB", (1024 * S, 1024 * S), PAPER)
    d = ImageDraw.Draw(img)
    W = 1024 * S

    # masthead
    d.rectangle([0, 0, W, 8 * S], fill=RED)
    d.text((16 * S, 14 * S), "THURSDAY 3 DECEMBER 2026",
           font=F(SERIF_BLACK, 33), fill=INK)
    d.text((1008 * S, 16 * S), "43 STORIES / 11 REGIONS / 13 SCENES",
           font=F(COND_K, 13), fill=RED, anchor="ra")
    d.text((1008 * S, 38 * S), "THE WORLD IN ONE IMAGE",
           font=F(COND_B, 11), fill=NAVY, anchor="ra")
    d.text((16 * S, 56 * S),
           "Kyiv's third day - Delhi votes 177-65 - Sindarov holds 5.5-3.5 - November breaks 2C",
           font=F(SANS_SB, 13), fill=NAVY)
    d.text((16 * S, 76 * S),
           "DATE CHECK: Thursday 3 Dec 2026 verified. Friday follow-ups are marked FRI in the rail.",
           font=F(SANS, 10), fill=GREY)
    d.line([16 * S, 94 * S, 1008 * S, 94 * S], fill=INK, width=2 * S)

    # number strip
    y = 100 * S
    cell_w = (1008 - 16) * S / 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 16 * S + i * cell_w
        d.rectangle([cx + 2 * S, y, cx + cell_w - 2 * S, y + 34 * S],
                    fill=NAVY if i % 2 == 0 else RED)
        d.text((cx + cell_w / 2, y + 12 * S), num, font=F(COND_K, 15),
               fill=(255, 255, 255), anchor="mm")
        d.text((cx + cell_w / 2, y + 27 * S), label, font=F(COND_B, 8),
               fill=(255, 255, 255), anchor="mm")

    # region pills
    y = 142 * S
    x = 16 * S
    pf = F(COND_B, 9)
    for r in REGIONS:
        label = f"{r} {counts[r]}"
        pw = d.textlength(label, font=pf) + 12 * S
        assert x + pw <= 1008 * S, f"pill overflow at {r}"
        d.rounded_rectangle([x, y, x + pw, y + 16 * S], radius=8 * S,
                            outline=NAVY, width=1 * S)
        d.text((x + pw / 2, y + 8 * S), label, font=pf, fill=NAVY,
               anchor="mm")
        x += pw + 5 * S

    # leads
    y = 166 * S
    lead_w = (992 - 16) * S / 3
    for i in range(3):
        draw_card(d, 16 * S + i * (lead_w + 8 * S), y, lead_w, 192 * S,
                  PANELS[i], lead=True)

    # mids: 5 x 2
    y = 366 * S
    mid_w = (992 - 32) * S / 5
    for i in range(10):
        col, row = i % 5, i // 5
        draw_card(d, 16 * S + col * (mid_w + 8 * S), y + row * 158 * S,
                  mid_w, 150 * S, PANELS[3 + i], lead=False)

    # timeline
    y = 690 * S
    d.rectangle([16 * S, y, 1008 * S, y + 30 * S], fill=(238, 232, 216),
                outline=RULE, width=1 * S)
    d.text((22 * S, y + 5 * S), "THURSDAY, AS IT HAPPENED (UTC)",
           font=F(COND_K, 10), fill=RED)
    tx = 300 * S
    for beat, label in TIMELINE:
        d.ellipse([tx, y + 12 * S, tx + 6 * S, y + 18 * S], fill=RED)
        d.text((tx + 9 * S, y + 6 * S), beat, font=F(COND_B, 9), fill=INK)
        d.text((tx + 9 * S, y + 17 * S), label, font=F(SANS, 8), fill=GREY)
        tx += 118 * S

    # rail
    y = 726 * S
    d.text((16 * S, y), "MORE OF THURSDAY - 30 BRIEFS (FRI = FRIDAY FOLLOW-UPS)",
           font=F(COND_K, 12), fill=NAVY)
    y += 18 * S
    col_w = 488 * S
    rf = F(SANS, 10)
    for i, (_region, line) in enumerate(RAIL):
        col, row = i // 15, i % 15
        rx = 16 * S + col * (col_w + 16 * S)
        ry = y + row * 15 * S
        text = f"{i + 14}. {line}"
        assert d.textlength(text, font=rf) <= col_w, f"rail overflow #{i + 14}"
        if US_CLOSE_SLOT in line:
            d.rectangle([rx - 3 * S, ry - 2 * S, rx + col_w, ry + 13 * S],
                        outline=RED, width=1 * S)
        d.text((rx, ry), text, font=rf, fill=(34, 34, 46))

    # footer
    y = 990 * S
    d.line([16 * S, y, 1008 * S, y], fill=INK, width=2 * S)
    d.text((16 * S, y + 5 * S),
           "Sources on every card. Game 9 result dual-sourced (PTI + Chess.com). US Fri close fills the marked slot at 21:00Z; no intraday print is shown as a close.",
           font=F(SANS, 9), fill=GREY)
    d.text((16 * S, y + 19 * S),
           "news-image-20261203 - Thursday 3 December 2026 - rendered programmatically, all figures in code.",
           font=F(SANS, 9), fill=GREY)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, format="PNG", optimize=True)

    data = open(OUT, "rb").read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    w_px, h_px = struct.unpack(">II", data[16:24])
    assert (w_px, h_px) == (1024, 1024), (w_px, h_px)
    assert len(data) <= 1024 * 1024, len(data)
    sha = hashlib.sha256(data).hexdigest()
    print(f"entry.png {len(data)} bytes sha256 {sha}")
    print(f"render_seconds {time.time() - t0:.3f}")
    return sha


if __name__ == "__main__":
    render()

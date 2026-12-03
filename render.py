#!/usr/bin/env python3
"""v7 renderer: drawn-scenes poster for Thursday 3 December 2026.

Design calibrated on the live top 3 / pay-line specimen (viewed
2026-12-03): three LARGE lead scenes, ten large mid scenes in a
5x2 grid, giant serif headlines, short bodies, one bold flat
subject per scene with the key number set INTO the scene as a
giant numeral badge (the v7 differentiator: every scene's number
is readable at thumbnail size). 44 stories, 10 regions, 13 drawn
scenes. All words and numbers are drawn in code; fonts are the
bundled subset Noto faces in assets/. Rendered at 2x (2048) and
downscaled to 1024x1024 JPEG bytes in entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample
W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

PAPER = (250, 246, 236)
INK = (26, 24, 22)
NAVY = (18, 38, 74)
RED = (178, 34, 34)
GREEN = (22, 122, 62)
GOLD = (184, 124, 18)
GREY = (96, 92, 86)
RULE = (196, 188, 172)
CARD = (255, 253, 248)

def F(name, size):
    p = os.path.join(ASSETS, name)
    if not os.path.exists(p):
        p = "/usr/share/fonts/truetype/noto/" + name
    return ImageFont.truetype(p, int(size * S))

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw * S or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

# ---------------- story data ----------------
# (region, kicker, headline, body, source, chip, badge, scene)
LEADS = [
 ("EUROPE · UKRAINE — WAR", "Kyiv counts 24 dead across Ukraine",
  "10 dead in Kyiv, 6 at Kharkiv's bus station; 90 hurt. A drone damaged the German embassy by the Opera.",
  "SOURCE: Ukrinform · Reuters", "CONFIRMED", "24 DEAD", "kyiv"),
 ("EAST ASIA · CHINA — DIPLOMACY", "Kim ends Beijing visit, heads home",
  "First North Korean state visit since 1982 ends. His train left Tianjin late Wed, due at Dandong Thu morning.",
  "SOURCE: KCNA · Korea Herald", "CONFIRMED", "44 YRS", "kim"),
 ("MIDDLE EAST · LEBANON — LAW", "UN: Israel war crimes in Lebanon",
  "188-page report finds reasonable grounds: 60 villages, 23,000 homes razed; 3,798 counted dead. Hezbollah also cited.",
  "SOURCE: OHCHR · AP", "OFFICIAL", "3,798", "un"),
]
MIDS = [
 ("AFRICA · MAURITANIA", "224 feared dead off Mauritania",
  "395 aboard from Bargny; 171 survived. IOM verifies 100+ dead.",
  "SOURCE: BBC · IOM", "REPORTED", "224", "boat"),
 ("N. AMERICA · BUSINESS", "Buffett tributes: 'Oracle' dies at 96",
  "Died Tue 1 Dec. His $1.2tn Berkshire trades on under Abel.",
  "SOURCE: Berkshire · AP", "CONFIRMED", "96", "buffett"),
 ("S. ASIA · INDIA", "Delhi votes today on 850 seats",
  "Lower house passed 363–166; upper house decides Thu. 33% women.",
  "SOURCE: PTI · News18", "TODAY", "363–166", "delhi"),
 ("SPACE · SCIENCE", "Clipper slingshots past Earth tonight",
  "20:14 UTC, ~3,200 km west of Africa; tests 9 instruments.",
  "SOURCE: NASA", "TONIGHT", "20:14", "clipper"),
 ("EUROPE · SPAIN", "Spain's right lines up 184 seats",
  "PP 132 + Vox 52; 186 with UPN. Congress meets 23 Dec.",
  "SOURCE: Interior · LSE", "CONFIRMED", "184", "spain"),
 ("N. AMERICA · U.S. LAW", "Epstein bill lands on Trump's desk",
  "Senate unanimous Wed; House voted 419–4 for files release.",
  "SOURCE: AP", "CONFIRMED", "419–4", "epstein"),
 ("MIDDLE EAST · GAZA", "Storm floods 20,000 Gaza tents",
  "Sewage swamps camps; a baby died of cold, MSF says.",
  "SOURCE: Al Jazeera · MSF", "REPORTED", "20,000", "gaza"),
 ("EUROPE · ESTONIA", "Estonia seals its Russia border",
  "All road crossings shut 6+ months; sabotage blamed on Moscow.",
  "SOURCE: AP · ERR", "CONFIRMED", "6+ MO", "estonia"),
 ("N. AMERICA · CALIFORNIA", "California storm: 1 presumed dead",
  "Thousand Oaks got 10.1 in; a man, 72, missing in mudflow.",
  "SOURCE: AP · NWS", "CONFIRMED", "10.1 IN", "cali"),
 ("MIDDLE EAST · FAITH", "Pope condemns church arson",
  "Leo XIV calls Taybeh attacks 'racist'; 13 arrested.",
  "SOURCE: AP · Vatican", "CONFIRMED", "13 HELD", "pope"),
]
RAIL = [
 ("EUROPE", "Geneva: Gukesh must win Game 8; Sindarov leads 4.5–2.5 — FIDE"),
 ("MIDDLE EAST", "Riyadh 01:59 AST: Houthi missile destroyed; debris hurts 4 — Reuters"),
 ("SE ASIA", "Mandalay: bus falls into ravine, 24 dead — AP"),
 ("MIDDLE EAST", "Gaza City: strike kills 2 MSF staff at clinic — MSF"),
 ("N. AMERICA", "Washington: Pentagon confirms China space-weapon test — AP"),
 ("MIDDLE EAST", "Hormuz: Brent tops $96; tanker hit leaving strait — UKMTO"),
 ("OCEANIA", "Sydney: extreme heat, 40°C west Fri; fire bans Thu — BoM"),
 ("N. AMERICA", "Fort Hood: Hasan firing-squad execution cleared for Thu — AP"),
 ("N. AMERICA", "Washington: Nvidia's Huang faces Senate grilling Thu — Reuters"),
 ("SOUTH ASIA", "Mumbai: Sensex slides 852 pts ahead of RBI Fri — Hindu"),
 ("N. AMERICA", "Detroit: Ford recalls 704,152 SUVs after 2 deaths — NHTSA"),
 ("N. AMERICA", "New York: GivingTuesday raises $4.4bn, 43m givers — AP"),
 ("AFRICA", "Cape Town: 122 bodies in funeral-home probe — SAPS"),
 ("OCEANIA", "Port Moresby: PNG rejects Bougainville bid 81–25 — Reuters"),
 ("MIDDLE EAST", "Jerusalem: Eisenkot bloc 48 of 61 needed; deadline 6 Dec — AP"),
 ("MIDDLE EAST", "Tel Aviv: Arrow-4 missile defence first flight test — Reuters"),
 ("EUROPE", "London: tributes to Michael Caine, died Tue at 93 — BBC"),
 ("SPACE/GLOBAL", "Spotify: Bad Bunny tops Wrapped 5th time, 19.5bn streams — AP"),
 ("AFRICA", "Kinshasa: Ebola toll 6,025; vaccine trial starts — WHO"),
 ("EUROPE", "Oxford: 'slopaganda' named Word of the Year — OUP"),
 ("EAST ASIA", "Seoul: KOSPI rises 1.22%, fifth gain — Argus"),
 ("EAST ASIA", "Tokyo: yen at 160.6; intervention watch — Reuters"),
 ("N. AMERICA", "New York: Dow gains 322, 7th straight rise — CNBC"),
 ("EUROPE", "Berlin: €6.7bn space-defence plan unveiled — SZ"),
 ("MIDDLE EAST", "Ankara: Syrian embassy reopens after 13 years — SANA"),
 ("SOUTH ASIA", "Bannu: bomb hits school rickshaws, 3 children dead — Reuters"),
 ("AFRICA", "Banjul: Barrow vows term limits after 2026 vote — Reuters"),
 ("S. AMERICA", "Santiago: Chile fines 14 runners $48,560 — Reuters"),
 ("S. AMERICA", "Asunción: ex-first lady Leticia Ocampos charged — Reuters"),
 ("MIDDLE EAST", "Tehran: Iran Starlink-in-strikes claim disputed — WaPo"),
 ("EUROPE", "Brussels: Rubio warns Ukraine war could reach NATO — AP"),
]
REGIONS = ["EUROPE","MIDDLE EAST","N. AMERICA","AFRICA","EAST ASIA",
           "SOUTH ASIA","SE ASIA","OCEANIA","S. AMERICA","SPACE/GLOBAL"]
REGION_OF_PANEL = ["EUROPE","EAST ASIA","MIDDLE EAST","AFRICA","N. AMERICA",
                   "SOUTH ASIA","SPACE/GLOBAL","EUROPE","N. AMERICA",
                   "MIDDLE EAST","EUROPE","N. AMERICA","MIDDLE EAST"]

def region_counts():
    c = {r: 0 for r in REGIONS}
    for r in REGION_OF_PANEL: c[r] += 1
    for r, _ in RAIL: c[r] += 1
    return c

# ---------------- scenes (flat, one bold subject) ----------------
def scene(d, kind, x, y, w, h, badge):
    X, Y, Wd, Hd = x*S, y*S, w*S, h*S
    def R(a,b,c,e,fill): d.rectangle([X+a*S,Y+b*S,X+c*S,Y+e*S], fill=fill)
    def E(a,b,c,e,fill): d.ellipse([X+a*S,Y+b*S,X+c*S,Y+e*S], fill=fill)
    def P(pts,fill): d.polygon([(X+a*S,Y+b*S) for a,b in pts], fill=fill)
    def L(a,b,c,e,fill,wd=3): d.line([X+a*S,Y+b*S,X+c*S,Y+e*S], fill=fill, width=int(wd*S))
    if kind == "kyiv":
        R(0,0,w,h,(20,28,58))
        for i,(bx,bh) in enumerate([(8,38),(38,52),(70,44),(104,56),(140,40),(176,50),(210,36),(244,48),(278,42)]):
            if bx+22 < w: R(bx,h-bh,bx+22,h,(52,66,104))
            for wy in range(int(h-bh+6), int(h-8), 12):
                if (i+wy) % 3: R(bx+5,wy,bx+10,wy+5,(250,206,90))
        E(w*0.55,10,w*0.55+30,40,(245,150,40)); E(w*0.55+7,17,w*0.55+23,33,(250,190,70))
        P([(w*0.2,14),(w*0.2+22,26),(w*0.2+4,26)],(140,150,170))
    elif kind == "kim":
        R(0,0,w,h,(196,222,238)); R(0,h-14,w,h,(150,60,50))
        R(w*0.66,16,w*0.66+58,h-14,(236,220,190)); P([(w*0.66-6,16),(w*0.66+29,4),(w*0.66+64,16)],(178,34,34))
        for i in range(3): R(w*0.66+8+i*18,26,w*0.66+16+i*18,h-22,(200,170,130))
        R(8,h-52,170,h-20,(34,96,62)); R(8,h-52,170,h-44,(24,70,44))
        for i in range(5): R(18+i*30,h-40,38+i*30,h-28,(240,240,220))
        E(20,h-20,34,h-6,(40,40,40)); E(70,h-20,84,h-6,(40,40,40)); E(120,h-20,134,h-6,(40,40,40))
        R(8,h-8,180,h-5,(60,60,60))
    elif kind == "un":
        R(0,0,w,h,(226,234,244))
        P([(w*0.14,20),(w*0.5,6),(w*0.86,20)],(18,38,74))
        for i in range(5): R(w*0.2+i*w*0.13,24,w*0.2+i*w*0.13+12,h-22,(120,150,190))
        R(w*0.14,h-20,w*0.86,h-12,(18,38,74))
        E(w*0.46,30,w*0.54,h-26,(240,200,80))
    elif kind == "boat":
        R(0,0,w,h,(150,195,228)); R(0,h-24,w,h,(28,90,150))
        P([(16,h-34),(44,h-46),(96,h-46),(116,h-34),(100,h-20),(30,h-20)],(120,72,32))
        L(64,h-46,64,h-62,(90,60,30),3); P([(64,h-62),(64,h-46),(86,h-46)],(240,240,230))
        E(w-36,h-32,w-14,h-10,(220,60,40)); E(w-30,h-26,w-20,h-16,(250,246,236))
        for i in range(4): L(8+i*30,h-10,26+i*30,h-10,(140,205,235),3)
    elif kind == "buffett":
        R(0,0,w,h,(240,244,230)); L(12,h-12,40,34,(22,122,62),4); L(40,34,74,44,(22,122,62),4); L(74,44,112,16,(22,122,62),4)
        P([(112,16),(100,16),(108,28)],(22,122,62)); E(52,h-32,76,h-8,(240,190,50))
        d.text((X+59*S,Y+(h-29)*S), "$", font=F("NotoSans-Bold.ttf",15), fill=INK)
    elif kind == "delhi":
        R(0,0,w,h,(240,232,210))
        d.pieslice([X+(w/2-24)*S,Y+4*S,X+(w/2+24)*S,Y+44*S],180,360,fill=(200,120,40))
        R(w/2-3,2,w/2+3,10,(160,90,30))
        R(14,30,w-14,h-10,(236,220,190))
        for i in range(6): R(22+i*(w-52)/5,34,28+i*(w-52)/5,h-14,(180,150,110))
    elif kind == "clipper":
        R(0,0,w,h,(10,16,44)); E(w-52,h-40,w-8,h+6,(60,130,200)); E(w-46,h-36,w-30,h-20,(90,170,90))
        P([(18,18),(40,26),(18,34)],(230,230,230)); L(40,26,64,26,(230,230,230),3)
        for sx,sy in [(70,12),(96,22),(30,44),(120,10)]: E(sx,sy,sx+3,sy+3,(255,255,255))
    elif kind == "spain":
        R(0,0,w,h,(246,244,238))
        R(12,12,12+92,26,(40,90,170)); R(12,32,12+36,46,(40,150,90)); R(12,52,12+80,66,(200,60,50))
        L(12+64,8,12+64,70,RED,2)
        d.text((X+14*S,Y+14*S), "PP 132", font=F("NotoSans-Bold.ttf",8), fill=(255,255,255))
        d.text((X+14*S,Y+34*S), "Vox 52", font=F("NotoSans-Bold.ttf",8), fill=(255,255,255))
        d.text((X+14*S,Y+54*S), "PSOE 116", font=F("NotoSans-Bold.ttf",8), fill=(255,255,255))
    elif kind == "epstein":
        R(0,0,w,h,(238,240,244)); R(30,14,w-30,h-20,(255,255,255))
        for i in range(4): R(38,22+i*12,w-38,26+i*12,(170,175,185))
        P([(w-44,10),(w-30,10),(w-30,26)],(200,205,215))
    elif kind == "gaza":
        R(0,0,w,h,(120,140,170))
        for i in range(3):
            bx = 12+i*44; P([(bx,h-12),(bx+20,h-38),(bx+40,h-12)],(226,214,180))
        for i in range(6): L(10+i*24,6,4+i*24,22,(200,220,240),3)
    elif kind == "estonia":
        R(0,0,w,h,(220,228,238)); R(0,h-16,w,h,(120,120,120))
        for i in range(4):
            R(10+i*36,h-40,34+i*36,h-16,(200,60,50)); R(10+i*36,h-40,22+i*36,h-16,(250,250,250))
            L(10+i*36,h-40,34+i*36,h-16,INK,2); L(34+i*36,h-40,10+i*36,h-16,INK,2)
        R(w/2-30,8,w/2+30,24,(200,60,50))
        d.text((X+(w/2-22)*S,Y+11*S), "CLOSED", font=F("NotoSans-Bold.ttf",9), fill=(255,255,255))
    elif kind == "cali":
        R(0,0,w,h,(110,130,160))
        for i in range(7): L(8+i*22,4,2+i*22,24,(190,215,240),3)
        P([(0,h),(60,h-30),(120,h-18),(w,h-34),(w,h)],(140,110,80))
    elif kind == "pope":
        R(0,0,w,h,(24,24,44))
        R(w/2-38,34,w/2+38,h-6,(240,236,220))
        P([(w/2-46,34),(w/2,14),(w/2+46,34)],(120,90,70))
        L(w/2,2,w/2,14,(240,200,80),4); L(w/2-6,7,w/2+6,7,(240,200,80),4)
        R(w/2-8,h-26,w/2+8,h-6,(90,60,40))
        E(w/2+26,36,w/2+46,58,(245,150,40)); E(w/2+32,42,w/2+42,54,(250,200,90))
    # giant numeral badge, top-right of scene
    bf = F("NotoSans-CondensedBlack.ttf", 17 if h > 80 else 14)
    tw = d.textlength(badge, font=bf)
    bx1 = X + Wd - tw - 18*S; by1 = Y + 6*S
    d.rounded_rectangle([bx1, by1, X+Wd-6*S, by1+24*S], radius=int(5*S), fill=RED)
    d.text((bx1+6*S, by1+3*S), badge, font=bf, fill=(255,255,255))

def chip(d, x, y, text, fill):
    f = F("NotoSans-Bold.ttf", 7.5)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x*S, y*S, x*S+tw+12*S, y*S+13*S], radius=int(3*S), fill=fill)
    d.text(((x+6)*S, (y+2)*S), text, font=f, fill=(255,255,255))
    return tw/S + 12

CHIPCOL = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": GOLD, "TODAY": RED, "TONIGHT": (90,50,140)}

def card(d, x, y, w, h, idx, story, lead=False):
    kick, head, body, src, ch, badge, sc = story
    d.rectangle([x*S, y*S, (x+w)*S, (y+h)*S], fill=CARD, outline=RULE, width=int(1*S))
    sh = 92 if lead else 62
    scene(d, sc, x+1, y+1, w-2, sh, badge)
    ty = y + sh + 5
    d.text(((x+7)*S, ty*S), f"{idx} · {kick}", font=F("NotoSans-Bold.ttf", 7.5), fill=RED)
    ty += 11
    hf = F("NotoSerifDisplay-Bold.ttf", 16.5 if lead else 12.5)
    for ln in wrap(d, head, hf, w-14)[:3]:
        d.text(((x+7)*S, ty*S), ln, font=hf, fill=INK); ty += (19 if lead else 15)
    bf = F("NotoSans-Regular.ttf", 9 if lead else 8.3)
    for ln in wrap(d, body, bf, w-14)[:3]:
        d.text(((x+7)*S, ty*S), ln, font=bf, fill=(60,56,50)); ty += (11 if lead else 10)
    sy = y + h - 15
    d.text(((x+7)*S, sy*S), src, font=F("NotoSans-Regular.ttf", 7), fill=GREY)
    cw = d.textlength(ch, font=F("NotoSans-Bold.ttf", 7.5))/S + 12
    chip(d, x+w-cw-6, sy-1, ch, CHIPCOL[ch])

def main():
    counts = region_counts()
    assert sum(counts.values()) == 44, counts
    img = Image.new("RGB", (W*S, H*S), PAPER)
    d = ImageDraw.Draw(img)
    M = 14
    # top bar
    d.text((M*S, 12*S), "THE WORLD IN ONE DAY", font=F("NotoSans-CondensedBlack.ttf", 11), fill=RED)
    rt = "44 STORIES · 10 REGIONS · THU 3 DEC 2026"
    f = F("NotoSans-CondensedBlack.ttf", 11)
    d.text(((W-M)*S - d.textlength(rt, font=f), 12*S), rt, font=f, fill=INK)
    d.line([M*S, 28*S, (W-M)*S, 28*S], fill=INK, width=int(2*S))
    # masthead
    d.text((M*S, 32*S), "Thursday 3 December 2026", font=F("NotoSerifDisplay-Black.ttf", 44), fill=INK)
    d.text((M*S, 82*S), "Kyiv counts 24 dead · 224 feared dead off Mauritania · Kim ends Beijing visit · Clipper flies by Earth tonight",
           font=F("NotoSerif-Regular.ttf", 12.5), fill=(60,56,50))
    # number strip
    nums = [("24","killed across Ukraine"),("224","feared dead off Mauritania"),
            ("3,798","UN-counted Lebanon dead"),("363–166","Delhi lower-house vote"),
            ("20:14 UTC","Clipper closest approach"),("44 YRS","since last Kim state visit")]
    cw = (W-2*M)/6
    d.rectangle([M*S, 100*S, (W-M)*S, 134*S], fill=NAVY)
    for i,(n,lab) in enumerate(nums):
        cx = M + i*cw + cw/2
        nf = F("NotoSerifDisplay-Black.ttf", 17)
        d.text((cx*S - d.textlength(n, font=nf)/2, 103*S), n, font=nf, fill=(255,255,255))
        lf = F("NotoSans-Regular.ttf", 7)
        d.text((cx*S - d.textlength(lab, font=lf)/2, 123*S), lab, font=lf, fill=(200,212,232))
    # region pills
    px = M
    for r in REGIONS:
        t = f"{r} {counts[r]}"
        f2 = F("NotoSans-Bold.ttf", 8)
        tw = d.textlength(t, font=f2)/S + 14
        d.rounded_rectangle([px*S, 139*S, (px+tw)*S, 153*S], radius=int(4*S), fill=(232,226,210), outline=RULE)
        d.text(((px+7)*S, 142*S), t, font=f2, fill=INK); px += tw + 4
    assert px <= W-M+4, px
    # timeline
    tl = [("01:59 AST","Riyadh missile"),("MORNING","Kim crosses home"),("TODAY","Delhi upper house votes"),
          ("14:00 UTC","Chess Game 8"),("15:00 UTC","Huang hearing"),("20:14 UTC","Clipper flyby")]
    for i,(t,lab) in enumerate(tl):
        cx = M + i*cw
        d.text((cx*S, 158*S), t, font=F("NotoSans-Bold.ttf", 7.5), fill=RED)
        d.text((cx*S, 167*S), lab, font=F("NotoSans-Regular.ttf", 7.5), fill=INK)
    # leads
    lw = (W-2*M-12)/3
    for i, s in enumerate(LEADS):
        card(d, M+i*(lw+6), 180, lw, 202, i+1, s, lead=True)
    # mids 5x2
    mw = (W-2*M-16)/5
    for i, s in enumerate(MIDS):
        r, c = divmod(i, 5)
        card(d, M+c*(mw+4), 388+r*158, mw, 152, i+4, s)
    # bottom: map + rail
    by = 710
    d.text((M*S, by*S), "WHERE IT HAPPENED — PINS 1–13", font=F("NotoSans-CondensedBlack.ttf", 9), fill=INK)
    mx, my, mw2, mh = M, by+14, 350, 168
    d.rectangle([mx*S, my*S, (mx+mw2)*S, (my+mh)*S], fill=(226,236,242), outline=RULE)
    # stylised continents (bold blobs, winners-style)
    blobs = [(22,32,92,58),(58,102,52,48),(152,22,82,48),(168,76,58,62),(240,28,88,54),(288,104,48,34)]
    for bx,byy,bw,bh in blobs:
        d.ellipse([(mx+bx)*S,(my+byy)*S,(mx+bx+bw)*S,(my+byy+bh)*S], fill=(196,182,150))
    pins = [(222,40),(292,52),(196,58),(172,96),(64,52),(268,74),(322,18),(182,36),(80,70),(206,74),(206,28),(52,78),(196,84)]
    pf = F("NotoSans-Bold.ttf", 7)
    for i,(pxx,pyy) in enumerate(pins):
        cxp, cyp = mx+pxx, my+pyy
        d.ellipse([(cxp-7)*S,(cyp-7)*S,(cxp+7)*S,(cyp+7)*S], fill=RED if i<3 else NAVY)
        t = str(i+1); tw = d.textlength(t, font=pf)
        d.text((cxp*S-tw/2, (cyp-4)*S), t, font=pf, fill=(255,255,255))
    d.text((mx*S, (my+mh+4)*S), "Red = leads 1–3. Pin 7 = Clipper flyby, 20:14 UTC.", font=F("NotoSans-Regular.ttf", 7.5), fill=GREY)
    # rail: 2 columns, larger type
    rx = M + 362; rw = W-M-rx
    d.text((rx*S, by*S), "AND ALSO — STORIES 14–44", font=F("NotoSans-CondensedBlack.ttf", 9), fill=INK)
    rf = F("NotoSans-Regular.ttf", 8.6); nf2 = F("NotoSans-Bold.ttf", 8.6)
    colw = (rw-8)/2
    for i,(reg,txt) in enumerate(RAIL):
        c, r = divmod(i, 16)
        x = rx + c*(colw+8); y = by+14 + r*11.5
        d.text((x*S, y*S), str(14+i), font=nf2, fill=RED)
        lines = wrap(d, txt, rf, colw-18)
        assert len(lines) == 1, (14+i, txt, lines)
        d.text(((x+17)*S, y*S), lines[0], font=rf, fill=INK)
    # date check + footer
    dy = 922
    d.rectangle([M*S, dy*S, (W-M)*S, (dy+34)*S], outline=RED, width=int(1*S))
    d.text(((M+6)*S, (dy+4)*S), "DATE CHECK — NOT 3 DECEMBER NEWS:", font=F("NotoSans-Bold.ttf", 8), fill=RED)
    d.text(((M+6)*S, (dy+16)*S), "Buffett & Caine died Tue 1 Dec (today: tributes) · Kyiv struck Wed (today: toll counted) · Boat capsized 1 Dec · UN report out 1 Dec (today: reactions) · Alaska M7.4 29 Nov · Fed meets 9 Dec.",
           font=F("NotoSans-Regular.ttf", 7.8), fill=INK)
    d.text((M*S, 962*S), "Every story here happened or was first reported on Thursday 3 December 2026 unless date-noted. Scheduled items (Delhi result, Game 8, Huang, Hasan, Clipper) are previews — outcomes not yet known.",
           font=F("NotoSans-Regular.ttf", 7.8), fill=GREY)
    d.text((M*S, 974*S), "HOW SURE: OFFICIAL = authority's word · CONFIRMED = 2+ outlets · REPORTED = one outlet · TODAY/TONIGHT = scheduled today. Scenes are original flat drawings, not photographs.",
           font=F("NotoSans-Regular.ttf", 7.8), fill=GREY)
    d.text((M*S, 988*S), "44 stories · 10 regions · 13 drawn scenes. Sources named on every story.", font=F("NotoSans-Bold.ttf", 8), fill=INK)
    out = img.resize((W, H), Image.LANCZOS)
    out.save(os.path.join(HERE, "entry.png"), "JPEG", quality=88)
    print("wrote entry.png; regions:", counts)

if __name__ == "__main__":
    main()

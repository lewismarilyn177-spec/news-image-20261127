#!/usr/bin/env python3
"""Compose THE FRIDAY DISPATCH — 1024x1024 one-page digest of world news, Fri 27 Nov 2026."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (245, 239, 224)     # krim
NAVY = (29, 45, 80)         # masthead / structure
BURG = (142, 32, 44)        # accent burgundy
OCHRE = (198, 138, 27)      # secondary accent
INK = (38, 36, 32)
MUTE = (110, 104, 92)
RULE = (216, 208, 190)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(n, s): return ImageFont.truetype(FD + n, s)
SERB = lambda s: F("DejaVuSerif-Bold.ttf", s)
SER  = lambda s: F("DejaVuSerif.ttf", s)
SANB = lambda s: F("DejaVuSans-Bold.ttf", s)
SAN  = lambda s: F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(t, f, mw):
    out, cur = [], ""
    for wd in t.split():
        cand = (cur + " " + wd).strip()
        if d.textlength(cand, font=f) <= mw: cur = cand
        else:
            if cur: out.append(cur)
            cur = wd
    if cur: out.append(cur)
    return out

def block(x, y, t, f, mw, col=INK, lh=None, cap=None):
    lh = lh or int(f.size * 1.2)
    ls = wrap(t, f, mw)
    if cap:
        if len(ls) > cap:
            ls = ls[:cap]
            ls[-1] = ls[-1].rstrip() + "…"
    for i, ln in enumerate(ls):
        d.text((x, y + i * lh), ln, font=f, fill=col)
    return y + len(ls) * lh

# -------------------------------------------------- masthead (navy band)
d.rectangle([0, 0, W, 108], fill=NAVY)
d.rectangle([0, 108, W, 112], fill=OCHRE)
d.text((26, 16), "THE FRIDAY DISPATCH", font=SERB(44), fill=PAPER)
d.text((30, 72), "FRIDAY, NOVEMBER 27, 2026", font=SANB(15), fill=OCHRE)
d.text((W - 26 - d.textlength("WORLD EDITION · No. 1419", font=SER(16)), 22),
       "WORLD EDITION · No. 1419", font=SER(16), fill=PAPER)
d.text((W - 26 - d.textlength("EVERY STORY CHECKED AGAINST DATED REPORTING", font=SAN(10)), 74),
       "EVERY STORY CHECKED AGAINST DATED REPORTING", font=SAN(10), fill=(196, 200, 212))

# -------------------------------------------------- heroes
HY = 126
HW = 322
GX = [26, 26 + HW + 16, 26 + 2 * (HW + 16)]

def vign(x, y, s, kind):
    # navy tile with ochre glyph marks (flat newspaper style)
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    c = OCHRE
    if kind == "drone":
        d.ellipse([x+s*0.18, y+s*0.35, x+s*0.52, y+s*0.66], fill=c)
        d.line([x+s*0.1, y+s*0.22, x+s*0.9, y+s*0.8], fill=BURG, width=4)
        d.line([x+s*0.1, y+s*0.8, x+s*0.9, y+s*0.22], fill=BURG, width=4)
    elif kind == "tanker":
        d.rectangle([x+s*0.12, y+s*0.55, x+s*0.88, y+s*0.75], fill=c)
        d.polygon([(x+s*0.88, y+s*0.55), (x+s*1.0, y+s*0.65), (x+s*0.88, y+s*0.75)], fill=c)
        d.polygon([(x+s*0.5, y+s*0.28), (x+s*0.62, y+s*0.5), (x+s*0.38, y+s*0.5)], fill=BURG)
        for k in range(3):
            d.arc([x+8, y+s*0.8+k*7, x+s-8, y+s*0.95+k*7], 200, 340, fill=c, width=3)
    elif kind == "shield":
        d.polygon([(x+s*0.5, y+8), (x+s-10, y+s*0.3), (x+s*0.75, y+s-10), (x+s*0.5, y+s-18), (x+s*0.25, y+s-10), (x+10, y+s*0.3)], outline=c, width=4)
        d.line([x+s*0.5, y+s*0.25, x+s*0.5, y+s*0.7], fill=BURG, width=5)
        d.line([x+s*0.32, y+s*0.42, x+s*0.68, y+s*0.42], fill=BURG, width=5)

def hero(x, idx, kicker, head, body, src, kind):
    top, bot = HY, HY + 250
    d.rectangle([x, top, x + HW, bot], outline=NAVY, width=2)
    d.rectangle([x, top, x + HW, top + 4], fill=BURG)
    vign(x + 12, top + 14, 84, kind)
    d.text((x + 106, top + 16), kicker, font=SANB(11), fill=BURG)
    block(x + 106, top + 34, head, SERB(16), HW - 116, NAVY, lh=20, cap=4)
    block(x + 12, top + 118, body, SAN(12), HW - 24, INK, lh=15, cap=7)
    d.line([x + 12, top + 230, x + HW - 12, top + 230], fill=RULE, width=1)
    d.text((x + 12, top + 233), src, font=SAN(10), fill=MUTE)
    d.rectangle([x + 3, top + 3, x + 23, top + 23], fill=OCHRE)
    d.text((x + 9, top + 6), idx, font=SANB(13), fill=NAVY)

hero(GX[0], "1", "GULF STRIKE", "Iranian drone hits Kuwait site; two Italian technicians killed",
     "Kuwait's military blames Tehran for Thursday's strike on a vital air-defense facility — two Rheinmetall Italy workers died, flights over the Gulf were diverted, and the EU chief urges more pressure as Iran denies all role.",
     "AP · REUTERS · DW · MEE · NOV 26-27", "drone")
hero(GX[1], "2", "WAR AT SEA", "Two tankers burn after hitting mines near Hormuz",
     "The IRGC navy says a supertanker carrying over 2 million barrels was abandoned burning north of Oman's Khasab port. Brent settled at $96.57 as mine strikes revived supply fears.",
     "REUTERS · CNBC · XINHUA · NOV 26", "tanker")
hero(GX[2], "3", "STANDOFF", "Israel: ready to strike Iran 'with force' without US backing",
     "Spokesman Effie Defrin said the IDF can act alone as talks on resuming large-scale US-Israeli strikes continue; Netanyahu called his cabinet for Thursday night ahead of possible action.",
     "MEE · CUMHURIYET · WORLDWATCH · NOV 27", "shield")

# -------------------------------------------------- card grid
GY = 388
CW, CH = HW, 94
GYS = [GY, GY + CH + 8]

def glyph(x, y, s, kind):
    c = NAVY
    if kind == "storm":
        d.arc([x+4, y+6, x+s*0.7, y+s*0.5], 200, 340, fill=c, width=4)
        for k in range(3):
            d.line([x+s*0.3+k*12, y+s*0.55, x+s*0.2+k*12, y+s-6], fill=BURG, width=3)
    elif kind == "city":
        for k, hgt in enumerate((0.5, 0.9, 0.7)):
            d.rectangle([x+6+k*14, y+s-hgt*s, x+16+k*14, y+s-4], fill=c if k else BURG)
    elif kind == "eu":
        for k in range(12):
            d.point([(x+s*0.35+k, y+10), (x+s*0.35+k, y+s-10)], fill=OCHRE)
        d.rectangle([x+10, y+12, x+s-10, y+s-12], outline=c, width=3)
    elif kind == "flame":
        d.polygon([(x+s*0.5, y+6), (x+s*0.8, y+s*0.6), (x+s*0.5, y+s-6), (x+s*0.2, y+s*0.6)], outline=c, width=3)
        d.ellipse([x+s*0.4, y+s*0.4, x+s*0.6, y+s*0.65], fill=BURG)
    elif kind == "atom":
        d.ellipse([x+8, y+8, x+s-8, y+s-8], outline=c, width=3)
        d.ellipse([x+s*0.35, y+s*0.35, x+s*0.65, y+s*0.65], fill=BURG)
        d.line([x+6, y+s*0.4, x+s-6, y+s*0.4], fill=OCHRE, width=2)
    elif kind == "virus":
        d.ellipse([x+s*0.25, y+s*0.25, x+s*0.75, y+s*0.75], fill=BURG)
        import math
        for a in range(8):
            ang = a * math.pi / 4
            d.line([x+s*0.5+math.cos(ang)*s*0.25, y+s*0.5+math.sin(ang)*s*0.25,
                    x+s*0.5+math.cos(ang)*s*0.42, y+s*0.5+math.sin(ang)*s*0.42], fill=c, width=2)

cards = [
    ("4", "THANKSGIVING STORM", "East Coast gale: 800,000+ lose power, floods from Virginia to NYC", "storm"),
    ("5", "KYIV UNDER BARRAGE", "113 drones + ballistic missiles; shopping centre hit, 3 dead", "city"),
    ("6", "EU SUMMIT DEADLOCK", "No budget or €45bn Ukraine loan; talks slip to Dec 17-18", "eu"),
    ("7", "JAZAN REFINERY HIT", "Houthi projectile kills Nepalese worker at Aramco plant", "flame"),
    ("8", "KIM'S NUCLEAR CALL", "Tactical nukes in 'multiple fields' urgent, says state media", "atom"),
    ("9", "EBOLA TOPS 12,000", "DRC outbreak: ~5,900 dead, now in 8 of 26 provinces", "virus"),
]
for i, (num, kick, head, g) in enumerate(cards):
    x = GX[i % 3]; y = GYS[i // 3]
    d.rectangle([x, y, x + CW, y + CH], outline=NAVY, width=2)
    glyph(x + 8, y + 8, 50, g)
    d.text((x + 64, y + 8), kick, font=SANB(10), fill=BURG)
    block(x + 64, y + 24, head, SERB(12.5), CW - 74, NAVY, lh=15.5, cap=4)
    d.rectangle([x + 3, y + 3, x + 21, y + 21], fill=OCHRE)
    d.text((x + 8, y + 6), num, font=SANB(12), fill=NAVY)

# -------------------------------------------------- market strip
MY0 = GYS[1] + CH + 10
MH = 34
d.rectangle([0, MY0, W, MY0 + MH], fill=RULE)
strip = [
    ("BRENT $96.57", "mine fears"),
    ("NIKKEI 57,499", "+0.86%"),
    ("DAX +2.14%", "6-mo high"),
    ("KOSPI 4,711", "BOK hikes to 3.25%"),
    ("US GDP 4.3%", "Q3, PCE 3.3%"),
]
sx = 20
for big, small in strip:
    d.text((sx, MY0 + 4), big, font=SANB(13), fill=NAVY)
    d.text((sx, MY0 + 20), small, font=SAN(9), fill=MUTE)
    sx += 178
d.text((W - 26 - d.textlength("MARKETS · NOV 26", font=SANB(9)), MY0 + 4), "MARKETS · NOV 26", font=SANB(9), fill=BURG)

# -------------------------------------------------- map band
MY = MY0 + MH + 26
MH2 = 122
d.text((26, MY - 24), "FLASHPOINTS ACROSS FOUR CONTINENTS — 24 TO 27 NOVEMBER 2026", font=SANB(13), fill=NAVY)

MX0, MX1, MB0, MB1 = 26, 796, MY, MY + MH2 - 22
def prj(lon, lat):
    return (MX0 + (lon + 170) / 350 * (MX1 - MX0),
            MB0 + (80 - lat) / 140 * (MB1 - MB0))

LAND = {
 "NA": [(-168,66),(-140,70),(-90,74),(-60,62),(-55,48),(-80,26),(-97,17),(-105,22),(-118,32),(-130,55),(-168,66)],
 "SA": [(-80,10),(-60,12),(-50,0),(-40,-8),(-48,-26),(-58,-40),(-70,-52),(-75,-40),(-78,-10),(-80,10)],
 "EU": [(-9,36),(0,44),(3,52),(8,56),(20,60),(30,62),(40,58),(45,48),(40,42),(25,36),(12,38),(-9,36)],
 "AF": [(-17,14),(-5,36),(10,37),(33,31),(43,11),(51,11),(40,-5),(35,-20),(30,-30),(19,-35),(12,-16),(8,4),(-17,14)],
 "AS": [(45,48),(50,58),(80,74),(110,74),(140,66),(160,60),(155,50),(130,42),(122,30),(110,20),(97,8),(78,8),(68,24),(60,26),(45,38),(45,48)],
 "OC": [(114,-22),(122,-14),(132,-11),(142,-12),(148,-20),(153,-28),(148,-38),(138,-36),(128,-32),(115,-34),(114,-22)],
 "GL": [(-55,60),(-40,64),(-25,70),(-35,80),(-55,80),(-60,70),(-55,60)],
}
for _, poly in LAND.items():
    xs = [prj(*v)[0] for v in poly]; ys = [prj(*v)[1] for v in poly]
    yy = min(ys)
    while yy <= max(ys):
        xx = min(xs)
        while xx <= max(xs):
            lon = 350 * ((xx - MX0) / (MX1 - MX0)) - 170
            lat = 80 - 140 * ((yy - MB0) / (MB1 - MB0))
            ins = False; j = len(poly) - 1
            for i in range(len(poly)):
                xi, yi = poly[i]; xj, yj = poly[j]
                if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
                    ins = not ins
                j = i
            if ins:
                d.ellipse([xx - 1.3, yy - 1.3, xx + 1.3, yy + 1.3], fill=(90, 90, 90))
            xx += 5
        yy += 5

pins = [(47.5, 29.4), (56.5, 26.5), (48.5, 13.5), (34.5, 36.9), (30, 50),
        (37.5, 55), (125, 39), (23, 38), (-77, 38.9), (4.4, 50.8)]
for lon, lat in pins:
    px, py = prj(lon, lat)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=BURG, outline=PAPER, width=2)

LX = 808
d.rectangle([LX, MB0 - 2, W - 26, MB1 + 2], outline=NAVY, width=1)
d.text((LX + 8, MB0 + 5), "10 PINS · 4 CONTINENTS", font=SANB(11), fill=NAVY)
for k, t in enumerate(["KUWAIT · JAZAN", "HORMUZ · KHASAB", "ADEN · HODEIDAH",
                       "BEIRUT · GAZA", "KYIV · PYONGYANG"]):
    yy = MB0 + 22 + k * 15
    d.ellipse([LX + 10, yy + 3, LX + 19, yy + 12], fill=BURG)
    d.text((LX + 25, yy), t, font=SAN(9.5), fill=INK)

# -------------------------------------------------- ALSO
AY = MB1 + 10
d.rectangle([0, AY, W, AY + 2], fill=NAVY)
d.text((26, AY + 8), "ALSO ON FRIDAY, NOVEMBER 27, 2026 — THE WEEK'S VERIFIED TALLY", font=SANB(13), fill=NAVY)

also = [
 ("BODY SWAP AT BORDER", "250 bodies handed over at Nova Guta, 22 returned"),
 ("BIG SWAP LOOMS", "Ukraine says major prisoner exchange may start this month"),
 ("FINLAND CLOSES EAST", "Border law extended to end-2028; crossings stay shut"),
 ("SERBIA GOES TO POLLS", "Early presidential vote set for December 27"),
 ("ECB SUCCESSION PICK", "Spain's Hernandez de Cos set to replace Lagarde"),
 ("SEOUL RATE HIKE", "BOK lifts policy rate to a two-year high 3.25%"),
 ("JAVA MINE TOLL", "13 dead, 13 missing in flooded 100-metre pit"),
 ("MEXICO BACKS CUBA", "Sheinbaum opposes trade and energy blockades"),
 ("ASML CURBS FIGHT", "The Hague works to keep MATCH Act out of US bill"),
 ("JAPAN CENSURE VOTE", "Senate moves on minister Seki; test for Takaichi"),
 ("TOKYO PRICES UP 2.9%", "Third straight month above BOJ's 2% target"),
 ("OKINAWA DOWNPOUR", "70mm an hour; disaster alert issued for the island"),
 ("JOURNALIST HELD", "Wife begs Russia to free reporter Yuki Imai"),
 ("TOKYO-TOKYO TALKS", "Japan and Oman FMs align on Hormuz passage"),
 ("IRAQ LIFE TERMS", "Eight French nationals jailed for joining Daesh"),
 ("MYANMAR DEFIANCE", "Leader rejects 'inappropriate' genocide ruling parts"),
 ("ERBIL ON EDGE", "Thousands protest Baghdad's Kurdish oil takeover"),
 ("ISRAEL BLOC DEAL", "Eisenkot-Golan pact lifts alliance to 36 seats"),
 ("SWISS ENVOY OUT", "Pyongyang expels diplomat; Bern pulls back"),
 ("TARIFF STANDOFF", "Beijing, Tokyo, Seoul, EU reject Section 301 plan"),
 ("NVIDIA WATCHDOG", "S&P puts AA rating on CreditWatch negative"),
 ("HUANG ON THE HILL", "House grilling Dec 1, Senate Banking Dec 3"),
 ("AI REBOUND RALLY", "Chip shares bounce; Taiex up about 2.5%"),
 ("OPEC+ WEIGHS QUOTAS", "Extension of current limits eyed at Nov 29 meet"),
 ("SPAIN VOTES SUNDAY", "National election set for November 29"),
 ("GAZA, LEBANON HITS", "Israeli strikes go on despite ceasefire frames"),
 ("SILENT WAR ON IRAN", "WSJ: blockade and subsidy cuts squeeze Tehran"),
 ("KUWAIT AIR DIVERTED", "Gulf corridor flights rerouted after strike"),
 ("PLUSH TREE RECORD", "Yokohama tree carries 1,038 toys, Guinness says"),
 ("GRID STRIKE WARNING", "Zelensky says Russia prepping new power attack"),
 ("UKRAINE HIT BACK", "Kyiv strikes Russian airfield and oil pump hub"),
 ("NOV 25 CENSURE", "Japanese upper house vote lands Friday"),
]
colw = (W - 52 - 40) / 3
n = 10
STEP = 17.4
for col in range(3):
    cx = 26 + col * (colw + 20)
    yy = AY + 30
    for k in range(11):
        idx = col * 11 + k
        if idx >= len(also): break
        lead, desc = also[idx]
        line = f"{lead} — {desc}"
        while d.textlength(line, font=SAN(9.5)) > colw - 30 and " " in line:
            line = line[: line.rfind(" ")]
        if d.textlength(line, font=SAN(9.5)) > colw - 30:
            line = line[: len(line) - 1].rstrip() + "…"
        d.text((cx, yy), f"{n:02d}", font=SANB(10), fill=BURG)
        d.text((cx + 24, yy), line, font=SAN(9.5), fill=INK)
        yy += STEP
        n += 1

# -------------------------------------------------- footer
d.rectangle([0, H - 30, W, H], fill=NAVY)
d.text((26, H - 23), "SOURCES: REUTERS · AP · XINHUA · KYODO · MEE · AL JAZEERA · DW · ARGUS — FACTS DATED 24-27 NOV 2026", font=SAN(9.5), fill=PAPER)
d.text((W - 200, H - 23), "THE FRIDAY DISPATCH · P.1", font=SANB(9.5), fill=OCHRE)

img.save("entry.png", optimize=True)
print("saved", img.size, "41 stories: 3 hero + 6 grid + 32 also + market strip")

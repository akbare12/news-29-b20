#!/usr/bin/env python3
"""news-29 b20 — KPI GRID HERO. Renders entry.png (1024x1024, <1 MiB).

Angle: hero row = Spain (40%) + KPI GRID 2x3 (60%, six big numbers).
Cards 2-13 in a 4+4+4 grid, map small at the right of the ALSO area,
ALSO list of 30 briefs in 2 columns, DATE CHECK in a red border,
footer HOW SURE legend. All 43 stories from the shared canon.
Deterministic: no randomness, no time, no network.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 24, 39)
NAVY = (15, 42, 74)
NAVY2 = (30, 64, 110)
RED = (185, 28, 28)
RED_DK = (153, 27, 27)
BLUE = (29, 78, 216)
GREEN = (22, 101, 52)
GOLD = (180, 130, 29)
GRAY = (100, 106, 120)
LINE = (180, 172, 155)
CREAM = (255, 253, 247)
SKY = (198, 222, 240)
SAND = (232, 214, 176)
SEA = (186, 214, 232)


def font(size, bold=False, serif=False):
    base = "/usr/share/fonts/truetype/dejavu/"
    names = []
    if serif:
        names = ["DejaVuSerif-Bold.ttf", "DejaVuSerif.ttf"] if bold else ["DejaVuSerif.ttf"]
    else:
        names = ["DejaVuSans-Bold.ttf"] if bold else ["DejaVuSans.ttf"]
    for n in names:
        p = base + n
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(text, fnt, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill=INK):
    d.text(xy, s, font=fnt, fill=fill)


def rrect(d, box, fill=None, outline=None, width=1, radius=4):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- scenes
def scene(d, box, key):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if key == "spain":
        d.rectangle(box, fill=SKY)
        d.rectangle([x0, y1 - 8, x1, y1], fill=(120, 130, 110))
        # parliament: pediment + columns
        d.polygon([(x0 + 30, y0 + 14), (x0 + 110, y0 + 2), (x0 + 190, y0 + 14)], fill=(214, 205, 185))
        d.rectangle([x0 + 34, y0 + 14, x0 + 186, y0 + 20], fill=(190, 180, 160))
        for i in range(5):
            px = x0 + 44 + i * 30
            d.rectangle([px, y0 + 20, px + 9, y1 - 8], fill=(236, 228, 210))
        d.rectangle([x0 + 34, y1 - 12, x0 + 186, y1 - 8], fill=(190, 180, 160))
        # seat badge: clean "186 of 350" block, lower right of the scene
        bx0 = x0 + w - 92
        rrect(d, [bx0, y0 + 42, x0 + w - 8, y0 + 70], fill=NAVY, radius=4)
        d.text((bx0 + 8, y0 + 44), "186", font=font(15, True), fill=(255, 255, 255))
        d.text((bx0 + 44, y0 + 49), "of 350", font=font(9, True), fill=(200, 210, 225))
    elif key == "hormuz":
        d.rectangle(box, fill=(168, 200, 226))
        d.rectangle([x0, y1 - 14, x1, y1], fill=(43, 108, 163))
        for i, sx in enumerate([x0 + 8, x0 + 78, x0 + 150]):
            d.rectangle([sx, y0 + 12, sx + 58, y0 + 24], fill=(60, 60, 66))
            d.rectangle([sx + 8, y0 + 4, sx + 22, y0 + 12], fill=(90, 90, 96))
            d.rectangle([sx, y0 + 24, sx + 58, y0 + 28], fill=(30, 30, 34))
            if i == 1:
                d.ellipse([sx + 20, y0 + 24, sx + 30, y1 - 2], fill=(220, 120, 40))
        for mx, my in [(x0 + 200, y0 + 26), (x0 + 40, y1 - 8), (x0 + 130, y1 - 6)]:
            d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(30, 30, 30))
    elif key == "kyiv":
        d.rectangle(box, fill=(135, 178, 222))
        d.rectangle([x0, y1 - 12, x1, y1], fill=(250, 204, 21))
        d.rectangle([x0, y0, x1, y0 + 4], fill=(250, 204, 21))
        # dove
        d.ellipse([cx - 26, cy - 12, cx + 6, cy + 2], fill=(255, 255, 255))
        d.ellipse([cx - 34, cy - 16, cx - 18, cy - 6], fill=(255, 255, 255))
        d.polygon([(cx + 4, cy - 8), (cx + 26, cy - 14), (cx + 8, cy + 2)], fill=(255, 255, 255))
        d.ellipse([cx - 30, cy - 22, cx - 6, cy - 10], fill=(230, 230, 230))
        d.ellipse([cx + 18, cy - 4, cx + 34, cy + 6], fill=(34, 139, 34))
        d.ellipse([cx + 24, cy - 8, cx + 40, cy + 2], fill=(34, 139, 34))
    elif key == "shenzhou":
        d.rectangle(box, fill=(12, 20, 44))
        for sx, sy in [(x0 + 12, y0 + 6), (x0 + 60, y0 + 10), (x0 + 120, y0 + 5), (x0 + 200, y0 + 9), (x0 + 170, y0 + 14)]:
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
        d.arc([cx - 30, y0 + 2, cx + 30, y0 + 34], 180, 360, fill=(220, 60, 50), width=3)
        d.line([cx - 22, y0 + 18, cx - 10, y0 + 26], fill=(220, 220, 220), width=2)
        d.line([cx + 22, y0 + 18, cx + 10, y0 + 26], fill=(220, 220, 220), width=2)
        d.rounded_rectangle([cx - 12, y0 + 26, cx + 12, y1 - 6], radius=4, fill=(200, 200, 205))
        d.rectangle([x0, y1 - 5, x1, y1], fill=(150, 110, 60))
    elif key == "bern":
        d.rectangle(box, fill=(214, 40, 40))
        d.rectangle([x0 + 96, y0 + 6, x0 + 108, y1 - 8], fill=(255, 255, 255))
        d.rectangle([x0 + 84, y0 + 12, x0 + 120, y1 - 14], fill=(255, 255, 255))
        d.rectangle([x0 + 8, y1 - 12, x0 + 60, y1 - 4], fill=(60, 60, 66))
        d.rectangle([x0 + 160, y1 - 12, x0 + 210, y1 - 4], fill=(60, 60, 66))
    elif key == "jerusalem":
        d.rectangle(box, fill=(222, 196, 150))
        d.rectangle([x0, y1 - 10, x1, y1], fill=(190, 160, 110))
        d.pieslice([cx - 26, y0 + 2, cx + 26, y0 + 34], 180, 360, fill=(212, 175, 55))
        d.rectangle([cx - 26, y0 + 18, cx + 26, y1 - 10], fill=(235, 222, 200))
        d.rectangle([x0 + 6, y0 + 20, x0 + 40, y1 - 10], fill=(220, 205, 180))
        d.rectangle([x1 - 40, y0 + 20, x1 - 6, y1 - 10], fill=(220, 205, 180))
    elif key == "kohlu":
        d.rectangle(box, fill=(196, 214, 228))
        d.polygon([(x0, y1), (x0 + 60, y0 + 6), (x0 + 120, y1)], fill=(120, 110, 95))
        d.polygon([(x0 + 90, y1), (x0 + 170, y0 + 2), (x1, y1)], fill=(96, 88, 76))
        d.rectangle([x0 + 150, y1 - 16, x0 + 205, y1 - 6], fill=(40, 40, 44))
        d.ellipse([x0 + 156, y1 - 6, x0 + 164, y1], fill=(20, 20, 20))
        d.ellipse([x0 + 192, y1 - 6, x0 + 200, y1], fill=(20, 20, 20))
    elif key == "sudan":
        d.rectangle(box, fill=(238, 214, 160))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(200, 160, 90))
        d.ellipse([cx - 6, y0 + 6, cx + 6, y0 + 18], fill=(50, 50, 54))
        for dx, dy in [(-16, -6), (16, -6), (-16, 6), (16, 6)]:
            d.line([cx + dx, cy + dy, cx + dx * 2, cy + dy * 2], fill=(80, 80, 84), width=2)
        d.rectangle([x0 + 10, y1 - 14, x0 + 46, y1 - 8], fill=(150, 110, 70))
    elif key == "crete":
        d.rectangle(box, fill=(140, 190, 220))
        d.rectangle([x0, y1 - 12, x1, y1], fill=(43, 108, 163))
        d.polygon([(x0 + 90, y0 + 8), (x0 + 120, y0 + 8), (x0 + 112, y0 + 26), (x0 + 96, y0 + 26)], fill=(255, 255, 255))
        d.rectangle([x0 + 78, y0 + 26, x0 + 132, y0 + 32], fill=(120, 60, 40))
        for i in range(7):
            d.ellipse([x0 + 84 + i * 7, y0 + 20, x0 + 90 + i * 7, y0 + 26], fill=(40, 40, 44))
    elif key == "bangladesh":
        d.rectangle(box, fill=(210, 200, 180))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(90, 90, 95))
        for i in range(9):
            px = x0 + 10 + i * 24
            d.ellipse([px, y0 + 12, px + 8, y0 + 20], fill=(60, 60, 66))
            d.rectangle([px + 1, y0 + 20, px + 7, y1 - 8], fill=(90, 90, 96))
        d.rectangle([x0 + 190, y0 + 4, x0 + 220, y0 + 10], fill=(0, 106, 78))
    elif key == "bologna":
        d.rectangle(box, fill=(46, 120, 80))
        d.rectangle([x0 + 10, y0 + 8, x1 - 10, y1 - 6], fill=(30, 90, 160))
        d.line([x0 + 10, cy, x1 - 10, cy], fill=(255, 255, 255), width=2)
        d.ellipse([cx - 3, y0 + 14, cx + 3, y0 + 20], fill=(200, 230, 60))
        # trophy
        d.polygon([(cx + 62, y0 + 8), (cx + 86, y0 + 8), (cx + 82, y0 + 24), (cx + 66, y0 + 24)], fill=(212, 175, 55))
        d.rectangle([cx + 70, y0 + 24, cx + 78, y0 + 30], fill=(212, 175, 55))
    elif key == "quito":
        d.rectangle(box, fill=(180, 205, 225))
        d.polygon([(x0, y1), (x0 + 70, y0 + 8), (x0 + 140, y1)], fill=(90, 110, 90))
        d.rectangle([cx - 18, y0 + 12, cx + 18, y1 - 8], fill=(200, 60, 50))
        d.rectangle([cx - 24, y0 + 8, cx + 24, y0 + 12], fill=(150, 40, 35))
        d.rectangle([cx - 4, y0 + 2, cx + 4, y0 + 8], fill=(255, 255, 255))
    elif key == "cygnus":
        d.rectangle(box, fill=(16, 28, 60))
        for sx, sy in [(x0 + 14, y0 + 6), (x0 + 90, y0 + 10), (x0 + 180, y0 + 5), (x0 + 220, y0 + 12)]:
            d.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
        d.polygon([(cx - 6, y0 + 4), (cx + 6, y0 + 4), (cx + 4, y0 + 20), (cx - 4, y0 + 20)], fill=(235, 235, 240))
        d.polygon([(cx - 6, y0 + 20), (cx + 6, y0 + 20), (cx + 12, y0 + 30), (cx - 12, y0 + 30)], fill=(220, 120, 40))
        d.ellipse([cx - 14, y0 + 28, cx + 14, y1 - 4], fill=(230, 230, 235))
        d.ellipse([cx - 22, y0 + 30, cx - 6, y1 - 2], fill=(200, 200, 205))


BADGE_FILL = {"OFFICIAL": NAVY, "CONFIRMED": (30, 90, 60), "REPORTED": (150, 110, 20), "CLAIM": RED}

CARDS = [
    dict(n=2, place="Strait of Hormuz", region="Middle East", topic="CONFLICT", badge="CLAIM",
         head="Iran's Guards say 3 tankers hit mines in Hormuz",
         body="Not verified: US says main lanes are clear.",
         src="Tasnim · Al Jazeera · CENTCOM", call="3 TANKERS", scene="hormuz"),
    dict(n=3, place="Kyiv", region="Eastern Europe", topic="DIPLOMACY", badge="CONFIRMED",
         head="Zelensky offers a ceasefire on the current front line",
         body="\u201cA very careful compromise,\u201d he says. About 08:00 UTC report.",
         src="Al Jazeera · Kyiv Post", call="CEASEFIRE OFFER", scene="kyiv"),
    dict(n=4, place="Inner Mongolia", region="Asia-Pacific", topic="SPACE", badge="OFFICIAL",
         head="Shenzhou-23 lands with Pakistan's first astronaut",
         body="189 days in orbit for two of the three crew. 21:21 UTC landing.",
         src="Xinhua · CMSA · RTHK", call="LANDED 21:21 UTC", scene="shenzhou"),
    dict(n=5, place="Bern", region="Europe", topic="REFERENDUM", badge="OFFICIAL",
         head="Swiss voters ease limits on arms exports",
         body="54.3% yes in the national referendum. 11:00 UTC polls close.",
         src="swissinfo · AFP", call="54.3% YES", scene="bern"),
    dict(n=6, place="Jerusalem", region="Middle East", topic="SECURITY", badge="OFFICIAL",
         head="Israel backs pilot deployment of Gaza stabilisation force",
         body="Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
         src="France 24 · CNBC · Arab News", call="PILOT APPROVED", scene="jerusalem"),
    dict(n=7, place="Kohlu, Pakistan", region="South Asia", topic="ATTACK", badge="CONFIRMED",
         head="Gunmen kill 11 coal miners in Balochistan",
         body="11 dead, taken from two trucks, police say. Sun 29 Nov.",
         src="Reuters · Dawn · Arab News", call="11 MINERS KILLED", scene="kohlu"),
    dict(n=8, place="West Kordofan, Sudan", region="Africa", topic="CONFLICT", badge="REPORTED",
         head="Drone strikes kill 14 civilians in Sudan",
         body="14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
         src="AFP · Sudan Tribune", call="14 KILLED", scene="sudan"),
    dict(n=9, place="Crete, Greece", region="Europe", topic="MIGRATION", badge="OFFICIAL",
         head="Crete sees 2,027 migrant arrivals in one day",
         body="2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
         src="Kathimerini · AA · Greek Herald", call="2,027 ARRIVALS", scene="crete"),
    dict(n=10, place="Shariatpur, Bangladesh", region="South Asia", topic="UNREST", badge="CONFIRMED",
         head="Lockdown clashes kill 2 in Bangladesh",
         body="2 dead as Awami League lockdown begins. Sun 29 Nov.",
         src="Dhaka Tribune · TBS · ANI", call="2 KILLED", scene="bangladesh"),
    dict(n=11, place="Bologna, Italy", region="Europe", topic="SPORT", badge="OFFICIAL",
         head="Italy beat Spain to win a 4th straight Davis Cup",
         body="Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
         src="ITF · Tennis Majors", call="ITALY 2-1 SPAIN", scene="bologna"),
    dict(n=12, place="Quito, Ecuador", region="Latin America", topic="ELECTION", badge="CONFIRMED",
         head="Ecuador votes early for mayors; Quito mayor Mu\u00f1oz leads",
         body="39.9% for Mu\u00f1oz; 79% of tallies counted. 22:00 UTC polls close.",
         src="Primicias · Vistazo · Extra", call="PARTIAL COUNT", scene="quito"),
    dict(n=13, place="Cape Canaveral, USA", region="North America", topic="SPACE", badge="OFFICIAL",
         head="SpaceX launches Cygnus XL cargo ship to the ISS",
         body="About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
         src="NASA · SpaceX · Space.com", call="LAUNCHED 15:47 UTC", scene="cygnus"),
]

BRIEFS = [
    (14, "Kyiv:", "101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine:", "Russian strikes kill at least 3", "AP"),
    (16, "Moscow:", "says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia:", "drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania:", "second day of street clashes", "Euronews"),
    (19, "Moldova:", "Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican:", "Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football:", "Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby:", "France beat South Africa 40-34", "AP"),
    (23, "MotoGP:", "Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess:", "Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel:", "Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh:", "says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan:", "to send troops to Saudi Arabia", "AP"),
    (28, "Gulf:", "US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran:", "says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan:", "church attack toll rises to 10", "Petra"),
    (31, "OPEC+:", "puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1:", "Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan:", "council elections, 58.6% turnout", "CEC"),
    (34, "Libya:", "recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria:", "FLN leads local election results", "ANIE"),
    (36, "DR Congo:", "Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi:", "building collapse toll rises to 16", "Dawn"),
    (38, "India:", "highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul:", "Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China:", "rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket:", "NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States:", "storms delay over 5,000 flights", "AP"),
    (43, "Skiing:", "Shiffrin's 100th slalom podium", "AP"),
]

KPIS = [
    ("186", "SEATS — SPAIN'S RIGHT WINS", "of 350 · majority is 176"),
    ("3", "TANKERS HIT IN HORMUZ", "Iran's Guards say — CLAIM"),
    ("1,246", "DRONES CLAIMED DOWNED", "by Kyiv and Moscow, both sides"),
    ("2,027", "ARRIVALS IN CRETE IN A DAY", "most this year, minister says"),
    ("54.3%", "YES — SWISS ARMS VOTE", "national referendum result"),
    ("6,000", "EBOLA DEATHS IN DR CONGO", "toll passes 6,000, AFP"),
]

PILLS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5), ("South Asia", 4),
         ("Africa", 4), ("North America", 3), ("East Asia", 2), ("Asia-Pacific", 1),
         ("Latin America", 1), ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

UTC_ITEMS = [("08:00", "Zelensky ceasefire offer"), ("11:00", "Swiss polls shut"),
             ("15:47", "Cygnus launch"), ("19:00", "Spain polls shut"),
             ("21:21", "Shenzhou lands"), ("22:00", "Italy win Davis Cup")]

MAP_PINS = [(1, 0.42, 0.34), (2, 0.66, 0.46), (3, 0.58, 0.20), (4, 0.83, 0.30),
            (5, 0.47, 0.24), (6, 0.62, 0.44), (7, 0.72, 0.42), (8, 0.55, 0.58),
            (9, 0.53, 0.40), (10, 0.77, 0.52), (11, 0.52, 0.30), (12, 0.15, 0.60),
            (13, 0.21, 0.40)]


def chip(d, x, y, s, fnt, fill, fg=(255, 255, 255)):
    w = d.textlength(s, font=fnt) + 10
    rrect(d, [x, y, x + w, y + 15], fill=fill, radius=3)
    d.text((x + 5, y + 2), s, font=fnt, fill=fg)
    return w


def draw_card(d, c, x, y, w, h):
    rrect(d, [x, y, x + w, y + h], fill=CREAM, outline=LINE, width=1, radius=3)
    scene(d, [x + 1, y + 1, x + w - 1, y + 34], c["scene"])
    d.ellipse([x + 5, y + 4, x + 27, y + 26], fill=NAVY)
    ns = str(c["n"])
    tw = d.textlength(ns, font=font(12, True))
    d.text((x + 16 - tw / 2, y + 7), ns, font=font(12, True), fill=(255, 255, 255))
    cw = d.textlength(c["call"], font=font(9, True)) + 10
    rrect(d, [x + w - cw - 5, y + 4, x + w - 5, y + 19], fill=(17, 24, 39), radius=3)
    d.text((x + w - cw, y + 6), c["call"], font=font(9, True), fill=(255, 255, 255))
    kx = x + 6
    kick = f"{c['region'].upper()} · {c['place'].upper()} · {c['topic']}"
    text(d, (kx, y + 37), kick, font(8, True), RED_DK)
    hl = wrap(c["head"], font(12, True), w - 12, d)
    yy = y + 48
    for ln in hl[:2]:
        text(d, (kx, yy), ln, font(12, True))
        yy += 13
    bl = wrap(c["body"], font(9), w - 12, d)
    yy = y + 75
    for ln in bl[:2]:
        text(d, (kx, yy), ln, font(9), (60, 64, 72))
        yy += 10
    bf = BADGE_FILL[c["badge"]]
    bw = d.textlength(c["badge"], font=font(8, True)) + 8
    src = f"Sun 29 Nov · {c['src']}"
    maxw = w - bw - 18
    while d.textlength(src, font=font(8)) > maxw and len(src) > 4:
        src = src[:-4] + "…"
    text(d, (kx, y + h - 11), src, font(8), GRAY)
    rrect(d, [x + w - bw - 5, y + h - 13, x + w - 5, y + h - 2], fill=bf, radius=2)
    d.text((x + w - bw, y + h - 12), c["badge"], font=font(8, True), fill=(255, 255, 255))


def draw_map(d, x, y, w, h):
    rrect(d, [x, y, x + w, y + h], fill=(232, 240, 246), outline=LINE, width=1, radius=3)
    text(d, (x + 6, y + 5), "WHERE IT HAPPENED", font(10, True), NAVY)
    text(d, (x + 6, y + 18), "pins = picture numbers", font(8), GRAY)
    mx, my, mw, mh = x + 4, y + 32, w - 8, 108
    d.rectangle([mx, my, mx + mw, my + mh], fill=SEA)
    # rough continents
    d.ellipse([mx + 4, my + 14, mx + 52, my + 52], fill=SAND)          # N America
    d.ellipse([mx + 34, my + 58, mx + 62, my + 96], fill=SAND)         # S America
    d.ellipse([mx + 88, my + 6, mx + 128, my + 40], fill=SAND)         # Europe
    d.ellipse([mx + 92, my + 40, mx + 126, my + 86], fill=SAND)        # Africa
    d.ellipse([mx + 128, my + 8, mx + 188, my + 70], fill=SAND)        # Asia
    d.ellipse([mx + 158, my + 78, mx + 184, my + 96], fill=SAND)       # Oceania
    for n, fx, fy in MAP_PINS:
        px, py = mx + fx * mw, my + fy * mh
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=1)
        ns = str(n)
        tw = d.textlength(ns, font=font(7, True))
        d.text((px - tw / 2, py - 5), ns, font=font(7, True), fill=(255, 255, 255))
    leg = ["1 Madrid · 2 Hormuz · 3 Kyiv · 4 Inner Mongolia",
           "5 Bern · 6 Jerusalem · 7 Kohlu · 8 W. Kordofan",
           "9 Crete · 10 Shariatpur · 11 Bologna",
           "12 Quito · 13 Cape Canaveral"]
    ly = my + mh + 6
    for ln in leg:
        text(d, (x + 6, ly), ln, font(8), (60, 64, 72))
        ly += 11


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # utility bar
    d.rectangle([0, 0, W, 20], fill=NAVY)
    text(d, (8, 4), "THE WORLD IN ONE DAY", font(10, True), (255, 255, 255))
    rt = "43 STORIES · 12 REGIONS · 13 DRAWN SCENES"
    text(d, (W - 8 - d.textlength(rt, font=font(10, True)), 4), rt, font(10, True), (255, 255, 255))
    # masthead
    title = "Sunday 29 November 2026"
    tw = d.textlength(title, font=font(40, True, serif=True))
    d.text(((W - tw) / 2, 24), title, font=font(40, True, serif=True), fill=NAVY)
    deck = "Spain swings right, Iran claims 3 tankers hit Hormuz mines, Zelensky offers a front-line ceasefire"
    tw = d.textlength(deck, font=font(15, False, serif=True))
    d.text(((W - tw) / 2, 66), deck, font=font(15, False, serif=True), fill=(120, 40, 30))
    # UTC strip
    d.rectangle([0, 88, W, 106], fill=(238, 232, 218))
    x = 8
    text(d, (x, 92), "SUNDAY IN UTC", font(10, True), NAVY)
    x += d.textlength("SUNDAY IN UTC", font=font(10, True)) + 10
    for i, (t, s) in enumerate(UTC_ITEMS):
        text(d, (x, 92), t, font(10, True), RED)
        x += d.textlength(t, font=font(10, True)) + 4
        text(d, (x, 92), s, font(10), INK)
        x += d.textlength(s, font=font(10)) + 4
        if i < len(UTC_ITEMS) - 1:
            text(d, (x, 92), "·", font(10, True), GRAY)
            x += 10
    # region pills — auto-fit: shrink font until the row fits
    py = 110
    for psize in (10, 9, 8, 7):
        pf = font(psize, True)
        widths = [d.textlength(f"{n} {v}", font=pf) + 14 for n, v in PILLS]
        total = sum(widths) + 5 * (len(PILLS) - 1)
        if total <= 1000:
            break
    x = (W - total) / 2
    for (n, v), pw in zip(PILLS, widths):
        rrect(d, [x, py, x + pw, py + 16], fill=CREAM, outline=NAVY, width=1, radius=8)
        text(d, (x + 7, py + 3), f"{n} {v}", pf, NAVY)
        x += pw + 5
    # ---- hero row
    hy, hh = 132, 198
    hx, hw = 8, 396
    rrect(d, [hx, hy, hx + hw, hy + hh], fill=CREAM, outline=LINE, width=1, radius=3)
    scene(d, [hx + 1, hy + 1, hx + hw - 1, hy + 78], "spain")
    d.ellipse([hx + 5, hy + 5, hx + 27, hy + 27], fill=NAVY)
    d.text((hx + 13, hy + 8), "1", font=font(12, True), fill=(255, 255, 255))
    cw = d.textlength("TURNOUT 79%+", font=font(9, True)) + 10
    rrect(d, [hx + hw - cw - 5, hy + 5, hx + hw - 5, hy + 20], fill=(17, 24, 39), radius=3)
    d.text((hx + hw - cw, hy + 7), "TURNOUT 79%+", font=font(9, True), fill=(255, 255, 255))
    text(d, (hx + 8, hy + 82), "MADRID · EUROPE · ELECTION", font(9, True), RED_DK)
    bw2 = d.textlength("OFFICIAL", font=font(8, True)) + 8
    rrect(d, [hx + hw - bw2 - 6, hy + 80, hx + hw - 6, hy + 92], fill=NAVY, radius=2)
    d.text((hx + hw - bw2 - 1, hy + 81), "OFFICIAL", font=font(8, True), fill=(255, 255, 255))
    hl = wrap("Spain's right wins 186 of 350 seats; Sánchez concedes", font(19, True), hw - 16, d)
    yy = hy + 95
    for ln in hl[:3]:
        text(d, (hx + 8, yy), ln, font(19, True))
        yy += 22
    # seat bar
    segs = [("PP 132", 132, BLUE), ("UPN 2", 2, NAVY2), ("Vox 52", 52, GREEN),
            ("Others 48", 48, (120, 120, 120)), ("PSOE 116", 116, RED)]
    bx, bw = hx + 8, hw - 16
    sx = bx
    for label, v, col in segs:
        sw = bw * v / 350
        d.rectangle([sx, yy + 2, sx + sw, yy + 12], fill=col)
        sx += sw
    yy += 16
    for ln in ["PP 132 + UPN 2 · Vox 52 · Others 48 · PSOE 116",
               "PP + ally UPN + Vox = 186 of 350; majority is 176"]:
        text(d, (hx + 8, yy), ln, font(8), (60, 64, 72))
        yy += 11
    bl = wrap("WHY IT MATTERS: Ends Sánchez's 8 years in power. PP and Vox together pass the 176-seat majority; Congress meets 23 Dec. 19:00 UTC polls close. Interior Ministry · RTÉ · CNN · France 24.",
              font(9), hw - 16, d)
    for ln in bl[:2]:
        text(d, (hx + 8, yy), ln, font(9), INK)
        yy += 10
    # (OFFICIAL badge sits on the kicker row, top right — no bottom badge)
    # ---- KPI grid (60% of hero row)
    kx, kw = 412, 604
    kh = "THE DAY IN NUMBERS"
    rrect(d, [kx, hy, kx + kw, hy + hh], fill=(255, 255, 255), outline=LINE, width=1, radius=3)
    d.rectangle([kx + 1, hy + 1, kx + kw - 1, hy + 21], fill=NAVY)
    text(d, (kx + 8, hy + 5), kh, font(10, True), (255, 255, 255))
    text(d, (kx + kw - 8 - d.textlength("6 NUMBERS THAT MADE SUNDAY", font=font(9, True)), hy + 6),
         "6 NUMBERS THAT MADE SUNDAY", font(9, True), (200, 210, 225))
    cw3, ch2 = (kw - 4) // 3, (hh - 24) // 2
    kpi_bg = [(238, 240, 248), (248, 238, 232), (232, 244, 238),
              (248, 240, 220), (240, 232, 240), (232, 240, 244)]
    for i, (num, lab, sub) in enumerate(KPIS):
        cx = kx + 2 + (i % 3) * cw3
        cy = hy + 23 + (i // 3) * ch2
        rrect(d, [cx, cy, cx + cw3 - 2, cy + ch2 - 2], fill=kpi_bg[i], radius=3)
        nf = font(34, True)
        nw = d.textlength(num, font=nf)
        d.text((cx + (cw3 - 2 - nw) / 2, cy + 6), num, font=nf, fill=NAVY)
        lw = d.textlength(lab, font=font(9, True))
        d.text((cx + (cw3 - 2 - lw) / 2, cy + 44), lab, font=font(9, True), fill=INK)
        sw = d.textlength(sub, font=font(8))
        d.text((cx + (cw3 - 2 - sw) / 2, cy + 58), sub, font=font(8), fill=GRAY)
    # ---- cards 2-13, 4+4+4
    cw4, ch4 = 247, 106
    gx, gy = 8, 336
    for i, c in enumerate(CARDS):
        cx = gx + (i % 4) * (cw4 + 6)
        cy = gy + (i // 4) * (ch4 + 6)
        draw_card(d, c, cx, cy, cw4, ch4)
    # ---- ALSO
    ay = 676
    d.rectangle([0, ay, W, ay + 2], fill=NAVY)
    text(d, (8, ay + 6), "ALSO ON SUNDAY 29 NOVEMBER", font(11, True), NAVY)
    text(d, (8 + d.textlength("ALSO ON SUNDAY 29 NOVEMBER", font=font(11, True)) + 8, ay + 7),
         "30 more stories, each with its source", font(10), GRAY)
    by = ay + 26
    for col in range(2):
        bx = 8 + col * 400
        for j in range(15):
            n, lead, txt, src = BRIEFS[col * 15 + j]
            yy = by + j * 13
            s1 = f"{n} {lead} "
            text(d, (bx, yy), s1, font(10, True), INK)
            x1 = bx + d.textlength(s1, font=font(10, True))
            text(d, (x1, yy), txt, font(10), INK)
            x2 = x1 + d.textlength(txt, font=font(10))
            text(d, (x2 + 3, yy), f"({src})", font(9), GRAY)
    draw_map(d, 812, ay + 2, 204, 202)
    # ---- DATE CHECK
    dy = 902
    rrect(d, [8, dy, W - 8, dy + 40], fill=(255, 245, 245), outline=RED, width=2, radius=3)
    d.rectangle([14, dy + 4, 14 + d.textlength("DATE CHECK", font=font(10, True)) + 10, dy + 19], fill=RED)
    text(d, (19, dy + 5), "DATE CHECK", font(10, True), (255, 255, 255))
    text(d, (14 + d.textlength("DATE CHECK", font=font(10, True)) + 20, dy + 5),
         "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes · Kunar blast · Myanmar air strikes · LA quake · Libertadores final · Falklands ruling.",
         font(10), INK)
    text(d, (14, dy + 22), "Not yet happened — Mon 30: Duterte ICC trial opens.",
         font(10), INK)
    # ---- footer HOW SURE
    fy = 948
    d.rectangle([0, fy, W, fy + 2], fill=NAVY)
    text(d, (8, fy + 8), "HOW SURE ARE WE?", font(10, True), NAVY)
    lx = 8 + d.textlength("HOW SURE ARE WE? ", font=font(10, True)) + 6
    text(d, (lx, fy + 8),
         "OFFICIAL — an authority's word · CONFIRMED — 2+ outlets · REPORTED — witnesses or one outlet · CLAIM — one side, unverified.",
         font(10), INK)
    text(d, (8, fy + 24), "Times are UTC. “Sun 29 Nov” = hour not reported · all scenes are drawn · Sources named on each story · 43 stories · 12 regions.",
         font(9), GRAY)
    text(d, (8, fy + 38), "Sunday 29 November 2026 — the world in one day. Drawn from the day's reporting; claims shown as claims.",
         font(9), GRAY)
    out = os.environ.get("NEWS29_OUT", "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

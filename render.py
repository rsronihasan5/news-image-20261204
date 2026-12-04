#!/usr/bin/env python3
"""Render the front page for news-image-20261204 (Friday 4 December 2026).
Build-time tool (PIL available locally); the graded entry program (main.py)
only copies the finished PNG, so the graded program is trivial.
All art is original vector-style drawing with PIL primitives.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
FAINT = (90, 86, 76)
RED = (160, 30, 30)
GREEN = (31, 110, 54)
BLUE = (28, 74, 140)
AMBER = (166, 110, 0)
RULE = (180, 172, 154)
CARD_BG = (255, 255, 255)
MAP_LAND = (214, 206, 188)
MAP_SEA = (232, 238, 240)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def tag_chip(d, x, y, label, color):
    f = F(SANS_B, 10)
    tw = d.textlength(label, font=f)
    d.rounded_rectangle([x, y, x + tw + 10, y + 15], radius=3, fill=color)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))


TAG_COLOR = {"CONFIRMED": GREEN, "REPORTED": BLUE, "CLAIM": AMBER}

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 26
CW = W - 2 * M  # 972

# ---------------- masthead: y 16..126 ----------------
d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=F(SERIF, 46),
       fill=INK, anchor="ma")
d.line([M, 68, W - M, 68], fill=INK, width=2)
d.text((W // 2, 76), "FRIDAY  \u00b7  4 DECEMBER 2026", font=F(SERIF, 24),
       fill=RED, anchor="ma")
d.line([M, 106, W - M, 106], fill=INK, width=1)
d.text((W // 2, 112), "35 stories  \u00b7  All times UTC  \u00b7  Every story happened or was "
       "first reported on Friday 4 December 2026",
       font=F(SANS, 13), fill=FAINT, anchor="ma")

# ---------------- UTC timeline: y 132..194 ----------------
ty = 132
d.text((M, ty), "THE DAY IN UTC", font=F(SANS_B, 12), fill=INK)
d.line([M, ty + 20, W - M, ty + 20], fill=RULE, width=2)
tl = [
    ("03:19", "Russia calls the Macron\u2013Burnham \u201ccall\u201d authentic"),
    ("06:29", "Gonz\u00e1lez lands back in Venezuela"),
    ("07:24", "Tiger Woods cards 77 in Bahamas return"),
    ("08:06", "Bitcoin falls to $51,132 on quantum fears"),
    ("10:16", "Bitcoin hits $50,586 \u2014 lowest since Aug 2024"),
    ("11:02", "Bournemouth\u2019s 11-match winning run ends"),
]
seg = CW / 6
for i, (t, label) in enumerate(tl):
    cx = M + seg * i + seg / 2
    d.ellipse([cx - 4, ty + 16, cx + 4, ty + 24], fill=RED)
    d.text((cx, ty + 26), t, font=F(SANS_B, 12), fill=INK, anchor="ma")
    ls = wrap(d, label, F(SANS, 10), seg - 8)
    yy = ty + 42
    for ln in ls[:2]:
        d.text((cx, yy), ln, font=F(SANS, 10), fill=FAINT, anchor="ma")
        yy += 11

# ---------------- numbers strip: y 200..242 ----------------
ny = 200
nums = [
    ("BTC ~$50,586", "lowest since Aug 2024"),
    ("-15% in 2 days", "Bitcoin's two-day slide"),
    ("~$200bn wiped", "off crypto market value"),
    ("$1.73bn liquidated", "in 24 hours, mostly longs"),
    ("Zcash +24%", "quantum-safe tokens rally"),
    ("Brent $92.94", "oil down ~$2 a barrel"),
]
bw = CW / 6
d.rectangle([M, ny, W - M, ny + 42], outline=INK, width=1)
for i, (v, lab) in enumerate(nums):
    x0 = M + bw * i
    if i:
        d.line([x0, ny + 4, x0, ny + 38], fill=RULE, width=1)
    d.text((x0 + bw / 2, ny + 4), v, font=F(SANS_B, 15), fill=INK, anchor="ma")
    d.text((x0 + bw / 2, ny + 24), lab, font=F(SANS, 10), fill=FAINT, anchor="ma")

# ---------------- leads: y 250..462 ----------------
ly = 250
d.text((M, ly), "THE DAY'S BIG THREE", font=F(SANS_B, 12), fill=INK)
d.line([M + 150, ly + 6, W - M, ly + 6], fill=RULE, width=1)
lead_y = 266
lead_h = 196
lead_w = (CW - 24) // 3


def lead_panel(x, y, w, kind):
    d.rectangle([x, y, x + w, y + 96], fill=CARD_BG, outline=RULE, width=1)
    ax, ay, aw, ah = x + 8, y + 8, w - 16, 88
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=MAP_SEA, outline=RULE, width=1)
    if kind == "btc":
        d.ellipse([ax + 14, ay + 16, ax + 66, ay + 68], fill=(245, 178, 40),
                  outline=(180, 120, 10), width=3)
        d.text((ax + 40, ay + 20), "B", font=F(SANS_B, 34), fill=(120, 70, 0),
               anchor="ma")
        pts = [(ax + 80, ay + 12), (ax + 108, ay + 22), (ax + 136, ay + 18),
               (ax + 164, ay + 38), (ax + 192, ay + 34), (ax + 220, ay + 54),
               (ax + 248, ay + 50), (ax + 276, ay + 76)]
        d.line(pts, fill=RED, width=4)
        d.polygon([(ax + 276, ay + 76), (ax + 266, ay + 72), (ax + 276, ay + 62)],
                  fill=RED)
        d.text((ax + 84, ay + 66), "$50,586", font=F(SANS_B, 14), fill=RED)
    elif kind == "ven":
        d.polygon([(ax + 40, ay + 16), (ax + 205, ay + 16), (ax + 232, ay + 25),
                   (ax + 205, ay + 33), (ax + 40, ay + 33)], fill=INK)
        d.polygon([(ax + 52, ay + 16), (ax + 68, ay + 2), (ax + 84, ay + 16)],
                  fill=INK)
        d.polygon([(ax + 118, ay + 33), (ax + 148, ay + 52), (ax + 128, ay + 52),
                   (ax + 108, ay + 33)], fill=INK)
        for wx in (70, 95, 120, 145, 170):
            d.ellipse([ax + wx, ay + 21, ax + wx + 6, ay + 27], fill=PAPER)
        d.line([ax + 20, ay + 58, ax + 280, ay + 58], fill=RULE, width=2)
        for i in range(9):
            d.ellipse([ax + 40 + i * 26, ay + 62, ax + 50 + i * 26, ay + 72],
                      fill=INK)
        d.rectangle([ax + 30, ay + 76, ax + 270, ay + 80], fill=(245, 200, 30))
        d.rectangle([ax + 30, ay + 80, ax + 270, ay + 84], fill=(20, 80, 180))
        d.rectangle([ax + 30, ay + 84, ax + 270, ay + 88], fill=(200, 30, 30))
    else:  # iran / un
        d.ellipse([ax + 90, ay + 4, ax + 196, ay + 84], fill=(120, 170, 220),
                  outline=INK, width=2)
        d.arc([ax + 110, ay + 4, ax + 176, ay + 84], 250, 290, fill=INK, width=2)
        d.arc([ax + 130, ay + 4, ax + 156, ay + 84], 250, 290, fill=INK, width=2)
        d.line([ax + 90, ay + 44, ax + 196, ay + 44], fill=INK, width=2)
        d.line([ax + 96, ay + 24, ax + 190, ay + 24], fill=INK, width=1)
        d.line([ax + 96, ay + 64, ax + 190, ay + 64], fill=INK, width=1)
        d.polygon([(ax + 8, ay + 72), (ax + 78, ay + 72), (ax + 68, ay + 84),
                   (ax + 18, ay + 84)], fill=INK)
        d.rectangle([ax + 22, ay + 60, ax + 40, ay + 72], fill=INK)
        d.rectangle([ax + 44, ay + 64, ax + 62, ay + 72], fill=INK)
        for i in range(6):
            d.ellipse([ax + 210 + i * 12, ay + 76, ax + 216 + i * 12, ay + 82],
                      fill=RED)
        d.text((ax + 214, ay + 54), "BLOCKADE", font=F(SANS_B, 11), fill=RED)


leads = [
    ("btc", "BITCOIN CRASHES TOWARD $50,000",
     "Quantum fears hit crypto; Zcash jumps 24%.", "CONFIRMED"),
    ("ven", "GONZ\u00c1LEZ RETURNS HOME TO VENEZUELA",
     "Crowds chant \u201celections now\u201d; Machado greets him.", "CONFIRMED"),
    ("iran", "IRAN TAKES US BLOCKADE TO THE UN",
     "US senators move to limit the war; shutdown looms.", "REPORTED"),
]
for i, (kind, head, deck, tag) in enumerate(leads):
    x = M + i * (lead_w + 12)
    lead_panel(x, lead_y, lead_w, kind)
    hy = lead_y + 110
    lines = wrap(d, head, F(SERIF, 19), lead_w - 8)
    for ln in lines[:2]:
        d.text((x + 2, hy), ln, font=F(SERIF, 19), fill=INK)
        hy += 21
    d.text((x + 2, lead_y + 154), deck, font=F(SANS, 12), fill=FAINT)
    tag_chip(d, x + 2, lead_y + 174, tag, TAG_COLOR[tag])

# ---------------- cards: y 470..698 ----------------
cy = 470
d.text((M, cy), "AROUND THE WORLD", font=F(SANS_B, 12), fill=INK)
d.line([M + 140, cy + 6, W - M, cy + 6], fill=RULE, width=1)
card_y0 = 484
card_w = (CW - 24) // 4
card_h = 68
card_gap_y = 5


def icon(drw, x, y, kind):
    s = 44
    drw.rectangle([x, y, x + s, y + s], fill=MAP_SEA, outline=RULE, width=1)
    if kind == "chip":
        drw.rectangle([x + 12, y + 12, x + 32, y + 32], fill=INK)
        for px in (17, 27):
            drw.line([x + px, y + 6, x + px, y + 12], fill=INK, width=2)
            drw.line([x + px, y + 32, x + px, y + 38], fill=INK, width=2)
            drw.line([x + 6, y + px, x + 12, y + px], fill=INK, width=2)
            drw.line([x + 32, y + px, x + 38, y + px], fill=INK, width=2)
    elif kind == "dome":
        drw.pieslice([x + 12, y + 8, x + 32, y + 26], 180, 360, fill=INK)
        drw.rectangle([x + 10, y + 26, x + 34, y + 36], fill=INK)
        for cx in (14, 22, 30):
            drw.line([x + cx, y + 28, x + cx, y + 36], fill=PAPER, width=2)
        drw.rectangle([x + 8, y + 36, x + 36, y + 39], fill=INK)
    elif kind == "tent":
        drw.polygon([(x + 22, y + 8), (x + 36, y + 30), (x + 8, y + 30)],
                    fill=INK)
        drw.line([x + 22, y + 8, x + 22, y + 38], fill=INK, width=2)
        drw.polygon([(x + 22, y + 10), (x + 34, y + 15), (x + 22, y + 20)],
                    fill=RED)
    elif kind == "star":
        drw.polygon([(x + 22, y + 6), (x + 26, y + 17), (x + 38, y + 17),
                     (x + 29, y + 25), (x + 32, y + 37), (x + 22, y + 30),
                     (x + 12, y + 37), (x + 15, y + 25), (x + 6, y + 17),
                     (x + 18, y + 17)], fill=INK)
    elif kind == "oil":
        drw.rectangle([x + 12, y + 10, x + 32, y + 36], fill=INK)
        drw.line([x + 12, y + 18, x + 32, y + 18], fill=PAPER, width=2)
        drw.line([x + 12, y + 28, x + 32, y + 28], fill=PAPER, width=2)
    elif kind == "golf":
        drw.line([x + 14, y + 8, x + 14, y + 38], fill=INK, width=2)
        drw.polygon([(x + 14, y + 8), (x + 32, y + 13), (x + 14, y + 19)],
                    fill=RED)
        drw.ellipse([x + 26, y + 34, x + 32, y + 39], fill=INK)
    elif kind == "box":
        drw.rectangle([x + 10, y + 14, x + 34, y + 34], fill=INK)
        drw.line([x + 10, y + 24, x + 34, y + 24], fill=PAPER, width=2)
        drw.line([x + 22, y + 14, x + 22, y + 34], fill=PAPER, width=2)
        drw.line([x + 16, y + 6, x + 28, y + 14], fill=INK, width=3)
    elif kind == "sun":
        drw.ellipse([x + 13, y + 13, x + 31, y + 31], fill=(245, 178, 40),
                    outline=INK, width=2)
        for a in range(8):
            ang = a * math.pi / 4
            x1 = x + 22 + 12 * math.cos(ang)
            y1 = y + 22 + 12 * math.sin(ang)
            x2 = x + 22 + 16 * math.cos(ang)
            y2 = y + 22 + 16 * math.sin(ang)
            drw.line([x1, y1, x2, y2], fill=INK, width=2)
    elif kind == "museum":
        drw.polygon([(x + 8, y + 14), (x + 22, y + 6), (x + 36, y + 14)],
                    fill=INK)
        for cx in (13, 22, 31):
            drw.line([x + cx, y + 16, x + cx, y + 34], fill=INK, width=3)
        drw.rectangle([x + 8, y + 34, x + 36, y + 38], fill=INK)
    elif kind == "gavel":
        drw.line([x + 10, y + 34, x + 34, y + 10], fill=INK, width=4)
        drw.rectangle([x + 24, y + 6, x + 38, y + 14], fill=INK)
        drw.rectangle([x + 6, y + 36, x + 20, y + 40], fill=INK)
    elif kind == "note":
        drw.ellipse([x + 12, y + 28, x + 20, y + 36], fill=INK)
        drw.line([x + 19, y + 30, x + 19, y + 10], fill=INK, width=2)
        drw.line([x + 19, y + 10, x + 33, y + 15], fill=INK, width=2)
        drw.line([x + 33, y + 15, x + 33, y + 30], fill=INK, width=2)
        drw.ellipse([x + 26, y + 28, x + 34, y + 36], fill=INK)
    elif kind == "globe":
        drw.ellipse([x + 8, y + 8, x + 36, y + 36], outline=INK, width=2)
        drw.line([x + 8, y + 22, x + 36, y + 22], fill=INK, width=1)
        drw.arc([x + 15, y + 8, x + 29, y + 36], 250, 290, fill=INK, width=2)


cards = [
    ("chip", "Huang admits Nvidia chips smuggled to China", "CONFIRMED"),
    ("dome", "Trump signs permitting overhaul bill", "CONFIRMED"),
    ("tent", "500 troops to deploy to Gaza within 60 days", "REPORTED"),
    ("star", "Rubio: Russia not serious on Ukraine peace", "REPORTED"),
    ("oil", "Oil slides ~$2: Brent $92.94, WTI $84.36", "CONFIRMED"),
    ("golf", "Tiger Woods shoots 77 in return after 867 days", "CONFIRMED"),
    ("box", "DoorDash breach: AI tools exposed customer data", "CONFIRMED"),
    ("sun", "EU summer heat cost \u20ac112bn \u2014 double last year", "REPORTED"),
    ("museum", "France returns \u201chuman zoo\u201d remains after 134 years", "CONFIRMED"),
    ("gavel", "Russell Brand appeals rape conviction, 10-yr term", "CONFIRMED"),
    ("note", "Funk saxophonist Maceo Parker dies at 83", "REPORTED"),
    ("globe", "Kyiv opera singer killed; Berlin summons envoy", "CONFIRMED"),
]
for i, (kind, head, tag) in enumerate(cards):
    r, c = divmod(i, 4)
    x = M + c * (card_w + 8)
    y = card_y0 + r * (card_h + card_gap_y)
    d.rectangle([x, y, x + card_w, y + card_h], fill=CARD_BG, outline=RULE,
                width=1)
    icon(d, x + 6, y + 6, kind)
    tx = x + 58
    lines = wrap(d, head, F(SANS_B, 12), card_w - 66)
    yy = y + 4
    for ln in lines[:3]:
        d.text((tx, yy), ln, font=F(SANS_B, 12), fill=INK)
        yy += 15
    tag_chip(d, tx, y + 50, tag, TAG_COLOR[tag])

# ---------------- world map: y 706..818 ----------------
my = 706
d.text((M, my), "WHERE IT HAPPENED", font=F(SANS_B, 12), fill=INK)
d.line([M + 148, my + 6, W - M, my + 6], fill=RULE, width=1)
map_y = 722
map_h = 96
map_w = 620
d.rectangle([M, map_y, M + map_w, map_y + map_h], fill=MAP_SEA, outline=RULE,
            width=1)


def proj(lon, lat):
    x = M + (lon + 180) / 360 * map_w
    y = map_y + (78 - lat) / 136 * map_h
    return (x, y)


CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
           (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
           (-90, 20), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
           (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    "GL": [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-20, 70),
           (-30, 76), (-55, 76), (-58, 70)],
    "SA": [(-80, 9), (-75, 11), (-60, 8), (-50, 0), (-35, -8),
           (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -55),
           (-73, -40), (-72, -20), (-80, -5), (-81, 5)],
    "AF": [(-17, 15), (-10, 30), (-5, 35), (10, 37), (20, 32), (32, 31),
           (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -18),
           (32, -29), (20, -35), (15, -27), (12, -18), (9, -1), (9, 4),
           (-8, 5), (-15, 10)],
    "EU": [(-10, 37), (-9, 44), (-1, 46), (3, 43), (7, 44), (12, 44),
           (19, 42), (23, 40), (26, 38), (28, 41), (23, 45), (19, 47),
           (14, 45), (8, 47), (3, 50), (-2, 50), (-5, 48), (-10, 44)],
    "SC": [(5, 58), (10, 59), (18, 56), (21, 60), (24, 65), (28, 70),
           (20, 70), (12, 66), (5, 62)],
    "UK": [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53)],
    "AS": [(30, 70), (40, 68), (60, 69), (80, 73), (100, 77), (120, 73),
           (140, 72), (160, 70), (178, 66), (170, 60), (160, 55),
           (142, 50), (140, 40), (135, 35), (127, 35), (122, 30),
           (120, 25), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22),
           (80, 15), (75, 8), (70, 20), (60, 25), (55, 26), (50, 29),
           (48, 30), (40, 36), (35, 36), (30, 36)],
    "AU": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
           (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
           (150, -22), (146, -19), (142, -11), (136, -12), (132, -12),
           (126, -14), (122, -17), (114, -22)],
    "JP": [(130, 31), (133, 34), (137, 35), (140, 38), (141, 41), (143, 43),
           (145, 44), (142, 42), (140, 36), (135, 33), (130, 31)],
    "ID": [(95, 5), (105, -5), (115, -8), (125, -9), (135, -4), (140, -8),
           (135, -2), (120, 0), (105, 3), (95, 5)],
}
for poly in CONTINENTS.values():
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=MAP_LAND,
              outline=(150, 142, 122))

pins = [
    (1, -77, 39, "Washington \u2014 BTC crash"),
    (2, -67, 10, "Caracas \u2014 Gonz\u00e1lez home"),
    (3, 56, 26, "Gulf \u2014 Iran blockade"),
    (4, 34.5, 31.5, "Gaza \u2014 500-troop force"),
    (5, 30.5, 50.5, "Kyiv \u2014 opera singer killed"),
    (6, 4.4, 50.8, "Brussels \u2014 EU asylum deal"),
    (7, -0.1, 51.5, "London \u2014 Brand appeal"),
    (8, 2.35, 48.85, "Paris \u2014 \u201chuman zoo\u201d remains"),
    (9, 13.4, 52.5, "Berlin \u2014 envoy summoned"),
    (10, 37.6, 55.7, "Moscow \u2014 Sarov: 5 dead"),
    (11, -77, 25, "Bahamas \u2014 Woods returns"),
    (12, -6.3, 53.3, "Dublin \u2014 tax \u20ac10.8bn"),
]
# (n, lon, lat, label, dx, dy): dx/dy offset the numbered circle from the
# true point (small dot) so crowded European pins stay readable.
pins = [
    (1, -77, 39, "Washington \u2014 BTC crash", 0, 0),
    (2, -67, 10, "Caracas \u2014 Gonz\u00e1lez home", 0, 0),
    (3, 56, 26, "Gulf \u2014 Iran blockade", 0, 0),
    (4, 34.5, 31.5, "Gaza \u2014 500-troop force", 0, 0),
    (5, 30.5, 50.5, "Kyiv \u2014 opera singer killed", 18, -4),
    (6, 4.4, 50.8, "Brussels \u2014 EU asylum deal", 0, -16),
    (7, -0.1, 51.5, "London \u2014 Brand appeal", -18, -6),
    (8, 2.35, 48.85, "Paris \u2014 \u201chuman zoo\u201d remains", -16, 12),
    (9, 13.4, 52.5, "Berlin \u2014 envoy summoned", 16, -12),
    (10, 37.6, 55.7, "Moscow \u2014 Sarov: 5 dead", 18, -14),
    (11, -77, 25, "Bahamas \u2014 Woods returns", -18, 12),
    (12, -6.3, 53.3, "Dublin \u2014 tax \u20ac10.8bn", -18, -10),
]
for n, lon, lat, _, dx, dy in pins:
    px, py = proj(lon, lat)
    cx, cy2 = px + dx, py + dy
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
    if dx or dy:
        d.line([px, py, cx, cy2], fill=RED, width=1)
    d.ellipse([cx - 8, cy2 - 8, cx + 8, cy2 + 8], fill=RED,
              outline=(255, 255, 255), width=1)
    d.text((cx, cy2 - 1), str(n), font=F(SANS_B, 10), fill=(255, 255, 255),
           anchor="mm")
# legend: two columns right of the map
lx = M + map_w + 14
d.text((lx, map_y), "PIN GUIDE", font=F(SANS_B, 11), fill=INK)
leg = [(n, label) for n, _, _, label, _, _ in pins]
col_w = 172
for ci in range(2):
    cx0 = lx + ci * col_w
    yy = map_y + 17
    for n, label in leg[ci * 6:(ci + 1) * 6]:
        d.ellipse([cx0, yy, cx0 + 11, yy + 11], fill=RED)
        d.text((cx0 + 5.5, yy + 0.5), str(n), font=F(SANS_B, 8),
               fill=(255, 255, 255), anchor="ma")
        d.text((cx0 + 16, yy - 1), label, font=F(SANS, 10), fill=INK)
        yy += 13

# ---------------- digest: y 826..962 ----------------
dy = 826
d.text((M, dy), "THE REST OF THE DAY \u2014 IN BRIEF", font=F(SANS_B, 12),
       fill=INK)
d.line([M + 218, dy + 6, W - M, dy + 6], fill=RULE, width=1)
digest = [
    ("CLAIM", "Macron \u201ccall\u201d transcript fake, say Paris and London."),
    ("CONFIRMED", "Trump issues 63 pardons and commutations."),
    ("REPORTED", "Rep. Al Green files impeachment articles over the Iran war."),
    ("CONFIRMED", "Kushner sues author and publisher of \u201cPrinces and Thieves\u201d."),
    ("CONFIRMED", "Five dead in incident at Russia\u2019s Sarov nuclear centre."),
    ("CONFIRMED", "EU agrees 30,000 relocations or \u20ac600m pool for 2027."),
    ("CONFIRMED", "Serbia\u2019s ruling party boycotts 27 December presidential vote."),
    ("CONFIRMED", "EU Commission IT outage hits Outlook and SharePoint."),
    ("CONFIRMED", "US spot Bitcoin ETFs saw $715.6m of outflows on 3 December."),
    ("REPORTED", "Senate Democrats move to block Trump\u2019s Saudi nuclear deal."),
    ("CONFIRMED", "Minnesota recount flips seat by 317 votes; Dems reach 260."),
    ("REPORTED", "US Supreme Court weighs overturning state AR-15 bans."),
    ("REPORTED", "Justice Dept. withholds memo on the Qatari-donated jet."),
    ("CONFIRMED", "Ireland\u2019s November corporate tax take hits \u20ac10.8bn."),
    ("CONFIRMED", "Estonia to bar Russian and Belarusian property buys from 2027."),
    ("REPORTED", "Manchester\u2019s Co-op Live evacuated over suspected CS spray."),
    ("REPORTED", "Ukrainian drones deliver Hanukkah menorahs to front-line troops."),
    ("REPORTED", "MLB prepares to lock out players as its labour deal expires."),
    ("REPORTED", "Snapchat settles teen-addiction lawsuit ahead of trial."),
    ("REPORTED", "FIFA bans Argentine players; Paredes gets 10-game suspension."),
]
dlg_y = dy + 16
col_w = (CW - 16) // 2
f_dig = F(SANS, 12)
f_dtag = F(SANS_B, 9)
for i, (tag, text) in enumerate(digest):
    col, row = divmod(i, 10)
    x = M + col * (col_w + 16)
    y = dlg_y + row * 12
    tc = TAG_COLOR[tag]
    tw = d.textlength(tag, font=f_dtag)
    d.text((x, y), "\u2022 " + tag, font=f_dtag, fill=tc)
    d.text((x + 10 + tw + 4, y), text, font=f_dig, fill=INK)

# ---------------- footer: DATE CHECK + sources: y 968..1014 ----------------
fy = 968
d.rectangle([M, fy, M + 640, fy + 46], outline=RED, width=2)
d.text((M + 10, fy + 4), "DATE CHECK \u2014 FRIDAY 4 DECEMBER 2026",
       font=F(SANS_B, 12), fill=RED)
d.text((M + 10, fy + 20),
       "NOT in this edition (other days): Gaia black-hole haul (2 Dec), Van Gogh",
       font=F(SANS, 11), fill=INK)
d.text((M + 10, fy + 33),
       "$190.4m sale (2 Dec), Michael Caine\u2019s death (2 Dec).",
       font=F(SANS, 11), fill=INK)
sx = M + 656
d.text((sx, fy + 2), "SOURCES", font=F(SANS_B, 11), fill=INK)
d.text((sx, fy + 16), "Reuters \u00b7 BBC \u00b7 Al Jazeera \u00b7 AP/AFP \u00b7 WSJ \u00b7",
       font=F(SANS, 10), fill=FAINT)
d.text((sx, fy + 29), "CBS \u00b7 Morningstar \u00b7 The Guardian \u00b7 PGA Tour \u00b7",
       font=F(SANS, 10), fill=FAINT)
d.text((sx, fy + 42), "Met Police \u00b7 NHTSA \u00b7 Full dossier with entry.",
       font=F(SANS, 10), fill=FAINT)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("saved", out, img.size, os.path.getsize(out), "bytes")

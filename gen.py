#!/usr/bin/env python3
"""NEWS-28 b62 — Saturday 28 November 2026, 35 stories, 11 regions.
Build-time renderer (PIL). main.py (stdlib-only) copies entry.png out.
Canon: 3 lead + 8 cards + 24 briefs = 35. Region total = 35."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (17, 34, 58)
GOLD = (230, 195, 107)
INK = (15, 23, 42)
CRIMSON = (153, 27, 27)
RED = (220, 38, 38)
CARD = (255, 255, 255)
BORDER = (216, 210, 196)
GRAY = (91, 100, 112)
LIGHT = (238, 234, 224)
GREEN = (30, 122, 52)
AMBER = (180, 83, 9)
CLAIMRED = (185, 28, 28)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def wrap(d, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, font, fill, lh):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def pill(d, x, y, text, bg, fg=(255, 255, 255), font=None):
    font = font or F(SANS_B, 9)
    tw = d.textlength(text, font=font)
    w = int(tw) + 10
    d.rounded_rectangle([x, y, x + w, y + 15], radius=7, fill=bg)
    d.text((x + 5, y + 3), text, font=font, fill=fg)
    return w


PILL_BG = {"OFFICIAL": NAVY, "CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": CLAIMRED}


def badge(d, x, y, n, r=11):
    d.ellipse([x - r, y - r, x + r, y + r], fill=NAVY, outline=(255, 255, 255), width=2)
    f = F(SANS_B, 12)
    t = str(n)
    d.text((x - d.textlength(t, font=f) / 2, y - 8), t, font=f, fill=(255, 255, 255))


def scene(d, x, y, w, h, kind):
    """Flat-vector mini scene strip inside a card top."""
    skies = {"taipei": (178, 214, 226), "blast": (232, 196, 160), "drone": (196, 210, 232),
             "vote": (200, 220, 196), "boat": (168, 205, 224), "wedding": (240, 214, 190),
             "unity": (210, 204, 228), "quake": (226, 206, 188), "parade": (240, 200, 190),
             "court": (200, 212, 226), "final": (190, 224, 196)}
    d.rectangle([x, y, x + w, y + h], fill=skies.get(kind, (210, 214, 220)))
    cx = x + w // 2
    if kind == "taipei":
        d.polygon([(x + 8, y + h), (x + 40, y + h - 26), (x + 66, y + h - 34),
                   (x + 92, y + h - 26), (x + w - 8, y + h)], fill=(150, 178, 150))
        d.rectangle([cx - 8, y + 4, cx + 8, y + h - 6], fill=(90, 110, 130))
        for i in range(5):
            d.rectangle([cx - 14, y + 8 + i * 6, cx + 14, y + 10 + i * 6], fill=(70, 90, 110))
        d.polygon([(cx - 4, y + 2), (cx + 4, y + 2), (cx, y - 2)], fill=(70, 90, 110))
    elif kind == "blast":
        d.polygon([(x + 10, y + h), (x + 30, y + h - 16), (x + w - 30, y + h - 16),
                   (x + w - 10, y + h)], fill=(120, 130, 120))
        for ox, oy, r in [(cx - 22, y + 12, 9), (cx, y + 6, 12), (cx + 22, y + 12, 9)]:
            d.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(240, 170, 60))
        d.ellipse([cx - 7, y + 8, cx + 7, y + 22], fill=(250, 210, 90))
    elif kind == "drone":
        for ox, oy in [(x + 30, y + 10), (cx, y + 16), (x + w - 30, y + 8)]:
            d.ellipse([ox - 5, oy - 3, ox + 5, oy + 3], fill=(60, 70, 90))
            d.line([ox - 12, oy - 5, ox + 12, oy - 5], fill=(60, 70, 90), width=2)
            d.line([ox - 12, oy + 5, ox + 12, oy + 5], fill=(60, 70, 90), width=2)
        d.polygon([(x + 8, y + h), (x + 50, y + h - 12), (x + w - 8, y + h)], fill=(140, 160, 140))
    elif kind == "vote":
        d.rectangle([cx - 16, y + 8, cx + 16, y + h - 8], fill=(120, 140, 170))
        d.rectangle([cx - 20, y + 4, cx + 20, y + 10], fill=(90, 110, 140))
        d.polygon([(cx - 8, y + 18), (cx - 2, y + 24), (cx + 10, y + 10)],
                  fill=(255, 255, 255))
    elif kind == "boat":
        d.polygon([(x + 30, y + 8), (x + w - 30, y + 8), (x + w - 44, y + h - 10),
                   (x + 44, y + h - 10)], fill=(120, 90, 70))
        d.line([cx, y + 2, cx, y + 12], fill=(80, 60, 50), width=2)
        d.polygon([(cx, y + 2), (cx + 16, y + 12), (cx, y + 12)], fill=(255, 255, 255))
        for wy in (y + h - 6, y + h - 3):
            d.line([x + 4, wy, x + w - 4, wy], fill=(90, 140, 180), width=2)
    elif kind == "wedding":
        d.polygon([(cx - 26, y + h), (cx, y + 6), (cx + 26, y + h)], fill=(250, 240, 220))
        d.ellipse([cx - 6, y + 2, cx + 6, y + 14], fill=(255, 220, 120))
        d.polygon([(x + 6, y + h), (x + 34, y + h - 14), (x + 62, y + h)], fill=(150, 178, 150))
    elif kind == "unity":
        d.ellipse([cx - 24, y + 8, cx - 2, y + 30], fill=(90, 110, 150))
        d.ellipse([cx + 2, y + 8, cx + 24, y + 30], fill=(150, 110, 90))
        d.ellipse([cx - 5, y + 14, cx + 5, y + 24], fill=(255, 255, 255))
    elif kind == "quake":
        d.polygon([(x + 6, y + h), (x + 30, y + h - 18), (x + 54, y + h - 6),
                   (x + 78, y + h - 20), (x + w - 6, y + h)], fill=(150, 140, 120))
        d.line([cx - 20, y + 8, cx - 6, y + 20, cx + 8, y + 10, cx + 22, y + 22],
               fill=(180, 60, 40), width=3)
    elif kind == "parade":
        d.ellipse([cx - 18, y + 6, cx + 18, y + 26], fill=(220, 90, 80))
        d.rectangle([cx - 2, y + 26, cx + 2, y + h - 4], fill=(120, 90, 70))
        for ox in (x + 24, x + w - 24):
            d.ellipse([ox - 7, y + 12, ox + 7, y + 26], fill=(255, 200, 80))
    elif kind == "court":
        for bx in (x + 26, cx - 4, x + w - 34):
            d.rectangle([bx, y + 8, bx + 8, y + h - 8], fill=(150, 150, 150))
        d.rectangle([x + 18, y + 4, x + w - 18, y + 10], fill=(120, 120, 120))
        d.rectangle([x + 18, y + h - 10, x + w - 18, y + h - 4], fill=(120, 120, 120))
    elif kind == "final":
        d.ellipse([cx - 12, y + 8, cx + 12, y + 32], fill=(255, 255, 255), outline=(40, 40, 40))
        d.polygon([(cx - 6, y + 12), (cx, y + 20), (cx + 6, y + 12)], fill=(40, 40, 40))
        d.polygon([(x + 8, y + h), (x + 40, y + h - 12), (x + w - 8, y + h)], fill=(120, 170, 120))


def header(d):
    # Utility bar
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((10, 6), "THE WORLD IN ONE DAY", font=F(SANS_B, 11), fill=(255, 255, 255))
    r = "35 STORIES \u00b7 11 REGIONS \u00b7 11 DRAWN SCENES \u00b7 ALL HAPPENED OR FIRST REPORTED ON SAT 28 NOV 2026"
    rf = F(SANS_B, 9)
    d.text((W - 10 - d.textlength(r, font=rf), 7), r, font=rf, fill=GOLD)
    # Masthead
    mf = F(SERIF_B, 58)
    t = "Saturday 28 November 2026"
    d.text(((W - d.textlength(t, font=mf)) / 2, 30), t, font=mf, fill=INK)
    # Deck
    df = F(SERIF, 19)
    t = "Taiwan and Victoria vote, a blast beside an Afghan school kills 10, Russia claims 1,246 drones downed"
    d.text(((W - d.textlength(t, font=df)) / 2, 98), t, font=df, fill=CRIMSON)
    # KPI strip — sports + election mix
    kpis = [("100th", "Macy's parade"), ("1\u20130", "Palmeiras win Libertadores"),
            ("26\u20138", "All Blacks beat England"), ("53.7%", "Chiang wins Taipei"),
            ("1,246", "drones claimed downed"), ("10", "killed in Kunar blast")]
    x = 8
    for num, lab in kpis:
        d.rounded_rectangle([x, 124, x + 160, 150], radius=4, outline=BORDER, fill=CARD)
        nf = F(SANS_B, 16)
        d.text((x + 8, 126), num, font=nf, fill=NAVY)
        lf = F(SANS, 8)
        d.text((x + 8, 141), lab, font=lf, fill=GRAY)
        x += 166
    # Region pills (11, total 35)
    regs = [("EAST ASIA", 2), ("SOUTH ASIA", 2), ("EUROPE", 9), ("OCEANIA", 2),
            ("SE ASIA", 2), ("MIDDLE EAST", 4), ("N. AMERICA", 6), ("S. ATLANTIC", 1),
            ("LATIN AMERICA", 3), ("AFRICA", 2), ("ASIA-PACIFIC", 2)]
    x = 8
    pf = F(SANS_B, 8)
    for name, n in regs:
        t = f"{name} {n}"
        w = int(d.textlength(t, font=pf)) + 12
        d.rounded_rectangle([x, 154, x + w, 170], radius=8, outline=BORDER, fill=(255, 255, 255))
        d.text((x + 6, 157), t, font=pf, fill=NAVY)
        x += w + 5
    # UTC strip
    d.rectangle([0, 174, W, 194], fill=LIGHT)
    d.text((10, 179), "SATURDAY IN UTC", font=F(SANS_B, 10), fill=NAVY)
    miles = [("\u224805:30", "Kunar blast"), ("08:00", "Taiwan polls close"),
             ("09:30", "Victoria concession"), ("13:30", "Macy's parade"),
             ("17:30", "LA quake"), ("20:00", "Libertadores kick-off")]
    x = 150
    for tm, lab in miles:
        d.text((x, 179), tm, font=F(SANS_B, 10), fill=CRIMSON)
        x += d.textlength(tm, font=F(SANS_B, 10)) + 4
        d.text((x, 179), lab, font=F(SANS, 10), fill=INK)
        x += d.textlength(lab, font=F(SANS, 10)) + 14
        if lab != "Libertadores kick-off":
            d.text((x, 179), "\u00b7", font=F(SANS_B, 10), fill=GRAY)
            x += 12


def hero_card(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    ix, iw = x, 170
    scene(d, ix + 1, y + 1, iw - 2, h - 2, "taipei")
    d.rectangle([ix + 8, y + h - 34, ix + 62, y + h - 12], fill=(255, 255, 255), outline=NAVY)
    d.text((ix + 13, y + h - 30), "VOTE", font=F(SANS_B, 12), fill=NAVY)
    tx = ix + iw + 12
    tw = x + w - tx - 10
    badge(d, tx + 12, y + 16, 1)
    pw = pill(d, tx + 30, y + 6, "CONFIRMED", GREEN)
    tf = F(SANS_B, 10)
    tag = "LOCAL VOTE"
    twd = d.textlength(tag, font=tf)
    d.rectangle([x + w - 10 - twd - 12, y + 6, x + w - 10, y + 21], fill=CRIMSON)
    d.text((x + w - 10 - twd - 6, y + 8), tag, font=tf, fill=(255, 255, 255))
    d.text((tx, y + 26), "TAIPEI \u00b7 EAST ASIA \u00b7 ELECTION", font=F(SANS_B, 10), fill=GRAY)
    hf = F(SERIF_B, 26)
    lines = wrap(d, "KMT keeps Taipei and 11 posts; DPP doubles to 10", hf, tw)
    yy = text_block(d, tx, y + 44, lines, hf, INK, 29)
    d.text((tx, y + 104), "22 CITIES AND COUNTIES \u00b7 UNOFFICIAL COUNT", font=F(SANS_B, 10), fill=GRAY)
    # seat bar
    by = y + 120
    segs = [("KMT 11", 11, (37, 99, 235)), ("Indep. 1", 1, (150, 150, 150)), ("DPP 10", 10, (34, 139, 34))]
    bx = tx
    tot = 22
    for name, n, col in segs:
        sw = int(tw * n / tot)
        d.rectangle([bx, by, bx + sw - 2, by + 12], fill=col)
        bx += sw
    ly = y + 136
    d.text((tx, ly), "KMT 11", font=F(SANS_B, 10), fill=(37, 99, 235))
    d.text((tx + 70, ly), "Indep. 1", font=F(SANS_B, 10), fill=GRAY)
    d.text((tx + 150, ly), "DPP 10", font=F(SANS_B, 10), fill=(34, 139, 34))
    d.text((tx + 230, ly), "(5 in 2022)", font=F(SANS, 10), fill=GRAY)
    cy = y + 152
    d.text((tx, cy), "Chiang, KMT: 53.7%", font=F(SANS_B, 12), fill=NAVY)
    d.text((tx + 200, cy), "Shen 45.7%", font=F(SANS_B, 12), fill=CRIMSON)
    bf = F(SANS, 11)
    d.text((tx, y + 170), "Unofficial count. The DPP takes Taichung from the KMT.", font=bf, fill=INK)
    sf = F(SANS, 9)
    d.text((tx, y + h - 14), "08:00 UTC polls close \u00b7 Focus Taiwan/CNA \u00b7 AP \u00b7 Reuters", font=sf, fill=GRAY)


def world_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    d.text((x + 8, y + 4), "WHERE IT HAPPENED", font=F(SANS_B, 11), fill=NAVY)
    d.text((x + 168, y + 6), "pins = picture numbers", font=F(SANS, 9), fill=GRAY)
    mx, my, mw, mh = x + 6, y + 22, w - 12, 112
    d.rectangle([mx, my, mx + mw, my + mh], fill=(214, 226, 236))
    def proj(lon, lat):
        return (mx + (lon + 170) / 360 * mw, my + (75 - lat) / 130 * mh)
    land = (196, 205, 190)
    conts = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62), (-55, 47),
         (-70, 42), (-80, 32), (-97, 26), (-105, 20), (-115, 30), (-125, 40), (-125, 49),
         (-150, 60), (-168, 66)],
        [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -10), (-45, -22), (-55, -33),
         (-65, -40), (-70, -50), (-73, -35), (-80, -20), (-80, -5), (-80, 10)],
        [(-10, 36), (-5, 43), (0, 50), (10, 57), (18, 56), (28, 55), (30, 45), (20, 40),
         (10, 38), (0, 36), (-10, 36)],
        [(30, 32), (35, 36), (43, 40), (48, 42), (40, 50), (30, 60), (20, 68), (10, 70),
         (5, 60), (10, 55), (15, 50), (20, 44), (28, 40), (30, 32)],
        [(60, 70), (90, 73), (120, 73), (150, 70), (170, 66), (160, 60), (140, 40),
         (130, 33), (120, 25), (105, 10), (100, 8), (90, 15), (75, 20), (65, 25), (60, 55),
         (60, 70)],
        [(113, -22), (130, -12), (142, -11), (150, -20), (153, -27), (146, -39), (140, -38),
         (129, -32), (115, -35), (113, -22)],
        [(15, -17), (25, -18), (35, -18), (40, -25), (35, -33), (25, -34), (18, -30),
         (12, -18), (15, -17)],
    ]
    for c in conts:
        d.polygon([proj(lo, la) for lo, la in c], fill=land)
    pins = [(121.5, 25, 1), (71, 34.9, 2), (37.6, 55.7, 3), (145, -37.8, 4),
            (25, 35.2, 5), (97.4, 19.6, 6), (35.2, 31.8, 7), (-118.2, 34, 8),
            (-74, 40.7, 9), (-58.4, -51.7, 10), (-56.2, -34.9, 11)]
    for lon, lat, n in pins:
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=CRIMSON, outline=(255, 255, 255), width=1)
        f = F(SANS_B, 8)
        t = str(n)
        d.text((px - d.textlength(t, font=f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
    leg = ["1 Taipei", "2 Kunar", "3 Moscow", "4 Melbourne", "5 Crete", "6 Moe Bye",
           "7 Jerusalem", "8 Los Angeles", "9 New York", "10 Falklands", "11 Montevideo"]
    lf = F(SANS, 9)
    lx, ly = x + 8, my + mh + 4
    for i, t in enumerate(leg):
        col = i // 4
        row = i % 4
        d.text((lx + col * 112, ly + row * 11), t, font=lf, fill=INK)


def sec_card(d, x, y, w, h, n, kind, tag, pill_text, kicker, headline, body, src):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    sh = 34
    scene(d, x + 1, y + 1, w - 2, sh, kind)
    badge(d, x + 14, y + 17, n)
    pill(d, x + 30, y + 9, pill_text, PILL_BG[pill_text])
    tf = F(SANS_B, 9)
    twd = d.textlength(tag, font=tf)
    d.rectangle([x + w - 8 - twd - 10, y + 9, x + w - 8, y + 24], fill=NAVY)
    d.text((x + w - 8 - twd - 5, y + 11), tag, font=tf, fill=(255, 255, 255))
    yy = y + sh + 6
    d.text((x + 8, yy), kicker, font=F(SANS_B, 9), fill=GRAY)
    yy += 13
    hf = F(SERIF_B, 16)
    lines = wrap(d, headline, hf, w - 16)
    yy = text_block(d, x + 8, yy, lines[:3], hf, INK, 19)
    bf = F(SANS, 10)
    bl = wrap(d, body, bf, w - 16)
    yy = text_block(d, x + 8, yy + 2, bl[:2], bf, INK, 13)
    d.text((x + 8, y + h - 13), src, font=F(SANS, 8), fill=GRAY)


def wide_card(d, x, y, w, h, n, kind, tag, pill_text, kicker, headline, body, src):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=BORDER)
    sh = 34
    scene(d, x + 1, y + 1, w - 2, sh, kind)
    badge(d, x + 14, y + 17, n)
    pill(d, x + 30, y + 9, pill_text, PILL_BG[pill_text])
    tf = F(SANS_B, 9)
    twd = d.textlength(tag, font=tf)
    d.rectangle([x + w - 8 - twd - 10, y + 9, x + w - 8, y + 24], fill=NAVY)
    d.text((x + w - 8 - twd - 5, y + 11), tag, font=tf, fill=(255, 255, 255))
    yy = y + sh + 6
    d.text((x + 8, yy), kicker, font=F(SANS_B, 9), fill=GRAY)
    yy += 13
    hf = F(SERIF_B, 16)
    lines = wrap(d, headline, hf, w - 16)
    yy = text_block(d, x + 8, yy, lines[:1], hf, INK, 19)
    bf = F(SANS, 11)
    bl = wrap(d, body, bf, w - 16)
    yy = text_block(d, x + 8, yy + 2, bl[:1], bf, INK, 14)
    d.text((x + 8, y + h - 13), src, font=F(SANS, 8), fill=GRAY)


CARDS2 = [
    (2, "blast", "SCHOOL BLAST", "CONFIRMED", "SOUTH ASIA \u00b7 Asadabad, Kunar",
     "Blast beside an Afghan school kills 10",
     "10 dead, 110 hurt, Interior Ministry count. Explosives store blew up, officials say.",
     "\u224805:30 UTC \u00b7 AP \u00b7 CNN \u00b7 Reuters"),
    (3, "drone", "DRONE CLAIM", "CLAIM", "EUROPE \u00b7 Moscow",
     "Russia says it downed 1,246 Ukrainian drones",
     "1,246 overnight, defence ministry says. Unverified: 400+ aimed at Moscow.",
     "\u224805:00 UTC \u00b7 Reuters \u00b7 Globe and Mail"),
    (4, "vote", "LABOR OUT", "CONFIRMED", "OCEANIA \u00b7 Melbourne",
     "Victoria's Coalition ends 12 years of Labor rule",
     "12 years of Labor government end. Labor concedes; Wilson to be premier.",
     "09:30 UTC \u00b7 ABC \u00b7 Guardian"),
    (5, "boat", "SEA RESCUES", "CONFIRMED", "EUROPE \u00b7 Crete, Greece",
     "About 1,000 migrants reach Crete in one day",
     "About 1,000 landed in a day, coast guard. 2 dead, 41 rescued off Gavdos islet.",
     "Sat \u00b7 Reuters \u00b7 AP"),
]
CARDS3 = [
    (6, "wedding", "WEDDING HIT", "REPORTED", "SE ASIA \u00b7 Moe Bye",
     "Myanmar wedding air strike kills 21",
     "21 dead incl. 5 children, rights group. Army bombs, witnesses told AFP.",
     "\u224812:00 UTC \u00b7 AFP \u00b7 Al Jazeera"),
    (7, "unity", "UNITY OFFER", "CONFIRMED", "MIDDLE EAST \u00b7 Jerusalem",
     "Netanyahu offers rival Eisenkot first turn as PM",
     "Rotation deal offered; no answer yet. Eisenkot holds the mandate to 6 Dec.",
     "\u224818:00 UTC \u00b7 Times of Israel \u00b7 Haaretz"),
    (8, "quake", "M5.0 QUAKE", "CONFIRMED", "NORTH AMERICA \u00b7 Los Angeles",
     "M5.0 quake shakes Los Angeles; no injuries",
     "M5.0 strongest there in 12 years, USGS. Off Manhattan Beach; 40+ aftershocks.",
     "17:30 UTC \u00b7 USGS \u00b7 NBC \u00b7 CBS LA"),
    (9, "parade", "100th PARADE", "CONFIRMED", "NORTH AMERICA \u00b7 New York",
     "Macy's 100th parade marches, 2 days late",
     "First weather postponement, Macy's says. A storm put it off 2 days, from Thursday.",
     "13:30 UTC \u00b7 CBS New York \u00b7 ABC News \u00b7 CNN"),
]
CARDS4 = [
    (10, "court", "SEA COURT", "OFFICIAL", "S. ATLANTIC \u00b7 Falklands",
     "Sea court rejects Argentina bid on Falklands oil",
     "18\u20133 vote of judges, ITLOS, Hamburg. Sea Lion oil drilling can go ahead.",
     "Sat \u00b7 CNN \u00b7 BBC"),
    (11, "final", "FINAL", "OFFICIAL", "LATIN AMERICA \u00b7 Montevideo",
     "Palmeiras beat Estudiantes 1\u20130, win Libertadores",
     "4th title \u00b7 Ram\u00f3n Sosa header, minute 52. Final in Montevideo ends 1\u20130.",
     "20:00 UTC kick-off \u00b7 FIFA.com"),
]


BRIEFS = [
    (12, "Kamchatka", "Deep M6.7 quake, no damage", "USGS"),
    (13, "Albania", "Student protest turns violent, 30+ hurt", "AP"),
    (14, "Kyiv", "Holodomor famine day marked", "Presidency"),
    (15, "Kyiv", "Russian drones kill 1, hurt 5", "Ukrinform, UNN"),
    (16, "Bryansk", "Russia says drone hit bus: 9 hurt", "Reuters"),
    (17, "Saudi Arabia", "Says Houthi missile downed", "Reuters"),
    (18, "West Bank", "Settler attacks wound 6", "Anadolu"),
    (19, "Paris", "8 nations urge a Palestinian vote", "France 24"),
    (20, "New Delhi", "WHO urges measles action", "WHO"),
    (21, "Virginia", "51 measles cases since October", "Free Press"),
    (22, "Wyoming", "Up to 18 inches of snow forecast", "NWS"),
    (23, "Kazakhstan", "Cyclone brings snow", "Kazhydromet"),
    (24, "Peru, Ecuador", "El Ni\u00f1o rains bring floods", "AP"),
    (25, "Honduras", "Bus crash kills at least 8", "La Prensa"),
    (26, "DR Congo", "Families flee army\u2013M23 clashes", "SABC"),
    (27, "Algiers", "Algeria holds local elections", "APS"),
    (28, "Sarawak", "State poll nominations close", "Bernama"),
    (29, "US", "Small Business Saturday shopping day", "SBA"),
    (30, "Atlanta", "Braves sign pitcher Mahle for $40m", "Braves"),
    (31, "Qatar", "George Russell takes F1 pole", "F1"),
    (32, "Tokyo", "Malinin wins NHK Trophy skating", "AP"),
    (33, "London", "All Blacks beat England 26\u20138", "NZ Herald"),
    (34, "Bologna", "Davis Cup semi: Spain beat GB 2\u20130", "LTA"),
    (35, "Christchurch", "India 116/6 after NZ 356", "Cricinfo"),
]


def briefs(d, y):
    d.text((8, y), "ALSO ON SATURDAY 28 NOVEMBER", font=F(SANS_B, 12), fill=CRIMSON)
    d.text((330, y + 2), "24 more stories, each its source", font=F(SANS, 10), fill=GRAY)
    y += 16
    bf = F(SANS, 9)
    nf = F(SANS_B, 9)
    sf = F(SANS, 8)
    for col in range(2):
        x = 8 + col * 512
        for row in range(12):
            n, place, text, src = BRIEFS[col * 12 + row]
            yy = y + row * 11
            d.text((x, yy), str(n), font=nf, fill=NAVY)
            d.text((x + 24, yy), f"{place} ", font=nf, fill=INK)
            px = x + 24 + d.textlength(f"{place} ", font=nf)
            d.text((px, yy), text, font=bf, fill=INK)
            sx = px + d.textlength(text, font=bf) + 5
            d.text((sx, yy + 1), src, font=sf, fill=GRAY)


def date_check(d, y):
    d.rectangle([8, y, W - 8, y + 32], outline=RED, width=2)
    df = F(SANS_B, 10)
    tf = F(SANS, 10)
    d.text((14, y + 3), "DATE CHECK", font=df, fill=RED)
    x = 14 + d.textlength("DATE CHECK ", font=df) + 6
    line1 = ("Other days' news, left out: Uganda Ebola trial (Fri 27) \u00b7 Black Friday (Fri 27) \u00b7 "
             "US bank failure (Fri 27) \u00b7 Nizhyn strike (Fri 27) \u00b7 Kenya cult verdict (Fri 27) \u00b7 "
             "German budget (Fri 27) \u00b7 MSF Gaza strike (Fri 27) \u00b7 Pacific Archer (Thu 26) \u00b7 "
             "COP31 collapse (Sun 22) \u00b7 Spain votes (Sun 29).")
    lines = wrap(d, line1, tf, W - 8 - x - 8)
    yy = y + 3
    for ln in lines[:2]:
        d.text((x, yy), ln, font=tf, fill=INK)
        yy += 13


def footer(d, y):
    f1 = ("OFFICIAL an authority's word \u00b7 CONFIRMED 2+ outlets \u00b7 REPORTED witnesses or one outlet "
          "\u00b7 CLAIM one side, unverified \u00b7 \u2248 approx. time \u00b7 no market moves on a Saturday \u00b7 all art drawn")
    ff = F(SANS, 9)
    d.text(((W - d.textlength(f1, font=ff)) / 2, y), f1, font=ff, fill=GRAY)
    f2 = "All 35 stories: Sat 28 Nov 2026, UTC. Drawn scenes, not photos."
    d.text(((W - d.textlength(f2, font=ff)) / 2, y + 13), f2, font=ff, fill=GRAY)


def render():
    assert 3 + 8 + 24 == 35
    assert len(BRIEFS) == 24
    assert len(CARDS2) + len(CARDS3) + len(CARDS4) == 10  # cards 2-11 (lead 2,3 + 8 secondary)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    header(d)
    hero_card(d, 8, 198, 656, 200)
    world_map(d, 672, 198, 344, 200)
    xs = [8, 260, 512, 764]
    for i, c in enumerate(CARDS2):
        sec_card(d, xs[i], 406, 244, 140, *c)
    for i, c in enumerate(CARDS3):
        sec_card(d, xs[i], 554, 244, 140, *c)
    wide_card(d, 8, 702, 496, 104, *CARDS4[0])
    wide_card(d, 520, 702, 496, 104, *CARDS4[1])
    briefs(d, 810)
    date_check(d, 962)
    footer(d, 998)
    return img


if __name__ == "__main__":
    out = os.environ.get("OUT", "entry.png")
    render().save(out, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")

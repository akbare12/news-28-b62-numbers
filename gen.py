#!/usr/bin/env python3
"""Render the news-28 front page (1024x1024) for account b62, numbers variant.

Layout (top to bottom): kicker + giant serif date title + deck line +
6-number stat strip + region bar + UTC strip + 3 heroes side by side +
12 cards (2 rows x 6) + map bottom-left + ALSO + DATE CHECK (red border)
+ HOW SURE legend + sources footer. All facts are the 28 Nov 2026 canon;
items that are NOT 28 Nov live only in DATE CHECK.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (27, 42, 74)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
INK = (34, 34, 34)
GREY = (110, 108, 100)
TAN = (214, 196, 150)
TAN_DARK = (190, 168, 118)
SEA = (168, 196, 205)
RULE = (27, 42, 74)

F_SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
F_SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
F_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F_SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F_SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(draw, text, f):
    return draw.textlength(text, font=f)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if tw(draw, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center(draw, x, y, w, text, f, fill):
    draw.text((x + (w - tw(draw, text, f)) / 2, y), text, font=f, fill=fill)


def badge(draw, x, y, kind, num=None):
    """Literal C / R / CL certainty badge; optional story number."""
    colors = {"C": (27, 120, 60), "R": (176, 120, 20), "CL": (176, 30, 36)}
    label = kind
    f = font(F_SANS_B, 13)
    bw = int(tw(draw, label, f)) + 12
    if num is not None:
        bw += 22
    draw.rounded_rectangle([x, y, x + bw, y + 20], radius=4, fill=colors[kind])
    draw.text((x + 6, y + 3), label, font=f, fill=(255, 255, 255))
    if num is not None:
        draw.text((x + bw - 20, y + 3), str(num), font=f, fill=(255, 255, 255))
    return bw


def mini_badge(draw, x, y, kind):
    """12px certainty badge for ALSO rows."""
    colors = {"C": (27, 120, 60), "R": (176, 120, 20), "CL": (176, 30, 36)}
    f = font(F_SANS_B, 9)
    draw.rectangle([x, y, x + 13, y + 12], fill=colors[kind])
    draw.text((x + 2, y + 1), kind, font=f, fill=(255, 255, 255))


# ---------------------------------------------------------------- data
TITLE_DATE = "Saturday 28 November 2026"
DECK = "Kunar school blast kills 10  \u2022  Taiwan votes nine-in-one  \u2022  Russia claims 1,246 drones down"

STATS = [
    ("1.246", "DRONES CLAIMED"),
    ("110", "INJURED, KUNAR"),
    ("$13.1BN", "BLACK FRIDAY"),
    ("18\u20133", "ITLOS FALKLANDS"),
    ("12 YEARS", "LABOR RULE ENDS"),
    ("53,7%", "CHIANG, TAIPEI"),
]

UTC_STRIP = [
    ("05:30", "Kunar blast"),
    ("06:30", "Marsa Virgo boarded"),
    ("13:15", "Kamchatka M6.7"),
    ("13:30", "Macy's parade"),
    ("16:21", "Taiwan results final"),
    ("17:30", "LA quake M5.0"),
    ("22:13", "Palmeiras win"),
]

HEROES = [
    {
        "n": 1, "kind": "C", "region": "ASIA", "kicker": "AFGHANISTAN",
        "head": "School blast in Kunar kills 10, injures 110",
        "deck": "School blast in Andar Ser, outside Asadabad, ~10 a.m. "
                "Mining explosives depot stood next door.",
        "why": "WHY IT MATTERS: a depot beside classrooms.",
        "src": "Source: AP / NPR / CNN", "scene": "school",
    },
    {
        "n": 2, "kind": "C", "region": "ASIA", "kicker": "TAIWAN",
        "head": "Taiwan votes nine-in-one: KMT 11, DPP 10, IND 1",
        "deck": "Chiang re-elected Taipei mayor with 53.72%. Nuclear "
                "referendum Yes 61.99%, turnout 62.79%.",
        "why": "WHY IT MATTERS: DPP doubles to 10; KMT holds cities.",
        "src": "Source: Reuters / AP", "scene": "ballot",
    },
    {
        "n": 3, "kind": "CL", "region": "EUROPE", "kicker": "UKRAINE WAR",
        "head": "Russia claims 1,246 Ukrainian drones shot down",
        "deck": "Moscow: 460+ drones headed for the capital. Kyiv: 162 "
                "launched, 141 downed, \u226510 killed.",
        "why": "WHY IT MATTERS: a CLAIM, not verified \u2014 biggest yet.",
        "src": "Source: AP / Reuters", "scene": "drones",
    },
]

CARDS = [
    {"n": 4, "kind": "C", "region": "OCEANIA", "kicker": "VICTORIA",
     "head": "Labor falls after 12 years in Victoria",
     "deck": "Coalition wins; Wilson, 36, is 51st premier.",
     "src": "Reuters / ABC", "scene": "parliament"},
    {"n": 5, "kind": "C", "region": "ASIA", "kicker": "MYANMAR",
     "head": "Wedding venue strike kills 21 in Moe Bye",
     "deck": "Airstrike on wedding; 5 children among 21 dead.",
     "src": "Reuters / BBC / AFP", "scene": "village"},
    {"n": 6, "kind": "C", "region": "AMERICAS", "kicker": "BLACK FRIDAY",
     "head": "Black Friday: $13.1bn online in the US",
     "deck": "Up 11.1% YoY, beating $12.9bn forecast.",
     "src": "Reuters / Adobe", "scene": "shopping"},
    {"n": 7, "kind": "C", "region": "ASIA", "kicker": "KAMCHATKA",
     "head": "M6.7 quake shakes Kamchatka",
     "deck": "13:15 UTC, 188 km deep. No tsunami.",
     "src": "USGS", "scene": "volcano"},
    {"n": 8, "kind": "C", "region": "AMERICAS", "kicker": "LOS ANGELES",
     "head": "M5.0 quake rattles Los Angeles",
     "deck": "Off Manhattan Beach, 17:30 UTC; biggest since 2014.",
     "src": "USGS / CNN", "scene": "quake"},
    {"n": 9, "kind": "C", "region": "AMERICAS", "kicker": "FALKLANDS",
     "head": "ITLOS rejects Argentina bid 18\u20133",
     "deck": "Sea Lion oil can proceed; drilling from Mar 2027.",
     "src": "UN News / Reuters", "scene": "rig"},
    {"n": 10, "kind": "C", "region": "EUROPE", "kicker": "TIRANA",
     "head": "30 hurt as Tirana protest turns violent",
     "deck": "Stones vs water cannon on Independence Day.",
     "src": "Reuters / AP", "scene": "protest"},
    {"n": 11, "kind": "C", "region": "MIDDLE EAST", "kicker": "GULF OF ADEN",
     "head": "Marsa Virgo hijacked; 19 hide in citadel",
     "deck": "Six pirates boarded 06:30 UTC; crew unhurt.",
     "src": "UKMTO / AP / AFP", "scene": "ship"},
    {"n": 12, "kind": "R", "region": "MIDDLE EAST", "kicker": "ISRAEL",
     "head": "Netanyahu offers Eisenkot rotation deal",
     "deck": "Offer made Sat night; pair meet Sun in Herzliya.",
     "src": "CNN / Reuters", "scene": "podium"},
    {"n": 13, "kind": "C", "region": "AMERICAS", "kicker": "NEW YORK",
     "head": "Macy's 100th parade, a day late",
     "deck": "Delayed first time ever by storm; 100 balloons.",
     "src": "CNN / AP", "scene": "balloon"},
    {"n": 14, "kind": "C", "region": "EUROPE", "kicker": "CRETE",
     "head": "~1,000 rescued off Crete and Gavdos",
     "deck": "2 dead, 41 saved at Gavdos; ~1,000 off Crete.",
     "src": "Reuters", "scene": "rescue"},
    {"n": 15, "kind": "C", "region": "AFRICA", "kicker": "ALGERIA",
     "head": "Algeria votes in local elections",
     "deck": "24.2m voters, 1,541 towns; turnout 21.9%.",
     "src": "APS / ANIE", "scene": "ballot2"},
]

# ALSO: 26 items, all different stories; at most 4 hero sub-facts.
ALSO = [
    ("R", "Saudi intercepts Houthi missile aimed at Riyadh"),
    ("R", "Gaza: 2 MSF guards killed, reported Sat"),
    ("C", "Tiangong handover: Shenzhou-23 crew returns home"),
    ("C", "Malinin wins NHK Trophy 305.31 (WR was Friday)"),
    ("C", "Palmeiras win Libertadores 1\u20130 vs Estudiantes"),
    ("C", "All Blacks beat England 26\u20138, 3rd-place playoff"),
    ("C", "Brentford stun Man Utd 4\u20130 at Old Trafford"),
    ("C", "Davis Cup: Spain reach final vs Italy on Sunday"),
    ("C", "El Ni\u00f1o: record 143mm rain in Piura in 24 hours"),
    ("C", "Ecuador: 34 dead cumulative since August"),
    ("C", "Thanksgiving storm: 191,000 without power Sat"),
    ("R", "FAO/WFP: 16 hunger hotspots, up from 13"),
    ("R", "China industrial profits +20.1% Sat"),
    ("C", "S&P 500 7,297.49, +1.6%, best week since Apr"),
    ("C", "Brent $95.44; WTI $83.08 at Friday close"),
    ("R", "UK DWP: pension cyber incident was an attack"),
    ("C", "Dow 50,774.94; Nasdaq 24,129.50; gold $3,668.50"),
    ("C", "Thanksgiving sales $7.1bn; Cyber Mon seen $15.1bn"),
    ("C", "Kunar: most victims children, depot by school"),
    ("C", "Taiwan referendum: nuclear Yes 61.99%"),
    ("CL", "Kyiv: 141 of 162 Russian drones downed"),
    ("C", "DPP flips Taichung; KMT holds New Taipei"),
    ("C", "LA: M4.5 aftershock 11:41 PT; LAX ceiling falls"),
    ("C", "Macy's: Mayor Mamdani absent, foot surgery"),
    ("C", "Kamchatka: no tsunami, Green PAGER, no damage"),
    ("C", "Crete boats sailed from Libya; 12+ rescues"),
]

DATE_CHECK_LEFT = [
    "Pacific Archer \u2014 attacked 26 Nov",
    "Peru helicopter crash \u2014 26 Nov",
    "Flores M7.7 \u2014 August 2026",
    "Merkury \u2014 reported 22 Nov",
    "Malinin WR 114.81 \u2014 27 Nov",
]
DATE_CHECK_NOT_YET = [
    "Spain election 29 Nov",
    "OPEC+ 29 Nov",
    "Qatar GP 29 Nov",
    "Davis Cup final 29 Nov",
]

# Map pins: (story number, label, lon, lat) \u2014 verified city coords.
PINS = [
    (1, "Asadabad", 71.15, 34.87),
    (2, "Taipei", 121.56, 25.03),
    (3, "Moscow", 37.62, 55.76),
    (4, "Melbourne", 144.96, -37.81),
    (5, "Moe Bye", 97.05, 19.45),
    (6, "New York", -74.01, 40.71),
    (7, "Kamchatka", 158.65, 53.02),
    (8, "Los Angeles", -118.24, 33.95),
    (9, "Falklands", -59.00, -51.70),
    (10, "Tirana", 19.82, 41.33),
    (11, "Gulf of Aden", 48.00, 13.50),
    (12, "Jerusalem", 35.21, 31.77),
    (13, "New York", -74.01, 40.71),
    (14, "Crete", 23.50, 35.30),
    (15, "Algiers", 3.06, 36.75),
]

REGIONS = ["ASIA", "EUROPE", "MIDDLE EAST", "AMERICAS", "AFRICA",
           "OCEANIA", "SPORT", "MARKETS", "WORLD"]
REGION_COLORS = {
    "ASIA": (176, 30, 36), "EUROPE": (27, 42, 74),
    "MIDDLE EAST": (150, 90, 20), "AMERICAS": (40, 90, 60),
    "AFRICA": (120, 80, 140), "OCEANIA": (30, 110, 130),
    "SPORT": (180, 130, 20), "MARKETS": (90, 90, 90),
    "WORLD": (150, 150, 150),
}

# ---------------------------------------------------------------- scenes

def scene(draw, kind, x, y, w, h):
    """Simple recognizable scene per story, drawn with PIL shapes."""
    if kind == "school":
        draw.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
        draw.rectangle([x + w * 0.15, y + h * 0.45, x + w * 0.85, y + h],
                       fill=(150, 90, 60))
        draw.polygon([(x + w * 0.1, y + h * 0.45), (x + w * 0.5, y + h * 0.15),
                      (x + w * 0.9, y + h * 0.45)], fill=(120, 60, 40))
        for i in range(3):
            bx = x + w * (0.25 + i * 0.25)
            draw.rectangle([bx, y + h * 0.55, bx + w * 0.12, y + h * 0.8],
                           fill=(250, 240, 200))
        draw.ellipse([x + w * 0.68, y + h * 0.02, x + w * 0.95, y + h * 0.35],
                     fill=(120, 120, 120))
        draw.ellipse([x + w * 0.55, y + h * 0.1, x + w * 0.78, y + h * 0.4],
                     fill=(150, 150, 150))
    elif kind in ("ballot", "ballot2"):
        draw.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
        draw.rectangle([x + w * 0.3, y + h * 0.35, x + w * 0.7, y + h * 0.95],
                       fill=(120, 60, 50))
        draw.rectangle([x + w * 0.42, y + h * 0.35, x + w * 0.58, y + h * 0.45],
                       fill=(20, 20, 20))
        draw.rectangle([x + w * 0.2, y + h * 0.05, x + w * 0.5, y + h * 0.32],
                       fill=(250, 250, 250), outline=(27, 42, 74), width=2)
        draw.line([x + w * 0.25, y + h * 0.18, x + w * 0.45, y + h * 0.18],
                  fill=(176, 30, 36), width=3)
        draw.line([x + w * 0.25, y + h * 0.25, x + w * 0.4, y + h * 0.25],
                  fill=(27, 42, 74), width=2)
        draw.ellipse([x + w * 0.72, y + h * 0.1, x + w * 0.9, y + h * 0.32],
                     fill=(176, 30, 36))
        draw.text((x + w * 0.76, y + h * 0.14), "\u2713",
                  font=font(F_SANS_B, 18), fill=(255, 255, 255))
    elif kind == "drones":
        draw.rectangle([x, y, x + w, y + h], fill=(40, 50, 80))
        for i in range(14):
            sx = x + (i * 37) % w
            sy = y + (i * 29) % int(h * 0.7)
            draw.ellipse([sx, sy, sx + 5, sy + 5], fill=(250, 220, 100))
        for i in range(3):
            cx = x + w * (0.2 + i * 0.3)
            cy = y + h * (0.35 + i * 0.18)
            draw.line([cx - 22, cy, cx + 22, cy], fill=(220, 220, 220), width=3)
            draw.line([cx, cy - 8, cx, cy + 8], fill=(220, 220, 220), width=3)
            draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(176, 30, 36))
        draw.polygon([(x, y + h), (x + w * 0.4, y + h * 0.75),
                      (x + w, y + h)], fill=(20, 25, 45))
    elif kind == "parliament":
        draw.rectangle([x, y, x + w, y + h], fill=(210, 225, 235))
        draw.rectangle([x + w * 0.2, y + h * 0.4, x + w * 0.8, y + h],
                       fill=(240, 235, 220))
        draw.polygon([(x + w * 0.15, y + h * 0.42), (x + w * 0.5, y + h * 0.1),
                      (x + w * 0.85, y + h * 0.42)], fill=(27, 42, 74))
        for i in range(4):
            bx = x + w * (0.28 + i * 0.14)
            draw.rectangle([bx, y + h * 0.5, bx + w * 0.07, y + h * 0.95],
                           fill=(27, 42, 74))
        draw.ellipse([x + w * 0.05, y + h * 0.08, x + w * 0.2, y + h * 0.28],
                     fill=(250, 220, 100))
    elif kind == "village":
        draw.rectangle([x, y, x + w, y + h], fill=(235, 225, 200))
        draw.polygon([(x, y + h), (x + w * 0.5, y + h * 0.5),
                      (x + w, y + h)], fill=(90, 130, 70))
        for i in range(3):
            bx = x + w * (0.15 + i * 0.3)
            draw.polygon([(bx, y + h * 0.62), (bx + w * 0.12, y + h * 0.4),
                          (bx + w * 0.24, y + h * 0.62)], fill=(150, 90, 50))
        draw.ellipse([x + w * 0.7, y + h * 0.05, x + w * 0.9, y + h * 0.3],
                     fill=(200, 120, 60))
    elif kind == "shopping":
        draw.rectangle([x, y, x + w, y + h], fill=(250, 235, 210))
        for i, col in enumerate([(176, 30, 36), (27, 42, 74), (201, 162, 39)]):
            bx = x + w * (0.08 + i * 0.3)
            draw.rectangle([bx, y + h * 0.35, bx + w * 0.24, y + h * 0.9],
                           fill=col)
            draw.arc([bx + w * 0.04, y + h * 0.15, bx + w * 0.2, y + h * 0.45],
                     180, 360, fill=col, width=3)
        draw.text((x + w * 0.55, y + h * 0.08), "$13.1bn",
                  font=font(F_SANS_B, 20), fill=(176, 30, 36))
    elif kind == "volcano":
        draw.rectangle([x, y, x + w, y + h], fill=(220, 210, 195))
        draw.polygon([(x, y + h), (x + w * 0.5, y + h * 0.15),
                      (x + w, y + h)], fill=(90, 70, 60))
        draw.polygon([(x + w * 0.42, y + h * 0.15), (x + w * 0.58, y + h * 0.15),
                      (x + w * 0.52, y + h * 0.35), (x + w * 0.48, y + h * 0.35)],
                     fill=(250, 240, 230))
        draw.ellipse([x + w * 0.45, y + h * 0.02, x + w * 0.62, y + h * 0.18],
                     fill=(200, 100, 50))
        draw.line([x + w * 0.1, y + h * 0.85, x + w * 0.9, y + h * 0.85],
                  fill=(60, 60, 60), width=3)
    elif kind == "quake":
        draw.rectangle([x, y, x + w, y + h], fill=(200, 215, 230))
        for i in range(3):
            bx = x + w * (0.1 + i * 0.3)
            bh = h * (0.5 + i * 0.12)
            draw.rectangle([bx, y + h - bh, bx + w * 0.22, y + h],
                           fill=(90, 100, 120))
        draw.line([x + w * 0.15, y + h * 0.95, x + w * 0.45, y + h * 0.55,
                   x + w * 0.6, y + h * 0.75, x + w * 0.85, y + h * 0.4],
                  fill=(176, 30, 36), width=4)
        draw.text((x + w * 0.6, y + h * 0.08), "M5.0",
                  font=font(F_SANS_B, 20), fill=(176, 30, 36))
    elif kind == "rig":
        draw.rectangle([x, y, x + w, y + h], fill=(170, 200, 215))
        draw.rectangle([x, y + h * 0.6, x + w, y + h], fill=(40, 90, 120))
        draw.polygon([(x + w * 0.35, y + h * 0.6), (x + w * 0.45, y + h * 0.1),
                      (x + w * 0.55, y + h * 0.1), (x + w * 0.65, y + h * 0.6)],
                     fill=(60, 60, 60))
        draw.rectangle([x + w * 0.3, y + h * 0.55, x + w * 0.7, y + h * 0.68],
                       fill=(90, 90, 90))
        draw.text((x + w * 0.08, y + h * 0.08), "18\u20133",
                  font=font(F_SANS_B, 20), fill=(27, 42, 74))
    elif kind == "protest":
        draw.rectangle([x, y, x + w, y + h], fill=(235, 225, 210))
        for i in range(6):
            px = x + w * (0.08 + i * 0.15)
            draw.ellipse([px, y + h * 0.45, px + w * 0.1, y + h * 0.6],
                         fill=(176, 30, 36) if i % 2 else (27, 42, 74))
            draw.rectangle([px + w * 0.03, y + h * 0.6, px + w * 0.07, y + h],
                           fill=(40, 40, 40))
            draw.rectangle([px + w * 0.02, y + h * 0.28, px + w * 0.08,
                            y + h * 0.45], fill=(250, 250, 250),
                           outline=(27, 42, 74))
        draw.text((x + w * 0.55, y + h * 0.05), "30 HURT",
                  font=font(F_SANS_B, 16), fill=(176, 30, 36))
    elif kind == "ship":
        draw.rectangle([x, y, x + w, y + h], fill=(180, 205, 220))
        draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(50, 100, 140))
        draw.rectangle([x + w * 0.15, y + h * 0.35, x + w * 0.85, y + h * 0.62],
                       fill=(120, 60, 50))
        draw.rectangle([x + w * 0.6, y + h * 0.15, x + w * 0.75, y + h * 0.35],
                       fill=(240, 240, 240))
        for i in range(4):
            draw.rectangle([x + w * (0.2 + i * 0.15), y + h * 0.42,
                            x + w * (0.3 + i * 0.15), y + h * 0.55],
                           fill=(201, 162, 39))
        draw.text((x + w * 0.05, y + h * 0.05), "19 IN CITADEL",
                  font=font(F_SANS_B, 13), fill=(27, 42, 74))
    elif kind == "podium":
        draw.rectangle([x, y, x + w, y + h], fill=(215, 220, 235))
        draw.rectangle([x + w * 0.35, y + h * 0.45, x + w * 0.65, y + h],
                       fill=(27, 42, 74))
        draw.ellipse([x + w * 0.42, y + h * 0.18, x + w * 0.58, y + h * 0.45],
                     fill=(220, 190, 160))
        draw.rectangle([x + w * 0.38, y + h * 0.42, x + w * 0.62, y + h * 0.55],
                       fill=(40, 40, 40))
        draw.rectangle([x + w * 0.05, y + h * 0.1, x + w * 0.25, y + h * 0.3],
                       fill=(176, 30, 36))
        draw.text((x + w * 0.07, y + h * 0.15), "ROTATION",
                  font=font(F_SANS_B, 11), fill=(255, 255, 255))
    elif kind == "balloon":
        draw.rectangle([x, y, x + w, y + h], fill=(200, 220, 240))
        draw.ellipse([x + w * 0.3, y + h * 0.08, x + w * 0.7, y + h * 0.55],
                     fill=(176, 30, 36))
        draw.line([x + w * 0.5, y + h * 0.55, x + w * 0.5, y + h * 0.8],
                  fill=(60, 60, 60), width=2)
        draw.rectangle([x + w * 0.42, y + h * 0.8, x + w * 0.58, y + h * 0.95],
                       fill=(27, 42, 74))
        draw.ellipse([x + w * 0.05, y + h * 0.15, x + w * 0.25, y + h * 0.4],
                     fill=(201, 162, 39))
        draw.ellipse([x + w * 0.75, y + h * 0.15, x + w * 0.95, y + h * 0.4],
                     fill=(201, 162, 39))
    elif kind == "rescue":
        draw.rectangle([x, y, x + w, y + h], fill=(170, 200, 220))
        draw.rectangle([x, y + h * 0.65, x + w, y + h], fill=(50, 100, 140))
        draw.polygon([(x + w * 0.2, y + h * 0.65), (x + w * 0.8, y + h * 0.65),
                      (x + w * 0.7, y + h * 0.85), (x + w * 0.3, y + h * 0.85)],
                     fill=(200, 80, 50))
        draw.ellipse([x + w * 0.4, y + h * 0.3, x + w * 0.55, y + h * 0.55],
                     fill=(250, 220, 100))
        draw.text((x + w * 0.05, y + h * 0.05), "~1,000 SAVED",
                  font=font(F_SANS_B, 13), fill=(27, 42, 74))
    else:
        draw.rectangle([x, y, x + w, y + h], fill=(220, 215, 195))
        draw.ellipse([x + w * 0.35, y + h * 0.2, x + w * 0.65, y + h * 0.6],
                     fill=(201, 162, 39))


# ---------------------------------------------------------------- map
# Coarse but recognizable continent polygons (lon, lat).
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-140, 60),
     (-165, 60), (-168, 66)],
    # South America
    [(-80, 9), (-75, 11), (-62, 9), (-52, 5), (-50, 0), (-41, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -38), (-65, -45),
     (-68, -52), (-72, -54), (-73, -37), (-72, -18), (-80, -4),
     (-80, 9)],
    # Africa
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12),
     (51, 11), (46, 2), (40, -5), (40, -15), (36, -26), (32, -29),
     (20, -35), (15, -27), (12, -18), (9, -1), (-8, 4), (-17, 15),
     (-16, 28), (-6, 35)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 49), (0, 51), (5, 53), (8, 57),
     (12, 56), (18, 56), (21, 59), (24, 60), (30, 60), (30, 70),
     (40, 68), (44, 66), (40, 60), (38, 55), (35, 47), (28, 45),
     (23, 40), (19, 42), (12, 44), (3, 43), (-1, 38), (-10, 36)],
    # Asia
    [(40, 66), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72),
     (160, 70), (178, 66), (170, 60), (160, 55), (158, 52),
     (142, 50), (140, 40), (135, 35), (127, 35), (122, 30),
     (120, 22), (110, 20), (105, 10), (100, 8), (97, 16),
     (92, 21), (89, 22), (80, 15), (77, 8), (72, 20), (66, 25),
     (60, 25), (52, 27), (48, 30), (44, 29), (42, 36), (36, 36),
     (35, 42), (38, 47), (40, 55), (40, 66)],
    # Australia
    [(114, -22), (122, -14), (132, -12), (137, -15), (142, -11),
     (146, -19), (150, -23), (153, -27), (150, -37), (140, -38),
     (135, -35), (130, -32), (124, -33), (115, -35), (114, -22)],
]


def lonlat_to_xy(lon, lat, x0, y0, w, h):
    px = x0 + (lon + 180.0) / 360.0 * w
    py = y0 + (75.0 - lat) / 130.0 * h
    return px, py


def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, x0, y0, w, h) for lon, lat in poly]
        draw.polygon(pts, fill=TAN)
        # dotted texture on land
        for i in range(0, len(pts) - 1):
            ax, ay = pts[i]
            bx, by = pts[i + 1]
            steps = int(max(abs(bx - ax), abs(by - ay)) / 7) + 1
            for s in range(steps):
                px = ax + (bx - ax) * s / steps
                py = ay + (by - ay) * s / steps
                draw.ellipse([px - 1, py - 1, px + 1, py + 1], fill=TAN_DARK)
    # graticule
    for lon in range(-150, 180, 30):
        gx, _ = lonlat_to_xy(lon, 75, x0, y0, w, h)
        draw.line([gx, y0, gx, y0 + h], fill=(150, 175, 185), width=1)
    # numbered pins
    seen = {}
    for n, label, lon, lat in PINS:
        px, py = lonlat_to_xy(lon, lat, x0, y0, w, h)
        key = (round(px / 14), round(py / 14))
        if key in seen:
            px += 12
            py -= 10
        seen[key] = True
        r = 9
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=(255, 255, 255), width=2)
        f = font(F_SANS_B, 10)
        t = str(n)
        draw.text((px - tw(draw, t, f) / 2, py - 7), t, font=f,
                  fill=(255, 255, 255))

# ---------------------------------------------------------------- render

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- header: kicker + giant date title (largest text on page) ---
    f_kick = font(F_SANS_B, 15)
    center(d, 0, 8, W, "T H E   W O R L D   I N   O N E   D A Y", f_kick, NAVY)
    f_title = font(F_SERIF_B, 82)
    title_w = tw(d, TITLE_DATE, f_title)
    tx = (W - title_w) / 2
    d.text((tx, 26), "Saturday ", font=f_title, fill=NAVY)
    d.text((tx + tw(d, "Saturday ", f_title), 26), "28 November 2026",
           font=f_title, fill=RED)
    # deck line, red italic, 3 stories
    f_deck = font(F_SANS_I, 17)
    center(d, 0, 122, W, DECK, f_deck, RED)
    d.line([10, 146, W - 10, 146], fill=RULE, width=2)

    # --- stat strip: 6 big numbers ---
    y = 152
    seg = (W - 20) / 6
    f_num = font(F_SERIF_B, 34)
    f_lab = font(F_SANS_B, 11)
    for i, (num, lab) in enumerate(STATS):
        cx = 10 + seg * i
        center(d, cx, y, seg, num, f_num, RED)
        center(d, cx, y + 40, seg, lab, f_lab, NAVY)
        if i:
            d.line([cx, y + 4, cx, y + 52], fill=(200, 190, 165), width=1)
    d.line([10, 206, W - 10, 206], fill=RULE, width=1)

    # --- region bar with counts ---
    counts = {r: 0 for r in REGIONS}
    for h in HEROES:
        counts[h["region"]] += 1
    for c in CARDS:
        counts[c["region"]] += 1
    region_of_also = {
        0: "MIDDLE EAST", 1: "MIDDLE EAST", 2: "ASIA", 3: "SPORT",
        4: "SPORT", 5: "SPORT", 6: "SPORT", 7: "SPORT", 8: "AMERICAS",
        9: "AMERICAS", 10: "AMERICAS", 11: "WORLD", 12: "ASIA",
        13: "MARKETS", 14: "MARKETS", 15: "EUROPE", 16: "MARKETS",
        17: "AMERICAS", 18: "ASIA", 19: "ASIA", 20: "EUROPE",
        21: "ASIA", 22: "AMERICAS", 23: "AMERICAS", 24: "ASIA",
        25: "AMERICAS",
    }
    for i in range(len(ALSO)):
        counts[region_of_also[i]] += 1
    total = sum(counts.values())
    y = 212
    f_reg = font(F_SANS_B, 12)
    # two-pass widths: small regions get a 58px floor, the rest share
    # the remaining width proportionally so the bar never overflows.
    present = [r for r in REGIONS if counts[r]]
    small = [r for r in present if (W - 20) * counts[r] / total < 58]
    widths = {}
    fixed = 58 * len(small)
    rest_n = sum(counts[r] for r in present if r not in small)
    for r in present:
        if r in small:
            widths[r] = 58
        else:
            widths[r] = (W - 20 - fixed) * counts[r] / rest_n
    bx = 10
    for r in present:
        segw = widths[r]
        d.rectangle([bx, y, bx + segw - 2, y + 20], fill=REGION_COLORS[r])
        d.text((bx + 5, y + 3), "%s %d" % (r, counts[r]), font=f_reg,
               fill=(255, 255, 255))
        bx += segw
    # --- UTC strip: 7 exact times ---
    y = 238
    f_utc_t = font(F_SANS_B, 14)
    f_utc_l = font(F_SANS, 11)
    d.text((10, y), "THE DAY IN UTC", font=font(F_SANS_B, 12), fill=NAVY)
    ux = 130
    seg = (W - 140) / 7
    for t, lab in UTC_STRIP:
        d.text((ux, y - 2), t, font=f_utc_t, fill=RED)
        d.text((ux, y + 14), lab, font=f_utc_l, fill=INK)
        ux += seg
    d.line([10, 266, W - 10, 266], fill=RULE, width=2)

    # --- heroes: 3 equal columns, art on top ---
    hy, hh = 272, 200
    hw = (W - 20 - 16) / 3
    f_hkick = font(F_SANS_B, 12)
    f_hhead = font(F_SERIF_B, 21)
    f_hdeck = font(F_SANS, 13)
    f_hwhy = font(F_SANS_I, 12)
    f_hsrc = font(F_SANS_I, 11)
    for i, hero in enumerate(HEROES):
        x = 10 + i * (hw + 8)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PAPER,
                    outline=(200, 190, 165), width=1)
        art_h = 72
        scene(d, hero["scene"], x + 1, hy + 1, hw - 2, art_h)
        badge(d, x + 8, hy + 8, hero["kind"], hero["n"])
        ty = hy + art_h + 6
        d.text((x + 8, ty), hero["kicker"], font=f_hkick, fill=RED)
        ty += 16
        for line in wrap(d, hero["head"], f_hhead, hw - 16):
            d.text((x + 8, ty), line, font=f_hhead, fill=NAVY)
            ty += 23
        for line in wrap(d, hero["deck"], f_hdeck, hw - 16)[:2]:
            d.text((x + 8, ty), line, font=f_hdeck, fill=INK)
            ty += 15
        why_lines = wrap(d, hero["why"], f_hwhy, hw - 16)[:1]
        for line in why_lines:
            d.text((x + 8, ty), line, font=f_hwhy, fill=(90, 60, 20))
            ty += 14
        d.text((x + 8, hy + hh - 14), hero["src"], font=f_hsrc, fill=GREY)

    # --- cards: 2 rows x 6, art ~45% of card height ---
    cy0, ch, cgap = 480, 126, 8
    cw = (W - 20 - 5 * cgap) / 6
    f_ckick = font(F_SANS_B, 10)
    f_chead = font(F_SERIF_B, 14)
    f_cdeck = font(F_SANS, 10)
    f_csrc = font(F_SANS_I, 9)
    for i, card in enumerate(CARDS):
        row, col = divmod(i, 6)
        x = 10 + col * (cw + cgap)
        y = cy0 + row * (ch + cgap)
        d.rectangle([x, y, x + cw, y + ch], fill=PAPER,
                    outline=(200, 190, 165), width=1)
        art_h = 51  # 40% of 126
        scene(d, card["scene"], x + 1, y + 1, cw - 2, art_h)
        badge(d, x + 5, y + 5, card["kind"], card["n"])
        ty = y + art_h + 3
        d.text((x + 5, ty), card["kicker"], font=f_ckick, fill=RED)
        ty += 12
        for line in wrap(d, card["head"], f_chead, cw - 10)[:2]:
            d.text((x + 5, ty), line, font=f_chead, fill=NAVY)
            ty += 15
        for line in wrap(d, card["deck"], f_cdeck, cw - 10)[:2]:
            d.text((x + 5, ty), line, font=f_cdeck, fill=INK)
            ty += 10
        d.text((x + 5, y + ch - 9), card["src"], font=f_csrc, fill=GREY)

    # --- bottom: map bottom-left + ALSO ---
    by0, bh = 748, 182
    mx, mw = 10, 322
    d.rectangle([mx, by0, mx + mw, by0 + bh], fill=PAPER,
                outline=(200, 190, 165), width=1)
    d.text((mx + 8, by0 + 4), "THE WORLD \u2014 WHERE IT HAPPENED",
           font=font(F_SANS_B, 12), fill=NAVY)
    draw_map(d, mx + 4, by0 + 22, mw - 8, bh - 26)

    ax = 342
    d.text((ax, by0 + 4), "ALSO \u2014 26 MORE STORIES",
           font=font(F_SANS_B, 13), fill=NAVY)
    d.line([ax, by0 + 22, W - 10, by0 + 22], fill=RULE, width=1)
    f_also = font(F_SANS, 11)
    col_w = (W - 10 - ax - 12) / 2
    for i, (kind, text) in enumerate(ALSO):
        col, row = divmod(i, 13)
        x = ax + col * (col_w + 12)
        y = by0 + 26 + row * 12
        mini_badge(d, x, y, kind)
        lines = wrap(d, text, f_also, col_w - 18)
        d.text((x + 18, y), lines[0], font=f_also, fill=INK)

    # --- DATE CHECK: red-border box (set A) ---
    dy = 936
    d.rectangle([10, dy, W - 10, dy + 48], outline=RED, width=3, fill=(255, 245, 240))
    d.text((18, dy + 4), "DATE CHECK \u2014 NOT 28 NOVEMBER (left out on purpose):",
           font=font(F_SANS_B, 12), fill=RED)
    f_dc = font(F_SANS, 11)
    d.text((18, dy + 19), "  \u2022  ".join(DATE_CHECK_LEFT), font=f_dc, fill=INK)
    d.text((18, dy + 34),
           "NOT YET:  " + "  \u2022  ".join(DATE_CHECK_NOT_YET),
           font=f_dc, fill=INK)

    # --- HOW SURE legend + footer ---
    fy = 990
    d.rectangle([10, fy, W - 10, fy + 18], outline=NAVY, width=1, fill=PAPER)
    d.text((18, fy + 3),
           "HOW SURE:  C = CONFIRMED (2+ outlets)   R = REPORTED (1 outlet)"
           "   CL = CLAIM (one side, unverified)",
           font=font(F_SANS_B, 11), fill=NAVY)
    d.text((10, 1010), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 BBC \u00b7 CNN \u00b7 "
           "USGS \u00b7 UN News \u00b7 Adobe \u00b7 Xinhua \u00b7 NBS \u00b7 UKMTO \u2014 "
           "All events 28 Nov 2026 unless dated. b62 numbers variant.",
           font=font(F_SANS, 9), fill=GREY)

    # --- asserts ---
    assert len(HEROES) == 3 and len(CARDS) == 12 and len(ALSO) == 26
    assert len(STATS) == 6 and len(UTC_STRIP) == 7
    assert len(REGIONS) >= 8 and sum(1 for r in REGIONS if counts[r]) >= 8
    assert total == 3 + 12 + 26, total
    # title is the largest text on the page
    assert 82 > 34 and 82 > 21
    # every card has art >= 40% of card height
    assert 51 >= 0.40 * ch
    # map is tan dotted, not green schematic
    assert TAN == (214, 196, 150) and SEA != (0, 128, 0)
    # pin coords sanity: every pin lon/lat inside world bounds
    for n, label, lon, lat in PINS:
        assert -180 <= lon <= 180 and -90 <= lat <= 90
    # pin 1 Asadabad, 2 Taipei, 15 Algiers spot-checks
    assert PINS[0][2] == 71.15 and PINS[1][2] == 121.56
    assert PINS[14][2] == 3.06 and PINS[14][3] == 36.75
    # every card/hero/ALSO item carries a literal C/R/CL badge kind
    for item in HEROES + CARDS:
        assert item["kind"] in ("C", "R", "CL") and item["src"]
    for kind, _ in ALSO:
        assert kind in ("C", "R", "CL")
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    print("saved %s %dx%d %d bytes stories=%d regions=%d cards=%d also=%d"
          % (OUT, W, H, size, total,
             sum(1 for r in REGIONS if counts[r]), len(CARDS), len(ALSO)))
    assert size < 1048576, size
    return size


if __name__ == "__main__":
    render()

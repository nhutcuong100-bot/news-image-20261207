#!/usr/bin/env python3
"""Render 3 clean-broadsheet variants for news-image Monday 7 December 2026.
PIL only, deterministic, no network, no clock. Facts verified in-session from
the sources named in news-image-20261207-research.md (press time 17:30 UTC).
Usage: python3 render.py <va|vb|vc> <out.png>
Gate: 1024x1024 PNG, <= 1 MiB.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 248)
INK = (20, 20, 20)
GREY = (92, 92, 88)
RED = (178, 28, 28)
NAVY = (26, 58, 92)
STEEL = (58, 74, 107)
GOLD = (201, 162, 39)
RULE = (20, 20, 20)
LIGHT = (238, 236, 230)
LINE = (190, 188, 182)
GREEN = (26, 110, 60)
DARK = (22, 35, 63)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, font, maxw, fill=INK, leading=None):
    lh = leading or int(font.size * 1.28)
    for ln in wrap(d, text, font, maxw):
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


def masthead(d):
    d.text((W // 2, 22), "THE MONDAY WORLD", font=F(SERIFB, 40),
           fill=INK, anchor="ma")
    d.text((W // 2, 74),
           "MONDAY, 7 DECEMBER 2026  \u2022  NEWS AS REPORTED BY 17:30 UTC",
           font=F(SANS, 16), fill=GREY, anchor="ma")
    d.line([(36, 102), (988, 102)], fill=RULE, width=3)
    d.line([(36, 108), (988, 108)], fill=RULE, width=1)


def footer(d, y=950):
    d.line([(36, y), (988, y)], fill=RULE, width=1)
    y += 8
    y = para(d, 36, y,
             "DATE CHECK: Wall Street, chess and Bitcoin are Monday 7 December "
             "2026 (UTC). The Gambia count, Schumer, Eisenkot, MH370, the Pope, "
             "Zelenskiy and Bondi closed on Sunday 6 December and are dated as "
             "such on their cards.",
             F(SANS, 12), 952, leading=15)
    y = para(d, 36, y + 2,
             "Page rendered in code (no image model). Sources: MarketWatch, "
             "Reuters, AP, NYT, CNN, Chess.com, FERZ, Finnhub/Binance, IEC via "
             "The Alkamba Times. Compiled 6 Dec 2026, 17:30 UTC \u2022 THE MONDAY WORLD",
             F(SANS, 11), 952, leading=14)
    return y


def kicker(d, x, y, text, fill=RED):
    d.text((x, y), text, font=F(SANSB, 13), fill=fill)
    return y + 17


def headline(d, x, y, text, size, maxw, font_path=SERIFB, leading=None):
    lh = leading or int(size * 1.12)
    for ln in wrap(d, text, F(font_path, size), maxw):
        d.text((x, y), ln, font=F(font_path, size), fill=INK)
        y += lh
    return y


def source(d, x, y, text):
    d.text((x, y), text, font=F(SANS, 11), fill=GREY)
    return y + 14


def rule(d, y):
    d.line([(36, y), (988, y)], fill=RULE, width=1)
    return y + 10


# ---------------- scenes (drawn, PIL primitives) ----------------

def scene_wallst_big(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=DARK)
    # skyline
    import random
    rnd = random.Random(7)
    bx = x + 12
    while bx < x + w - 40:
        bw = rnd.randint(22, 44)
        bh = rnd.randint(40, 110)
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(38, 54, 92))
        for wy in range(y + h - bh + 8, y + h - 8, 14):
            for wx in range(bx + 5, bx + bw - 4, 10):
                if rnd.random() < 0.5:
                    d.rectangle([wx, wy, wx + 4, wy + 6], fill=GOLD)
        bx += bw + 6
    # clock: 9 p.m.
    cx, cy, r = x + w - 105, y + 62, 52
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(253, 252, 248),
              outline=GOLD, width=4)
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        d.line([(cx + int(0.85 * r * math.sin(a)), cy - int(0.85 * r * math.cos(a))),
                (cx + int(0.95 * r * math.sin(a)), cy - int(0.95 * r * math.cos(a)))],
               fill=INK, width=3)
    d.line([(cx, cy), (cx, cy - 30)], fill=INK, width=4)      # to 12
    d.line([(cx, cy), (cx - 30, cy)], fill=INK, width=4)      # to 9
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    d.text((cx, cy + r + 8), "", font=F(SANSB, 15), fill=(253, 252, 248),
           anchor="ma")
    # ticker tape
    ty = y + h - 26
    d.rectangle([x, ty, x + w, y + h], fill=(16, 26, 46))
    d.text((x + 12, ty + 5), "23/5 TRADING  \u25b2  NIGHT 9 P.M.\u20134 A.M. ET  \u25b2  02:00 UTC MONDAY",
           font=F(SANSB, 13), fill=GOLD)


def scene_strip_wallst(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=DARK)
    for i, (bx, bh, col) in enumerate([(0, 14, GREEN), (1, 20, RED), (2, 10, GREEN),
                                       (3, 24, GREEN), (4, 16, RED)]):
        px = x + 12 + i * 16
        d.rectangle([px, y + h - 6 - bh, px + 10, y + h - 6], fill=col)
    d.ellipse([x + w - 34, y + 4, x + w - 10, y + 28], outline=GOLD, width=2)
    d.line([(x + w - 22, y + 16), (x + w - 22, y + 8)], fill=(253, 252, 248), width=2)
    d.line([(x + w - 22, y + 16), (x + w - 30, y + 16)], fill=(253, 252, 248), width=2)
    d.text((x + 96, y + 8), "23/5", font=F(SANSB, 15), fill=GOLD)


def scene_strip_gambia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    cols = [NAVY, RED, GREEN, (120, 130, 150)]
    for i, col in enumerate(cols):
        cx = x + 22 + i * 34
        d.ellipse([cx - 11, y + 6, cx + 11, y + 28], fill=col)
        d.text((cx, y + 6), "\u2022", font=F(SANSB, 10), fill=(253, 252, 248),
               anchor="ma")
    d.text((x + 150, y + 9), "MARBLES, NOT BALLOTS", font=F(SANSB, 12),
           fill=INK)


def scene_strip_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    d.pieslice([x + 18, y - 6, x + 62, y + 26], 180, 360, fill=INK)
    d.rectangle([x + 16, y + 18, x + 64, y + h - 4], fill=INK)
    for i in range(4):
        d.rectangle([x + 74 + i * 14, y + 10, x + 82 + i * 14, y + h - 4],
                    fill=GREY)
    d.text((x + 140, y + 9), "76  \u2022  50 YEARS", font=F(SANSB, 12), fill=INK)


def scene_strip_knesset(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    rows = [(53, RED), (47, NAVY), (19, GREEN)]
    for i, (v, col) in enumerate(rows):
        d.rectangle([x + 12, y + 5 + i * 10, x + 12 + v * 2.2, y + 12 + i * 10],
                    fill=col)
    d.text((x + 150, y + 9), "61 TO GOVERN", font=F(SANSB, 12), fill=RED)


def scene_strip_coin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=DARK)
    d.ellipse([x + 12, y + 4, x + 38, y + 30], fill=GOLD)
    d.text((x + 25, y + 7), "B", font=F(SANSB, 16), fill=DARK, anchor="ma")
    pts = [(x + 48, y + 24), (x + 90, y + 18), (x + 132, y + 26),
           (x + 174, y + 10), (x + 216, y + 14)]
    d.line(pts, fill=(253, 252, 248), width=2)
    d.text((x + 230, y + 9), "$46,794", font=F(SANSB, 13), fill=GOLD)


def scene_strip_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    s = 8
    for r in range(4):
        for c in range(12):
            if (r + c) % 2 == 0:
                d.rectangle([x + 12 + c * s, y + 2 + r * s,
                             x + 12 + (c + 1) * s, y + 2 + (r + 1) * s],
                            fill=INK)
    d.ellipse([x + 120, y + 6, x + 140, y + 26], fill=NAVY)
    d.ellipse([x + 150, y + 6, x + 170, y + 26], outline=NAVY, width=2)
    d.text((x + 186, y + 9), "5.5\u20133.5", font=F(SANSB, 13), fill=INK)


def scene_strip_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(26, 58, 92))
    d.polygon([(x + 20, y + 22), (x + 90, y + 22), (x + 78, y + 30),
               (x + 32, y + 30)], fill=(253, 252, 248))
    d.rectangle([x + 46, y + 8, x + 58, y + 22], fill=(253, 252, 248))
    d.line([(x + 110, y + 28), (x + w - 12, y + 28)], fill=(253, 252, 248),
           width=2)
    d.text((x + 120, y + 9), "15,000 SQ KM", font=F(SANSB, 12),
           fill=(253, 252, 248))


def scene_strip_vatican(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    d.pieslice([x + 18, y - 6, x + 58, y + 24], 180, 360, fill=NAVY)
    d.rectangle([x + 16, y + 16, x + 60, y + h - 4], fill=NAVY)
    d.line([(x + 76, y + 26), (x + w - 12, y + 26)], fill=NAVY, width=2)
    d.text((x + 84, y + 9), "ANGELUS \u2022 SUNDAY", font=F(SANSB, 12), fill=INK)


# ---------------- shared card data ----------------

CARDS = [
    ("USA \u2014 WASHINGTON", "Schumer to quit in 2028: \u2018pass the torch\u2019",
     "Senate Democratic leader, 76, will not seek re-election in 2028. "
     "\u201cIt\u2019s time to pass the torch,\u201d he told the NYT.",
     "NY Times; CNN \u2014 6 Dec 2026", scene_strip_capitol),
    ("ISRAEL \u2014 JERUSALEM", "Eisenkot\u2019s midnight deadline: 47 seats, 61 needed",
     "His mandate ends at midnight Sunday. Netanyahu\u2019s bloc holds 53; "
     "he can ask Herzog for 14 more days.",
     "AP \u2014 6 Dec 2026", scene_strip_knesset),
    ("MARKETS \u2014 BITCOIN", "Bitcoin steadies near $46,800 after crash",
     "Recovered from a $40,782 low on Saturday. Deribit options expire "
     "Monday 08:00 UTC; StanChart cut its target to $60,000.",
     "Finnhub/Binance \u2014 6 Dec 2026", scene_strip_coin),
    ("CHESS \u2014 GENEVA", "Game 11 today: Sindarov two points from title",
     "Sindarov leads 5.5\u20133.5 after nine games. Game 11 is Monday; he "
     "needs two more points for the title.",
     "Chess.com; FERZ \u2014 7 Dec 2026", scene_strip_chess),
    ("AVIATION \u2014 INDIAN OCEAN", "Hunt for MH370 resumes after 12 years",
     "Ocean Infinity\u2019s Armada 86 05 is back searching a 15,000 sq km "
     "zone. Malaysia pays $70m only if found. 239 aboard.",
     "Reuters \u2014 6 Dec 2026", scene_strip_ship),
    ("VATICAN \u2014 ST PETER\u2019S", "Pope: no reason justifies attacks on civilians",
     "Leo XIV condemned strikes on Ukrainian civilians and urged urgent "
     "aid for Gaza flooding. At least 12 were killed.",
     "Reuters \u2014 6 Dec 2026", scene_strip_vatican),
]

ALSO_LINES = [
    "Zelenskiy urges the US to change tactics on Russia as near-daily strikes "
    "hit infrastructure (Reuters).",
    "Bondi: a 32-year-old man was arrested hours before the \u201cWe Are One\u201d "
    "memorial; items checked and declared safe (NSW Police).",
]


def grid_cards(d, y, ch=114):
    cw, gx, gy = 466, 20, 6
    for i, (kick, head, body, src, scene) in enumerate(CARDS):
        cx = 36 + (i % 2) * (cw + gx)
        cy = y + (i // 2) * (ch + gy)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=LINE, width=1)
        scene(d, cx + 1, cy + 1, cw - 2, 30)
        d.text((cx + 10, cy + 36), kick, font=F(SANSB, 11), fill=RED)
        d.text((cx + 10, cy + 51), head, font=F(SANSB, 15), fill=INK)
        para(d, cx + 10, cy + 71, body, F(SANS, 12), cw - 20, leading=14)
        d.text((cx + 10, cy + ch - 13), src, font=F(SANS, 10), fill=GREY)
    return y + 3 * ch + 2 * gy


def also_box(d, y):
    d.rectangle([36, y, 988, y + 48], fill=LIGHT)
    d.text((48, y + 4), "ALSO \u2014 SUNDAY 6 DECEMBER", font=F(SANSB, 12),
           fill=RED)
    d.text((48, y + 20), ALSO_LINES[0], font=F(SANS, 12), fill=INK)
    d.text((48, y + 35), ALSO_LINES[1], font=F(SANS, 12), fill=INK)
    return y + 48 + 6


def gambia_bars(d, y, h=132):
    """Horizontal bar chart band, full width. Returns y after band."""
    y = kicker(d, 36, y, "THE GAMBIA \u2014 FINAL COUNT  \u2022  100% REPORTING")
    y = headline(d, 36, y, "Barrow tops the final count: 309,674 votes, 39.31%",
                 20, 952, font_path=SANSB)
    y += 2
    rows = [("Barrow (NPP)", 309674, 39.31, NAVY),
            ("Darboe (UDP)", 271822, 34.50, RED),
            ("Bensouda (UNITE)", 104499, 13.26, GREEN),
            ("Gibba (IND)", 88784, 11.27, (120, 130, 150))]
    bx0, bw = 220, 560
    scale = bw / 40.0
    by = y
    for label, votes, pct, col in rows:
        d.text((36, by), label, font=F(SANSB, 13), fill=INK)
        d.rectangle([bx0, by + 1, bx0 + pct * scale, by + 14], fill=col)
        d.text((bx0 + pct * scale + 8, by),
               f"{pct:.2f}%  \u2022  {votes:,}", font=F(SANSB, 13), fill=INK)
        by += 17
    y = by + 4
    y = para(d, 36, y,
             "Turnout 68.72% of 1,146,474 registered voters. Gambians voted "
             "with marbles, not paper ballots, at 1,773 stations.",
             F(SANS, 13), 952, leading=16)
    y = source(d, 36, y + 2, "IEC via The Alkamba Times \u2014 6 Dec 2026, 17:08 GMT")
    return y + 6


# ---------------- V-A: big-scene lead (Wall Street) ----------------

def variant_a(path):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    masthead(d)
    y = 122
    y = kicker(d, 36, y, "LEAD  \u2022  MARKETS \u2014 WALL STREET")
    y = headline(d, 36, y,
                 "Wall Street never sleeps: 23-hour trading starts tonight",
                 28, 952)
    y += 6
    scene_y = y
    scene_wallst_big(d, 36, y, 560, 160)
    body_end = para(d, 612, y + 2,
                    "Nasdaq, NYSE Arca, Cboe EDGX, MEMX and 24X switch on "
                    "23-hour trading, five days a week. The night session "
                    "runs 9 p.m. to 4 a.m. ET, with a one-hour pause at "
                    "8 p.m. Weekly hours rise from 80 to 115; overnight "
                    "was 0.9% of US volume, four-fifths of it from "
                    "Asia-Pacific.",
                    F(SANS, 16), 376, leading=21)
    source(d, 612, body_end + 4, "MarketWatch; Reuters \u2014 7 Dec 2026")
    y = max(scene_y + 160, body_end + 18) + 10
    y = rule(d, y)
    y = gambia_bars(d, y)
    y = rule(d, y)
    y = grid_cards(d, y)
    y = also_box(d, y + 2)
    footer(d)
    im.save(path)
    return im


# ---------------- V-B: chart lead (Gambia bars) ----------------

def variant_b(path):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    masthead(d)
    y = 122
    y = kicker(d, 36, y, "LEAD  \u2022  THE GAMBIA \u2014 FINAL COUNT")
    y = headline(d, 36, y,
                 "Barrow tops Gambia\u2019s final count: 309,674 votes",
                 28, 952)
    y += 6
    body_end = para(d, 36, y,
                    "Barrow, seeking a third term, took 309,674 votes to "
                    "Darboe\u2019s 271,822 in the completed count \u2014 39.31% "
                    "to 34.50%. Bensouda won 13.26% and Gibba 11.27%. "
                    "Turnout was 68.72% of 1,146,474 registered voters. "
                    "Gambians voted with marbles, not paper ballots, at "
                    "1,773 stations.",
                    F(SANS, 15), 380, leading=20)
    source(d, 36, body_end + 4,
           "IEC via The Alkamba Times \u2014 6 Dec 2026, 17:08 GMT")
    # vertical bar chart, right
    cx0, cy1, chw = 460, 335, 520
    vals = [("Barrow", 39.31, NAVY),
            ("Darboe", 34.50, RED),
            ("Bensouda", 13.26, GREEN),
            ("Gibba", 11.27, (120, 130, 150))]
    bw = 92
    gap = (chw - 4 * bw) / 3
    for i, (lab, val, col) in enumerate(vals):
        bx = cx0 + i * (bw + gap)
        bh = val / 40.0 * 120
        d.rectangle([bx, cy1 - bh, bx + bw, cy1], fill=col)
        d.text((bx + bw / 2, cy1 - bh - 20), f"{val:.2f}%",
               font=F(SANSB, 15), fill=INK, anchor="ma")
        d.text((bx + bw / 2, cy1 + 6), f"{lab} {val:.2f}%",
               font=F(SANSB, 12), fill=INK, anchor="ma")
    d.line([(cx0 - 8, cy1), (cx0 + chw, cy1)], fill=RULE, width=2)
    y = max(body_end + 18, cy1 + 22) + 6
    y = rule(d, y)
    # Wall Street band with hours bars (36 px per hour)
    y = kicker(d, 36, y, "MARKETS \u2014 WALL STREET  \u2022  23/5 FROM 02:00 UTC")
    y = headline(d, 36, y,
                 "Wall Street never sleeps: 23-hour trading starts tonight",
                 20, 952, font_path=SANSB)
    y += 2
    d.text((36, y), "Regular session 9:30 a.m.\u20134 p.m. ET",
           font=F(SANSB, 13), fill=INK)
    d.rectangle([36, y + 14, 36 + int(6.5 * 36), y + 26], fill=NAVY)
    d.text((36 + int(6.5 * 36) + 8, y + 14), "6.5 hrs", font=F(SANSB, 13),
           fill=INK)
    d.text((36, y + 32), "New 23-hour day (night 9 p.m.\u20134 a.m. ET)",
           font=F(SANSB, 13), fill=INK)
    d.rectangle([36, y + 46, 36 + 23 * 36, y + 58], fill=RED)
    d.text((36 + 23 * 36 + 8, y + 46), "23 hrs", font=F(SANSB, 13),
           fill=INK)
    y += 64
    y = para(d, 36, y,
             "Nasdaq, NYSE Arca, Cboe EDGX, MEMX and 24X open the night "
             "session at 02:00 UTC Monday. Weekly hours rise from 80 to 115.",
             F(SANS, 13), 952, leading=16)
    y = source(d, 36, y + 2, "MarketWatch; Reuters \u2014 7 Dec 2026")
    y = rule(d, y + 4)
    y = grid_cards(d, y)
    y = also_box(d, y + 2)
    footer(d)
    im.save(path)
    return im


# ---------------- V-C: numbers-strip lead (Wall Street) ----------------

def variant_c(path):
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    masthead(d)
    y = 122
    y = kicker(d, 36, y, "LEAD  \u2022  MARKETS \u2014 WALL STREET")
    y = headline(d, 36, y,
                 "Wall Street never sleeps: 23-hour trading starts tonight",
                 30, 952)
    y += 4
    y = para(d, 36, y,
             "Nasdaq, NYSE Arca, Cboe EDGX, MEMX and 24X switch on 23-hour "
             "trading, five days a week, from 9 p.m. ET Sunday \u2014 02:00 UTC "
             "Monday. The night session runs 9 p.m. to 4 a.m. ET; the regular "
             "9:30 a.m. to 4 p.m. session stays.",
             F(SANS, 17), 952, leading=22)
    y += 8
    # numbers strip: 4 boxes
    boxes = [("23 HOURS", "a day, five days a week"),
             ("5 EXCHANGES", "Nasdaq \u00b7 Arca \u00b7 EDGX \u00b7 MEMX \u00b7 24X"),
             ("80 \u2192 115", "trading hours a week"),
             ("0.9%", "overnight share of US volume")]
    bw = (952 - 3 * 12) // 4
    for i, (big, small) in enumerate(boxes):
        bx = 36 + i * (bw + 12)
        d.rectangle([bx, y, bx + bw, y + 64], outline=LINE, width=1)
        d.text((bx + bw // 2, y + 8), big, font=F(SANSB, 22), fill=RED,
               anchor="ma")
        d.text((bx + bw // 2, y + 40), small, font=F(SANS, 11), fill=INK,
               anchor="ma")
    y += 64 + 10
    y = rule(d, y)
    y = gambia_bars(d, y)
    y = rule(d, y)
    y = grid_cards(d, y)
    y = also_box(d, y + 2)
    footer(d)
    im.save(path)
    return im


if __name__ == "__main__":
    which, out = sys.argv[1], sys.argv[2]
    im = {"va": variant_a, "vb": variant_b, "vc": variant_c}[which](out)
    import os
    print(which, out, im.size, os.path.getsize(out), "bytes",
          "OK" if os.path.getsize(out) <= 1048576 else "OVER 1MiB")

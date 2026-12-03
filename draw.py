#!/usr/bin/env python3
"""Paint the front page of 3 December 2026 as one sheet of news.

The script draws a 1024-by-1024 newspaper page for Thursday
3 December 2026: Kyiv under Russian attack, Buffett's death at 96,
the Senate passing the Epstein files bill, Rubio's NATO warning,
the Congo Ebola vaccine trial, and Huang's Senate hearing, plus
eight short briefs. Everything on the page comes from stories
first reported that day and checked against live sources.

Run it with: python3 draw.py
It writes entry.png next to this file. The entry program main.py
only copies that image; this file stays in the repo as the record
of how the picture was made.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SIDE = 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
MUTE = (110, 108, 100)
WINE = (139, 26, 26)
NIGHT = (18, 32, 56)
STEEL = (31, 76, 141)
CARD = (232, 226, 208)
CARD_EDGE = (180, 172, 150)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = FONT_DIR + "/DejaVuSerif.ttf"
SERIF_B = FONT_DIR + "/DejaVuSerif-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"
SANS_B = FONT_DIR + "/DejaVuSans-Bold.ttf"


def load(path, size):
    """Open one TrueType face at the requested point size."""
    return ImageFont.truetype(path, size)


def wrap_text(dc, s, fnt, maxw):
    """Split s into lines that fit maxw, greedily, word by word."""
    lines = []
    cur = ""
    for word in s.split(" "):
        cand = (cur + " " + word).strip()
        if dc.textlength(cand, font=fnt) <= maxw:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(dc, x, y, s, fnt, maxw, lead, color=INK):
    """Draw s as a wrapped paragraph; return the y below the last line."""
    top = y
    for ln in wrap_text(dc, s, fnt, maxw):
        dc.text((x, top), ln, font=fnt, fill=color)
        top += lead
    return top


def rule(dc, x0, y, x1, thick=2, color=INK):
    """Draw one horizontal rule."""
    dc.line([(x0, y), (x1, y)], fill=color, width=thick)


def kick(dc, x, y, s):
    """Draw a small red kicker line above a headline."""
    dc.text((x, y), s, font=load(SANS_B, 15), fill=WINE)


def headline(dc, x, y, s, size, maxw, lead=None):
    """Draw a wrapped bold serif headline; return the y below it."""
    fnt = load(SERIF_B, size)
    if lead is None:
        lead = int(size * 1.12)
    return para(dc, x, y, s, fnt, maxw, lead)


def panel(dc, x, y, w, h):
    """Draw the pale card behind a small illustration."""
    dc.rectangle([x, y, x + w, y + h], fill=CARD,
                 outline=CARD_EDGE, width=1)


def skyline_night(dc, x, y, w, h):
    """Kyiv after dark: a skyline, one orange blast, three drones."""
    dc.rectangle([x, y, x + w, y + h], fill=NIGHT)
    stars = [
        (0.12, 0.15),
        (0.30, 0.08),
        (0.55, 0.20),
        (0.78, 0.10),
        (0.90, 0.25),
        (0.42, 0.28),
        (0.05, 0.35),
        (0.66, 0.32),
    ]
    for fx, fy in stars:
        px = x + fx * w
        py = y + fy * h
        dc.ellipse([px - 1, py - 1, px + 1, py + 1], fill=(220, 225, 235))
    bx = x + w * 0.68
    by = y + h * 0.42
    br = 34
    for k in range(12):
        a = k * math.pi / 6
        tip = (bx + math.cos(a) * br, by + math.sin(a) * br)
        inner = (bx + math.cos(a + 0.26) * br * 0.55,
                 by + math.sin(a + 0.26) * br * 0.55)
        dc.polygon([(bx, by), tip, inner], fill=(232, 126, 32))
    dc.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=(245, 183, 49))
    dc.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 224, 130))
    smoke = [
        (0.58, 0.30, 12),
        (0.80, 0.28, 15),
        (0.72, 0.18, 9),
    ]
    for fx, fy, r in smoke:
        cx = x + fx * w
        cy = y + fy * h
        dc.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(90, 100, 120))
    base = y + h
    towers = [
        (0.00, 0.62, 0.10),
        (0.10, 0.48, 0.09),
        (0.19, 0.58, 0.11),
        (0.30, 0.42, 0.08),
        (0.38, 0.55, 0.10),
        (0.48, 0.46, 0.09),
        (0.57, 0.60, 0.10),
        (0.67, 0.50, 0.08),
        (0.75, 0.58, 0.11),
        (0.86, 0.45, 0.14),
    ]
    for fx, fh, fw in towers:
        left = x + fx * w
        top = base - fh * h
        dc.rectangle([left, top, left + fw * w, base], fill=(10, 18, 32))
        for row in range(3):
            for col in range(2):
                wx = left + 4 + col * (fw * w - 8) / 2
                wy = top + 6 + row * 14
                if (int(fx * 100) + col + row) % 3 != 0:
                    dc.rectangle([wx, wy, wx + 3, wy + 4],
                                 fill=(255, 214, 120))
    drones = [
        (0.20, 0.18),
        (0.45, 0.12),
        (0.85, 0.38),
    ]
    for fx, fy in drones:
        px = x + fx * w
        py = y + fy * h
        dc.line([(px - 5, py), (px + 5, py)], fill=(200, 205, 215), width=2)
        dc.line([(px, py - 5), (px, py + 5)], fill=(200, 205, 215), width=2)


def chart_ninety_six(dc, x, y, w, h):
    """A rising line ending in a big 96: Buffett, Berkshire."""
    panel(dc, x, y, w, h)
    pts = [
        (x + 12, y + h - 14),
        (x + w * 0.3, y + h - 26),
        (x + w * 0.5, y + h - 22),
        (x + w * 0.7, y + h - 38),
        (x + w - 14, y + h - 46),
    ]
    dc.line(pts, fill=WINE, width=4, joint="curve")
    ex, ey = pts[-1]
    dc.polygon([(ex - 2, ey + 2), (ex + 12, ey + 2), (ex + 2, ey - 10)],
               fill=WINE)
    dc.text((x + 14, y + 6), "96", font=load(SERIF_B, 44), fill=INK)
    dc.text((x + 88, y + 16), "YEARS", font=load(SANS_B, 15), fill=MUTE)
    dc.text((x + 88, y + 36), "BERKSHIRE", font=load(SANS_B, 15), fill=MUTE)


def capitol_dome(dc, x, y, w, h):
    """The US Capitol dome in flat grey on cream."""
    panel(dc, x, y, w, h)
    cx = x + w / 2
    foot = y + h - 8
    r = 34
    top = y + 14
    dc.pieslice([cx - r, top, cx + r, top + 2 * r], 180, 360,
                fill=(120, 122, 128))
    dc.rectangle([cx - r - 4, top + r - 6, cx + r + 4, top + r],
                 fill=(120, 122, 128))
    dc.line([(cx, top), (cx, top - 8)], fill=(120, 122, 128), width=3)
    dc.ellipse([cx - 3, top - 12, cx + 3, top - 6], fill=WINE)
    col_top = top + r + 2
    for i in range(6):
        cleft = cx - 48 + i * 19
        dc.rectangle([cleft, col_top, cleft + 9, foot],
                     fill=(150, 152, 158))
    dc.rectangle([cx - 54, foot - 3, cx + 54, foot], fill=(120, 122, 128))


def chip_ai(dc, x, y, w, h):
    """A dark chip with pins and a glowing green core."""
    panel(dc, x, y, w, h)
    cx = x + w / 2
    cy = y + h / 2
    side = min(58, h - 24)
    half = side / 2
    dc.rectangle([cx - half, cy - half, cx + half, cy + half],
                 fill=(30, 34, 44))
    for i in range(5):
        off = -half + 6 + i * (side - 12) / 4
        dc.line([(cx + off, cy - half - 10), (cx + off, cy - half)],
                fill=(90, 92, 100), width=3)
        dc.line([(cx + off, cy + half), (cx + off, cy + half + 10)],
                fill=(90, 92, 100), width=3)
        dc.line([(cx - half - 10, cy + off), (cx - half, cy + off)],
                fill=(90, 92, 100), width=3)
        dc.line([(cx + half, cy + off), (cx + half + 10, cy + off)],
                fill=(90, 92, 100), width=3)
    dc.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], fill=(76, 175, 80))
    dc.text((cx - 6, cy - 10), "AI", font=load(SANS_B, 17),
            fill=(255, 255, 255))


def compass_rose(dc, x, y, w, h):
    """A four-point compass star for NATO in Brussels."""
    panel(dc, x, y, w, h)
    cx = x + w / 2
    cy = y + h / 2
    rad = h / 2 - 10
    dc.ellipse([cx - rad, cy - rad, cx + rad, cy + rad],
               outline=STEEL, width=3)
    for deg in (0, 90, 180, 270):
        a = math.radians(deg)
        tip = (cx + math.cos(a) * (rad - 4),
               cy + math.sin(a) * (rad - 4))
        flank1 = (cx + math.cos(a + 0.35) * 14,
                  cy + math.sin(a + 0.35) * 14)
        flank2 = (cx + math.cos(a - 0.35) * 14,
                  cy + math.sin(a - 0.35) * 14)
        dc.polygon([tip, flank1, flank2], fill=STEEL)
    dc.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=WINE)
    dc.text((cx - 5, cy - rad - 2), "N", font=load(SANS_B, 13), fill=STEEL)


def vial(dc, x, y, w, h):
    """A vaccine vial with a green cross: the Congo trial."""
    panel(dc, x, y, w, h)
    cx = x + w / 2
    cap = y + 14
    dc.rectangle([cx - 13, cap, cx + 13, cap + 10], fill=(120, 122, 128))
    dc.rectangle([cx - 20, cap + 10, cx + 20, y + h - 10],
                 fill=(245, 245, 240), outline=(120, 122, 128), width=2)
    dc.rectangle([cx - 17, y + h - 34, cx + 17, y + h - 13],
                 fill=(76, 175, 80))
    gx = x + w - 28
    gy = y + 22
    dc.rectangle([gx - 4, gy - 11, gx + 4, gy + 11], fill=(46, 125, 50))
    dc.rectangle([gx - 11, gy - 4, gx + 11, gy + 4], fill=(46, 125, 50))


# --- the day's stories, as data: kicker, headline, body, picture ---

LEAD_HEAD = ("KYIV STRUCK AS "
             "RUSSIAN DRONES KILL 25")
LEAD_BODY = ("Russian drone and missile strikes killed at least "
             "25 people across Ukraine on Thursday, officials "
             "said, and one drone damaged the German embassy "
             "in Kyiv. President Volodymyr Zelensky called the "
             "attacks “absolutely deliberate, brazen and vile "
             "Russian terror.” The strikes were the deadliest "
             "since late November.")
LEAD_CAPTION = ("Kyiv, after the overnight strikes. A drone "
                "damaged the German embassy.")

TOP_ROW = [
    [
        "BUSINESS  •  OBITUARY",
        "BUFFETT DIES " "AT 96",
        "Investor Warren Buffett, the Berkshire "
        "Hathaway chief whose fortune and folksy "
        "annual letters made him the world’s "
        "best-known investor, died at 96.",
        chart_ninety_six,
    ],
    [
        "UNITED STATES  •  JUSTICE",
        "EPSTEIN FILES BILL " "PASSES SENATE",
        "The U.S. Senate passed the Epstein Files "
        "Transparency Act II by unanimous consent, a "
        "day after the House approved it.",
        capitol_dome,
    ],
    [
        "TECHNOLOGY  •  WASHINGTON",
        "HUANG FACES SENATE " "OVER CHINA CHIPS",
        "Nvidia chief Jensen Huang faced a Senate "
        "hearing over chips reaching China.",
        chip_ai,
    ],
]

MID_ROW = [
    [
        "DIPLOMACY  •  BRUSSELS",
        "RUBIO WARNS WAR " "COULD SPREAD",
        "U.S. Secretary of State Marco Rubio told "
        "NATO foreign ministers in Brussels that "
        "Russia’s war in Ukraine increasingly risks "
        "spreading to other countries.",
        compass_rose,
    ],
    [
        "HEALTH  •  CONGO",
        "EBOLA TRIAL " "BEGINS IN CONGO",
        "Doctors in Congo began testing a vaccine "
        "against an Ebola strain that has killed "
        "more than 6,000 people.",
        vial,
    ],
]

SHORTS = [
    ("BEIJING",
     "Kim Jong Un met Xi Jinping on his first state visit to China."),
    ("WEST BANK",
     "Pope Leo XIV condemned settler attacks on two churches."),
    ("RIYADH",
     "Houthi missile debris injured four people in the capital."),
    ("PAPUA",
     "At least 17 killed in unrest in Indonesia’s Papua."),
    ("AFRICA",
     "UN warns of famine risk in Somalia, South Sudan and Sudan."),
    ("ASIA",
     "China flew air patrols as tensions with Japan rise."),
    ("CALIFORNIA",
     "A record storm flooded parts of Southern California."),
    ("LANGUAGE",
     "Oxford names “slopaganda” its Word of the Year."),
]


def main():
    # Page geometry: 36 px margins, content runs 36..988.
    # Bands: masthead 26..142, lead 158..414, top row 430..686,
    # middle row 702..860, briefs 874..986, footer rule at 1002.
    sheet = Image.new("RGB", (SIDE, SIDE), PAPER)
    dc = ImageDraw.Draw(sheet)
    m = 36
    r = SIDE - m

    # Masthead rule, title, dateline, rule: the page's top band.
    # --- masthead ---
    rule(dc, m, 26, r, 3)
    masthead = "THE WORLD IN " "ONE DAY"
    dc.text((SIDE / 2, 34), masthead, font=load(SERIF_B, 58),
            fill=INK, anchor="ma")
    rule(dc, m, 104, r, 2)
    dateline = [
        ("THURSDAY", m, None),
        ("3 DECEMBER 2026", SIDE / 2, "ma"),
        ("ONE DAY  •  ONE PAGE", r, "ra"),
    ]
    for label, xx, anch in dateline:
        dc.text((xx, 114), label, font=load(SANS_B, 19), fill=INK,
                anchor=anch)
    rule(dc, m, 142, r, 3)

    # --- lead story: Kyiv ---
    lead_top = 158
    kick(dc, m, lead_top, "UKRAINE  •  KYIV")
    after_head = headline(dc, m, lead_top + 22, LEAD_HEAD, 36, 590, 41)
    para(dc, m, after_head + 8, LEAD_BODY, load(SERIF, 17), 590, 22)
    skyline_night(dc, 664, 158, 324, 218)
    para(dc, 664, 382, LEAD_CAPTION, load(SANS, 13), 324, 16, MUTE)
    rule(dc, m, 414, r, 2)

    # --- top row: three stacked stories ---
    trio_top = 430
    col_w = 301
    col_gap = 12
    cols = [m + i * (col_w + col_gap) for i in range(3)]
    for xx, entry in zip(cols, TOP_ROW):
        tag, title, copy, art = entry
        kick(dc, xx, trio_top, tag)
        below = headline(dc, xx, trio_top + 22, title, 24, col_w, 27)
        art(dc, xx, below + 4, col_w, 84)
        para(dc, xx, below + 96, copy, load(SERIF, 15), col_w, 19)
    rule(dc, m, 686, r, 2)

    # --- middle row: two stories, picture on the right ---
    pair_top = 702
    wide = 466
    pair_x = [m, m + wide + 20]
    for xx, entry in zip(pair_x, MID_ROW):
        tag, title, copy, art = entry
        kick(dc, xx, pair_top, tag)
        below = headline(dc, xx, pair_top + 22, title, 26, wide - 170, 29)
        art(dc, xx + wide - 160, pair_top + 22, 160, 118)
        para(dc, xx, below + 8, copy, load(SERIF, 15), wide, 20)
    rule(dc, m, 860, r, 2)

    # --- also today: eight briefs in four columns, two rows ---
    brief_top = 874
    dc.text((m, brief_top), "ALSO TODAY", font=load(SANS_B, 16), fill=WINE)
    brief_w = 226
    brief_gap = 12
    for i, (tag, text) in enumerate(SHORTS):
        col, row = i % 4, i // 4
        xx = m + col * (brief_w + brief_gap)
        yy = brief_top + 26 + row * 52
        dc.text((xx, yy), tag, font=load(SANS_B, 12), fill=WINE)
        para(dc, xx, yy + 15, text, load(SANS, 13), brief_w, 16)

    # --- footer ---
    rule(dc, m, 1002, r, 1, MUTE)
    footnote = ("All stories first reported on "
                "Thursday 3 December 2026")
    dc.text((SIDE / 2, 1007), footnote, font=load(SANS, 13),
            fill=MUTE, anchor="ma")

    sheet.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()


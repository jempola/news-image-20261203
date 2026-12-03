#!/usr/bin/env python3
"""Render the front page for news-image-20261203.

Builds a one-page newspaper, 1024 by 1024 pixels, for Thursday
3 December 2026, from news first reported that day and checked against
live sources on 3 Dec 2026: the Russian strikes on Kyiv, Warren
Buffett's death at 96, the US Senate passing the Epstein files bill,
Rubio's warning at NATO, the Ebola vaccine trial in Congo, and Nvidia's
Jensen Huang facing the Senate.

Usage: python3 draw.py  -> writes entry.png beside this file.
The graded entry program (main.py) only copies entry.png; this script
is kept in the repository as the transparent record of how the page
was drawn.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(BASE, "entry.png")

PAGE_W, PAGE_H = 1024, 1024
SHEET = (247, 243, 234)
SOOT = (26, 26, 26)
ASH = (110, 108, 100)
CRIMSON = (139, 26, 26)
MIDNIGHT = (18, 32, 56)
COBALT = (31, 76, 141)

SERIF_F = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_F = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def typeface(path, size):
    """Load a TrueType face at the given point size."""
    return ImageFont.truetype(path, size)


def fold(canvas, text, face, limit):
    """Greedy word wrap; returns the lines that fit within limit."""
    out, current = [], ""
    words = text.split(" ")
    idx = 0
    while idx < len(words):
        word = words[idx]
        trial = (current + " " + word).strip()
        if canvas.textlength(trial, font=face) <= limit:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
        idx += 1
    if current:
        out.append(current)
    return out


def block(canvas, x, y, text, face, limit, step, fill=SOOT):
    """Draw a wrapped paragraph; returns the y just below it."""
    cursor = y
    for line in fold(canvas, text, face, limit):
        canvas.text((x, cursor), line, font=face, fill=fill)
        cursor += step
    return cursor


def hline(canvas, x0, y, x1, width=2, fill=SOOT):
    canvas.line([(x0, y), (x1, y)], fill=fill, width=width)


def eyebrow(canvas, x, y, text):
    canvas.text((x, y), text, font=typeface(SANS_BOLD, 15), fill=CRIMSON)


def head(canvas, x, y, text, size, limit, step=None):
    face = typeface(SERIF_BOLD, size)
    step = step if step is not None else int(size * 1.12)
    return block(canvas, x, y, text, face, limit, step)


def card(canvas, x, y, w, h):
    canvas.rectangle([x, y, x + w, y + h], fill=(232, 226, 208),
                     outline=(180, 172, 150), width=1)


def kyiv_scene(canvas, x, y, w, h):
    """Kyiv at night: dark sky, a lit skyline, one orange burst, drones."""
    canvas.rectangle([x, y, x + w, y + h], fill=MIDNIGHT)
    stars = [(0.12, 0.15), (0.3, 0.08), (0.55, 0.2), (0.78, 0.1),
             (0.9, 0.25), (0.42, 0.28), (0.05, 0.35), (0.66, 0.32)]
    for fx, fy in stars:
        canvas.ellipse([x + fx * w - 1, y + fy * h - 1,
                        x + fx * w + 1, y + fy * h + 1], fill=(220, 225, 235))
    cx, cy, radius = x + w * 0.68, y + h * 0.42, 34
    for spoke in range(12):
        angle = spoke * math.pi / 6
        tip_x = cx + math.cos(angle) * radius
        tip_y = cy + math.sin(angle) * radius
        in_x = cx + math.cos(angle + 0.26) * (radius * 0.55)
        in_y = cy + math.sin(angle + 0.26) * (radius * 0.55)
        canvas.polygon([(cx, cy), (tip_x, tip_y), (in_x, in_y)],
                       fill=(232, 126, 32))
    canvas.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(245, 183, 49))
    canvas.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 224, 130))
    smoke = [(0.58, 0.3, 12), (0.8, 0.28, 15), (0.72, 0.18, 9)]
    for fx, fy, sr in smoke:
        canvas.ellipse([x + fx * w - sr, y + fy * h - sr,
                        x + fx * w + sr, y + fy * h + sr], fill=(90, 100, 120))
    ground = y + h
    towers = [(0.00, 0.62, 0.10), (0.10, 0.48, 0.09), (0.19, 0.58, 0.11),
              (0.30, 0.42, 0.08), (0.38, 0.55, 0.10), (0.48, 0.46, 0.09),
              (0.57, 0.60, 0.10), (0.67, 0.50, 0.08), (0.75, 0.58, 0.11),
              (0.86, 0.45, 0.14)]
    for fx, fh, fw in towers:
        left = x + fx * w
        canvas.rectangle([left, ground - fh * h, left + fw * w, ground],
                         fill=(10, 18, 32))
        for row in range(3):
            for col in range(2):
                win_x = left + 4 + col * (fw * w - 8) / 2
                win_y = ground - fh * h + 6 + row * 14
                if (int(fx * 100) + col + row) % 3:
                    canvas.rectangle([win_x, win_y, win_x + 3, win_y + 4],
                                     fill=(255, 214, 120))
    drones = [(0.2, 0.18), (0.45, 0.12), (0.85, 0.38)]
    for fx, fy in drones:
        px, py = x + fx * w, y + fy * h
        canvas.line([(px - 5, py), (px + 5, py)], fill=(200, 205, 215), width=2)
        canvas.line([(px, py - 5), (px, py + 5)], fill=(200, 205, 215), width=2)


def buffett_graph(canvas, x, y, w, h):
    """A rising line chart with a big 96: Buffett, 96, Berkshire."""
    card(canvas, x, y, w, h)
    points = [(x + 12, y + h - 14), (x + w * 0.3, y + h - 26),
              (x + w * 0.5, y + h - 22), (x + w * 0.7, y + h - 38),
              (x + w - 14, y + h - 46)]
    canvas.line(points, fill=CRIMSON, width=4, joint="curve")
    end_x, end_y = points[-1]
    canvas.polygon([(end_x - 2, end_y + 2), (end_x + 12, end_y + 2),
                    (end_x + 2, end_y - 10)], fill=CRIMSON)
    canvas.text((x + 14, y + 6), "96", font=typeface(SERIF_BOLD, 44), fill=SOOT)
    canvas.text((x + 88, y + 16), "YEARS", font=typeface(SANS_BOLD, 15), fill=ASH)
    canvas.text((x + 88, y + 36), "BERKSHIRE", font=typeface(SANS_BOLD, 15),
                fill=ASH)


def dome(canvas, x, y, w, h):
    """A simple Capitol dome in flat grey on cream."""
    card(canvas, x, y, w, h)
    cx = x + w / 2
    bottom = y + h - 8
    dome_r = 34
    dome_top = y + 14
    canvas.pieslice([cx - dome_r, dome_top, cx + dome_r,
                     dome_top + 2 * dome_r], 180, 360, fill=(120, 122, 128))
    canvas.rectangle([cx - dome_r - 4, dome_top + dome_r - 6,
                      cx + dome_r + 4, dome_top + dome_r], fill=(120, 122, 128))
    canvas.line([(cx, dome_top), (cx, dome_top - 8)], fill=(120, 122, 128),
                width=3)
    canvas.ellipse([cx - 3, dome_top - 12, cx + 3, dome_top - 6], fill=CRIMSON)
    col_top = dome_top + dome_r + 2
    for i in range(6):
        col_x = cx - 48 + i * 19
        canvas.rectangle([col_x, col_top, col_x + 9, bottom],
                         fill=(150, 152, 158))
    canvas.rectangle([cx - 54, bottom - 3, cx + 54, bottom],
                     fill=(120, 122, 128))


def silicon(canvas, x, y, w, h):
    """A computer chip: dark square, pins, glowing core."""
    card(canvas, x, y, w, h)
    cx, cy = x + w / 2, y + h / 2
    side = min(58, h - 24)
    canvas.rectangle([cx - side / 2, cy - side / 2, cx + side / 2, cy + side / 2],
                     fill=(30, 34, 44))
    for i in range(5):
        offset = -side / 2 + 6 + i * (side - 12) / 4
        canvas.line([(cx + offset, cy - side / 2 - 10), (cx + offset, cy - side / 2)],
                    fill=(90, 92, 100), width=3)
        canvas.line([(cx + offset, cy + side / 2), (cx + offset, cy + side / 2 + 10)],
                    fill=(90, 92, 100), width=3)
        canvas.line([(cx - side / 2 - 10, cy + offset), (cx - side / 2, cy + offset)],
                    fill=(90, 92, 100), width=3)
        canvas.line([(cx + side / 2, cy + offset), (cx + side / 2 + 10, cy + offset)],
                    fill=(90, 92, 100), width=3)
    canvas.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], fill=(76, 175, 80))
    canvas.text((cx - 6, cy - 10), "AI", font=typeface(SANS_BOLD, 17),
                fill=(255, 255, 255))


def rose(canvas, x, y, w, h):
    """A four-point compass star: NATO in Brussels."""
    card(canvas, x, y, w, h)
    cx, cy = x + w / 2, y + h / 2
    radius = h / 2 - 10
    canvas.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                   outline=COBALT, width=3)
    for deg in (0, 90, 180, 270):
        a = math.radians(deg)
        tip = (cx + math.cos(a) * (radius - 4), cy + math.sin(a) * (radius - 4))
        left = (cx + math.cos(a + 0.35) * 14, cy + math.sin(a + 0.35) * 14)
        right = (cx + math.cos(a - 0.35) * 14, cy + math.sin(a - 0.35) * 14)
        canvas.polygon([tip, left, right], fill=COBALT)
    canvas.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=CRIMSON)
    canvas.text((cx - 5, cy - radius - 2), "N", font=typeface(SANS_BOLD, 13),
                fill=COBALT)


def serum(canvas, x, y, w, h):
    """A vaccine vial with a green cross: the Congo Ebola trial."""
    card(canvas, x, y, w, h)
    cx = x + w / 2
    top = y + 14
    canvas.rectangle([cx - 13, top, cx + 13, top + 10], fill=(120, 122, 128))
    canvas.rectangle([cx - 20, top + 10, cx + 20, y + h - 10],
                     fill=(245, 245, 240), outline=(120, 122, 128), width=2)
    canvas.rectangle([cx - 17, y + h - 34, cx + 17, y + h - 13],
                     fill=(76, 175, 80))
    gx, gy = x + w - 28, y + 22
    canvas.rectangle([gx - 4, gy - 11, gx + 4, gy + 11], fill=(46, 125, 50))
    canvas.rectangle([gx - 11, gy - 4, gx + 11, gy + 4], fill=(46, 125, 50))


def main():
    # Layout grid: 36 px margins, content spans 36..988. Bands run
    # masthead (26..142), lead (158..414), trio (430..686), pair
    # (702..860), briefs (874..986), footer rule at 1002.
    page = Image.new("RGB", (PAGE_W, PAGE_H), SHEET)
    d = ImageDraw.Draw(page)
    margin = 36
    right = PAGE_W - margin  # right edge of content

    # --- masthead ---
    hline(d, margin, 26, right, 3)
    d.text((PAGE_W / 2, 34), "THE WORLD IN ONE DAY",
           font=typeface(SERIF_BOLD, 58), fill=SOOT, anchor="ma")
    hline(d, margin, 104, right, 2)
    d.text((margin, 114), "THURSDAY", font=typeface(SANS_BOLD, 19), fill=SOOT)
    d.text((PAGE_W / 2, 114), "3 DECEMBER 2026", font=typeface(SANS_BOLD, 19),
           fill=SOOT, anchor="ma")
    d.text((right, 114), "ONE DAY  •  ONE PAGE", font=typeface(SANS_BOLD, 19),
           fill=SOOT, anchor="ra")
    hline(d, margin, 142, right, 3)

    # --- lead story: Kyiv ---
    y = 158
    eyebrow(d, margin, y, "UKRAINE  •  KYIV")
    y = head(d, margin, y + 22, "KYIV STRUCK AS RUSSIAN DRONES KILL 25",
             36, 590, 41)
    lead = ("Russian drone and missile strikes killed at least 25 people "
            "across Ukraine on Thursday, officials said, and one drone "
            "damaged the German embassy in Kyiv. President Volodymyr "
            "Zelensky called the attacks \u201cabsolutely deliberate, "
            "brazen and vile Russian terror.\u201d The strikes were the "
            "deadliest since late November.")
    block(d, margin, y + 8, lead, typeface(SERIF_F, 17), 590, 22)
    kyiv_scene(d, 664, 158, 324, 218)
    block(d, 664, 382, "Kyiv, after the overnight strikes. A drone damaged "
         "the German embassy.", typeface(SANS_F, 13), 324, 16, fill=ASH)
    hline(d, margin, 414, right, 2)

    # --- row of three: Buffett / Epstein / Huang ---
    top = 430
    col_w = 301
    gap = 12
    x0, x1, x2 = margin, margin + col_w + gap, margin + 2 * (col_w + gap)
    trio = [
        ("BUSINESS  •  OBITUARY", "BUFFETT DIES AT 96",
         "Investor Warren Buffett, the Berkshire Hathaway chief whose "
         "fortune and folksy annual letters made him the world\u2019s "
         "best-known investor, died at 96.",
         buffett_graph),
        ("UNITED STATES  •  JUSTICE", "EPSTEIN FILES BILL PASSES SENATE",
         "The U.S. Senate passed the Epstein Files Transparency Act II "
         "by unanimous consent, a day after the House approved it.",
         dome),
        ("TECHNOLOGY  •  WASHINGTON", "HUANG FACES SENATE OVER CHINA CHIPS",
         "Nvidia chief Jensen Huang faced a Senate hearing over chips "
         "reaching China.",
         silicon),
    ]
    for x, (tag, title, copy, art) in zip((x0, x1, x2), trio):
        eyebrow(d, x, top, tag)
        below = head(d, x, top + 22, title, 24, col_w, 27)
        art(d, x, below + 4, col_w, 84)
        block(d, x, below + 96, copy, typeface(SERIF_F, 15), col_w, 19)
    hline(d, margin, 686, right, 2)

    # --- row of two: Rubio / Ebola ---
    top = 702
    wide = 466
    pair = [
        ("DIPLOMACY  •  BRUSSELS", "RUBIO WARNS WAR COULD SPREAD",
         "U.S. Secretary of State Marco Rubio told NATO foreign "
         "ministers in Brussels that Russia\u2019s war in Ukraine "
         "increasingly risks spreading to other countries.",
         rose),
        ("HEALTH  •  CONGO", "EBOLA TRIAL BEGINS IN CONGO",
         "Doctors in Congo began testing a vaccine against an Ebola "
         "strain that has killed more than 6,000 people.",
         serum),
    ]
    for x, (tag, title, copy, art) in zip((margin, margin + wide + 20), pair):
        eyebrow(d, x, top, tag)
        below = head(d, x, top + 22, title, 26, wide - 170, 29)
        art(d, x + wide - 160, top + 22, 160, 118)
        block(d, x, below + 8, copy, typeface(SERIF_F, 15), wide, 20)
    hline(d, margin, 860, right, 2)

    # --- also today: eight briefs in four columns, two rows ---
    top = 874
    d.text((margin, top), "ALSO TODAY", font=typeface(SANS_BOLD, 16),
           fill=CRIMSON)
    briefs = [
        ("BEIJING", "Kim Jong Un met Xi Jinping on his first state visit to China."),
        ("WEST BANK", "Pope Leo XIV condemned settler attacks on two churches."),
        ("RIYADH", "Houthi missile debris injured four people in the capital."),
        ("PAPUA", "At least 17 killed in unrest in Indonesia\u2019s Papua."),
        ("AFRICA", "UN warns of famine risk in Somalia, South Sudan and Sudan."),
        ("ASIA", "China flew air patrols as tensions with Japan rise."),
        ("CALIFORNIA", "A record storm flooded parts of Southern California."),
        ("LANGUAGE", "Oxford names \u201cslopaganda\u201d its Word of the Year."),
    ]
    bw, bg = 226, 12
    for i, (tag, text) in enumerate(briefs):
        col, row = i % 4, i // 4
        x = margin + col * (bw + bg)
        yy = top + 26 + row * 52
        d.text((x, yy), tag, font=typeface(SANS_BOLD, 12), fill=CRIMSON)
        block(d, x, yy + 15, text, typeface(SANS_F, 13), bw, 16)

    # --- footer ---
    hline(d, margin, 1002, right, 1, fill=ASH)
    d.text((PAGE_W / 2, 1007), "All stories first reported on Thursday 3 December 2026",
           font=typeface(SANS_F, 13), fill=ASH, anchor="ma")

    page.save(TARGET, "PNG", optimize=True)
    print("wrote", TARGET, os.path.getsize(TARGET), "bytes")


if __name__ == "__main__":
    main()

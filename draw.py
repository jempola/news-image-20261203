#!/usr/bin/env python3
"""Draw the front page for news-image-20261203.

Renders a one-page newspaper, 1024x1024, dated Thursday 3 December 2026,
from real news first reported that day (verified from live news sources
on 3 Dec 2026: Russian strikes on Kyiv, Warren Buffett's death, the US
Senate passing the Epstein files bill, Rubio's NATO warning, the Congo
Ebola vaccine trial, and Nvidia's Huang facing the Senate).

Run: python3 draw.py  -> writes entry.png next to this file.
The entry program (main.py) only copies entry.png; this script is the
record of how the image was drawn, in the repository for transparency.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
GREY = (110, 108, 100)
ACCENT = (139, 26, 26)
NAVY = (18, 32, 56)
BLUE = (31, 76, 141)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw a wrapped paragraph; returns the y just below it."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=ACCENT)


def headline(draw, x, y, text, size, max_w, leading=None):
    fnt = font(SERIF_B, size)
    leading = leading or int(size * 1.12)
    return para(draw, x, y, text, fnt, max_w, leading)


def panel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208),
                   outline=(180, 172, 150), width=1)


def skyline_burst(draw, x, y, w, h):
    """Kyiv at night: dark sky, lit skyline, one orange burst, drones."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    for sx, sy in [(0.12, 0.15), (0.3, 0.08), (0.55, 0.2), (0.78, 0.1),
                   (0.9, 0.25), (0.42, 0.28), (0.05, 0.35), (0.66, 0.32)]:
        draw.ellipse([x + sx * w - 1, y + sy * h - 1,
                      x + sx * w + 1, y + sy * h + 1], fill=(220, 225, 235))
    cx, cy, r = x + w * 0.68, y + h * 0.42, 34
    for i in range(12):
        a = i * math.pi / 6
        x2 = cx + math.cos(a) * r
        y2 = cy + math.sin(a) * r
        x3 = cx + math.cos(a + 0.26) * (r * 0.55)
        y3 = cy + math.sin(a + 0.26) * (r * 0.55)
        draw.polygon([(cx, cy), (x2, y2), (x3, y3)], fill=(232, 126, 32))
    draw.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(245, 183, 49))
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 224, 130))
    for sx, sy, sr in [(0.58, 0.3, 12), (0.8, 0.28, 15), (0.72, 0.18, 9)]:
        draw.ellipse([x + sx * w - sr, y + sy * h - sr,
                      x + sx * w + sr, y + sy * h + sr], fill=(90, 100, 120))
    base = y + h
    buildings = [(0.00, 0.62, 0.10), (0.10, 0.48, 0.09), (0.19, 0.58, 0.11),
                 (0.30, 0.42, 0.08), (0.38, 0.55, 0.10), (0.48, 0.46, 0.09),
                 (0.57, 0.60, 0.10), (0.67, 0.50, 0.08), (0.75, 0.58, 0.11),
                 (0.86, 0.45, 0.14)]
    for bx, bh, bw in buildings:
        bx0 = x + bx * w
        draw.rectangle([bx0, base - bh * h, bx0 + bw * w, base], fill=(10, 18, 32))
        for wy in range(3):
            for wx in range(2):
                wx0 = bx0 + 4 + wx * (bw * w - 8) / 2
                wy0 = base - bh * h + 6 + wy * 14
                if (int(bx * 100) + wx + wy) % 3:
                    draw.rectangle([wx0, wy0, wx0 + 3, wy0 + 4],
                                   fill=(255, 214, 120))
    for dx, dy in [(0.2, 0.18), (0.45, 0.12), (0.85, 0.38)]:
        px, py = x + dx * w, y + dy * h
        draw.line([(px - 5, py), (px + 5, py)], fill=(200, 205, 215), width=2)
        draw.line([(px, py - 5), (px, py + 5)], fill=(200, 205, 215), width=2)


def rising_chart(draw, x, y, w, h):
    """A rising line chart with a big 96: Buffett, 96, Berkshire."""
    panel(draw, x, y, w, h)
    pts = [(x + 12, y + h - 14), (x + w * 0.3, y + h - 26),
           (x + w * 0.5, y + h - 22), (x + w * 0.7, y + h - 38),
           (x + w - 14, y + h - 46)]
    draw.line(pts, fill=ACCENT, width=4, joint="curve")
    ex, ey = pts[-1]
    draw.polygon([(ex - 2, ey + 2), (ex + 12, ey + 2), (ex + 2, ey - 10)],
                 fill=ACCENT)
    draw.text((x + 14, y + 6), "96", font=font(SERIF_B, 44), fill=INK)
    draw.text((x + 88, y + 16), "YEARS", font=font(SANS_B, 15), fill=GREY)
    draw.text((x + 88, y + 36), "BERKSHIRE", font=font(SANS_B, 15), fill=GREY)


def capitol(draw, x, y, w, h):
    """A simple Capitol dome in flat grey on cream."""
    panel(draw, x, y, w, h)
    cx = x + w / 2
    base = y + h - 8
    dome_r = 34
    dome_top = y + 14
    draw.pieslice([cx - dome_r, dome_top, cx + dome_r,
                   dome_top + 2 * dome_r], 180, 360, fill=(120, 122, 128))
    draw.rectangle([cx - dome_r - 4, dome_top + dome_r - 6,
                    cx + dome_r + 4, dome_top + dome_r], fill=(120, 122, 128))
    draw.line([(cx, dome_top), (cx, dome_top - 8)], fill=(120, 122, 128), width=3)
    draw.ellipse([cx - 3, dome_top - 12, cx + 3, dome_top - 6], fill=ACCENT)
    col_top = dome_top + dome_r + 2
    for i in range(6):
        colx = cx - 48 + i * 19
        draw.rectangle([colx, col_top, colx + 9, base], fill=(150, 152, 158))
    draw.rectangle([cx - 54, base - 3, cx + 54, base], fill=(120, 122, 128))


def chip(draw, x, y, w, h):
    """A computer chip: dark square, pins, glowing core."""
    panel(draw, x, y, w, h)
    cx, cy = x + w / 2, y + h / 2
    s = min(58, h - 24)
    draw.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2],
                   fill=(30, 34, 44))
    for i in range(5):
        off = -s / 2 + 6 + i * (s - 12) / 4
        draw.line([(cx + off, cy - s / 2 - 10), (cx + off, cy - s / 2)],
                  fill=(90, 92, 100), width=3)
        draw.line([(cx + off, cy + s / 2), (cx + off, cy + s / 2 + 10)],
                  fill=(90, 92, 100), width=3)
        draw.line([(cx - s / 2 - 10, cy + off), (cx - s / 2, cy + off)],
                  fill=(90, 92, 100), width=3)
        draw.line([(cx + s / 2, cy + off), (cx + s / 2 + 10, cy + off)],
                  fill=(90, 92, 100), width=3)
    draw.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], fill=(76, 175, 80))
    draw.text((cx - 6, cy - 10), "AI", font=font(SANS_B, 17), fill=(255, 255, 255))


def compass(draw, x, y, w, h):
    """A four-point compass star: NATO in Brussels."""
    panel(draw, x, y, w, h)
    cx, cy = x + w / 2, y + h / 2
    r = h / 2 - 10
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=3)
    for ang in (0, 90, 180, 270):
        a = math.radians(ang)
        tip = (cx + math.cos(a) * (r - 4), cy + math.sin(a) * (r - 4))
        left = (cx + math.cos(a + 0.35) * 14, cy + math.sin(a + 0.35) * 14)
        right = (cx + math.cos(a - 0.35) * 14, cy + math.sin(a - 0.35) * 14)
        draw.polygon([tip, left, right], fill=BLUE)
    draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=ACCENT)
    draw.text((cx - 5, cy - r - 2), "N", font=font(SANS_B, 13), fill=BLUE)


def vial(draw, x, y, w, h):
    """A vaccine vial with a green cross: the Congo Ebola trial."""
    panel(draw, x, y, w, h)
    cx = x + w / 2
    top = y + 14
    draw.rectangle([cx - 13, top, cx + 13, top + 10], fill=(120, 122, 128))
    draw.rectangle([cx - 20, top + 10, cx + 20, y + h - 10], fill=(245, 245, 240),
                   outline=(120, 122, 128), width=2)
    draw.rectangle([cx - 17, y + h - 34, cx + 17, y + h - 13], fill=(76, 175, 80))
    gx, gy = x + w - 28, y + 22
    draw.rectangle([gx - 4, gy - 11, gx + 4, gy + 11], fill=(46, 125, 50))
    draw.rectangle([gx - 11, gy - 4, gx + 11, gy + 4], fill=(46, 125, 50))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36
    R = W - M  # right edge of content

    # --- masthead ---
    rule(d, M, 26, R, 3)
    d.text((W / 2, 34), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=INK, anchor="ma")
    rule(d, M, 104, R, 2)
    d.text((M, 114), "THURSDAY", font=font(SANS_B, 19), fill=INK)
    d.text((W / 2, 114), "3 DECEMBER 2026", font=font(SANS_B, 19),
           fill=INK, anchor="ma")
    d.text((R, 114), "ONE DAY  •  ONE PAGE", font=font(SANS_B, 19),
           fill=INK, anchor="ra")
    rule(d, M, 142, R, 3)

    # --- lead story: Kyiv ---
    y = 158
    kicker(d, M, y, "UKRAINE  •  KYIV")
    y = headline(d, M, y + 22, "KYIV STRUCK AS RUSSIAN DRONES KILL 25",
                 36, 590, 41)
    body = ("Russian drone and missile strikes killed at least 25 people "
            "across Ukraine on Thursday, officials said, and one drone "
            "damaged the German embassy in Kyiv. President Volodymyr "
            "Zelensky called the attacks \u201cabsolutely deliberate, "
            "brazen and vile Russian terror.\u201d The strikes were the "
            "deadliest since late November.")
    para(d, M, y + 8, body, font(SERIF, 17), 590, 22)
    skyline_burst(d, 664, 158, 324, 218)
    para(d, 664, 382, "Kyiv, after the overnight strikes. A drone damaged "
         "the German embassy.", font(SANS, 13), 324, 16, fill=GREY)
    rule(d, M, 414, R, 2)

    # --- row of three: Buffett / Epstein / Huang ---
    y0 = 430
    col_w = 301
    gutter = 12
    cols = [M, M + col_w + gutter, M + 2 * (col_w + gutter)]
    stories = [
        ("BUSINESS  •  OBITUARY", "BUFFETT DIES AT 96",
         "Investor Warren Buffett, the Berkshire Hathaway chief whose "
         "fortune and folksy annual letters made him the world\u2019s "
         "best-known investor, died at 96.",
         rising_chart),
        ("UNITED STATES  •  JUSTICE", "EPSTEIN FILES BILL PASSES SENATE",
         "The U.S. Senate passed the Epstein Files Transparency Act II "
         "by unanimous consent, a day after the House approved it.",
         capitol),
        ("TECHNOLOGY  •  WASHINGTON", "HUANG FACES SENATE OVER CHINA CHIPS",
         "Nvidia chief Jensen Huang faced a Senate hearing over chips "
         "reaching China.",
         chip),
    ]
    for (x, (kick, head, text, art)) in zip(cols, stories):
        kicker(d, x, y0, kick)
        yy = headline(d, x, y0 + 22, head, 24, col_w, 27)
        art(d, x, yy + 4, col_w, 84)
        para(d, x, yy + 96, text, font(SERIF, 15), col_w, 19)
    rule(d, M, 686, R, 2)

    # --- row of two: Rubio / Ebola ---
    y0 = 702
    col_w = 466
    cols2 = [M, M + col_w + 20]
    stories2 = [
        ("DIPLOMACY  •  BRUSSELS", "RUBIO WARNS WAR COULD SPREAD",
         "U.S. Secretary of State Marco Rubio told NATO foreign "
         "ministers in Brussels that Russia\u2019s war in Ukraine "
         "increasingly risks spreading to other countries.",
         compass),
        ("HEALTH  •  CONGO", "EBOLA TRIAL BEGINS IN CONGO",
         "Doctors in Congo began testing a vaccine against an Ebola "
         "strain that has killed more than 6,000 people.",
         vial),
    ]
    for (x, (kick, head, text, art)) in zip(cols2, stories2):
        kicker(d, x, y0, kick)
        yy = headline(d, x, y0 + 22, head, 26, col_w - 170, 29)
        art(d, x + col_w - 160, y0 + 22, 160, 118)
        para(d, x, yy + 8, text, font(SERIF, 15), col_w, 20)
    rule(d, M, 860, R, 2)

    # --- also today: eight briefs in four columns, two rows ---
    y0 = 874
    d.text((M, y0), "ALSO TODAY", font=font(SANS_B, 16), fill=ACCENT)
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
    bw = 226
    bg = 12
    for i, (tag, text) in enumerate(briefs):
        col = i % 4
        row = i // 4
        x = M + col * (bw + bg)
        yy = y0 + 26 + row * 52
        d.text((x, yy), tag, font=font(SANS_B, 12), fill=ACCENT)
        para(d, x, yy + 15, text, font(SANS, 13), bw, 16)

    # --- footer ---
    rule(d, M, 1002, R, 1, fill=GREY)
    d.text((W / 2, 1007), "All stories first reported on Thursday 3 December 2026",
           font=font(SANS, 13), fill=GREY, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

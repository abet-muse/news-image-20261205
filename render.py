#!/usr/bin/env python3
"""Build-time renderer for the news-image-20261205 entry.

Renders entry.png (1024x1024) with PIL from the verified stories of
Saturday, 5 December 2026. This script is NOT run by the grader; the
committed entry.png is what main.py copies at run time.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W = H = 1024
PAPER = (250, 247, 238)
INK = (18, 18, 20)
GREY = (92, 90, 84)
RULE = (30, 30, 32)
RED = (164, 30, 26)
BLUE = (24, 62, 120)
TEAL = (14, 96, 92)
GOLD = (146, 104, 18)
BAND = (238, 231, 214)
CARD = (255, 253, 247)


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


def text_block(draw, x, y, text, font, maxw, leading, fill=INK, max_lines=None):
    lines = wrap(draw, text, font, maxw)
    if max_lines and len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "...", font=font) > maxw:
            last = last[:-1]
        lines[-1] = last + "..."
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 26

# ---------------------------------------------------------------- masthead
d.text((M, 8), "THE WORLD IN ONE DAY", font=F(SERIF_B, 46), fill=INK)
d.text((W - M, 16), "ONE PAGE.\nONE DAY.", font=F(SANS_B, 13), fill=RED,
       anchor="ra", spacing=3)
d.line([(M, 66), (W - M, 66)], fill=RULE, width=4)
d.line([(M, 71), (W - M, 71)], fill=RULE, width=1)

# ---------------------------------------------------------------- date bar
d.rectangle([M, 77, W - M, 113], fill=INK)
d.text((M + 12, 83), "Saturday, 5 December 2026",
       font=F(SERIF_B, 23), fill=(255, 252, 240))
d.text((W - M - 12, 86), "23 STORIES - ALL REPORTED TODAY",
       font=F(SANS_B, 13), fill=(255, 214, 120), anchor="ra")

# ---------------------------------------------------------------- numbers
nums = [
    ("12+", "killed in Ukraine in overnight Russian strikes"),
    ("123", "drones + 25 missiles fired at Ukraine overnight"),
    ("26", "dead in Fujian highway-tunnel truck fire"),
    ("30", "hostages seized at Reko Diq mine, Pakistan"),
    ("1.6m", "Russian casualties in Ukraine war, says MI6 chief"),
    ("$40", "a year: new twice-yearly HIV prevention in Zambia"),
]
ny = 119
d.rectangle([M, ny, W - M, ny + 52], fill=BAND)
cw = (W - 2 * M) // 6
for i, (big, small) in enumerate(nums):
    x = M + i * cw + 8
    d.text((x, ny + 3), big, font=F(SERIF_B, 20), fill=RED)
    text_block(d, x, ny + 29, small, F(SANS, 9), cw - 16, 11, fill=GREY,
               max_lines=2)
    if i:
        d.line([(M + i * cw, ny + 5), (M + i * cw, ny + 47)], fill=GREY, width=1)

# ---------------------------------------------------------------- leads
LY = 179
LH = 192
LW = (W - 2 * M - 2 * 14) // 3


def ill_ukraine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(38, 48, 74))
    d.polygon([(x + 20, y + h - 18), (x + w - 20, y + h - 18),
               (x + w - 44, y + h - 42), (x + 44, y + h - 42)],
              fill=(120, 140, 170))
    for i in range(5):
        xx = x + 52 + i * 34
        d.line([(xx, y + h - 41), (xx, y + h - 19)], fill=(38, 48, 74), width=3)
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(52, 84, 120))
    for (dx, dy) in [(30, 8), (90, 18), (170, 6), (230, 20)]:
        d.polygon([(x + dx, y + dy), (x + dx + 15, y + dy + 4),
                   (x + dx, y + dy + 8)], fill=(230, 226, 210))
    cx, cy = x + w - 48, y + 18
    for a in range(0, 360, 45):
        d.line([(cx, cy), (cx + 13 * math.cos(math.radians(a)),
                           cy + 13 * math.sin(math.radians(a)))],
               fill=(255, 176, 66), width=3)
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 120, 40))


def ill_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 74, 96))
    for r in range(3):
        for px in range(0, w, 26):
            yy = y + h - 10 - r * 11 + (3 if (px // 26) % 2 else 0)
            d.arc([x + px, yy, x + px + 20, yy + 9], 0, 180,
                  fill=(150, 205, 225), width=2)
    d.polygon([(x + 36, y + h - 38), (x + w - 60, y + h - 38),
               (x + w - 78, y + h - 25), (x + 52, y + h - 25)],
              fill=(30, 30, 34))
    d.rectangle([x + 70, y + h - 50, x + 118, y + h - 38], fill=(196, 60, 40))
    d.rectangle([x + w - 116, y + h - 54, x + w - 96, y + h - 38],
                fill=(230, 226, 210))
    d.polygon([(x + 52, y + 10), (x + 94, y + 21), (x + 52, y + 29),
               (x + 61, y + 20)], fill=(235, 232, 220))
    d.line([(x + 94, y + 21), (x + 146, y + 32)], fill=(255, 176, 66), width=2)


def ill_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 186, 138))
    d.polygon([(x, y + h), (x + 88, y + 16), (x + 186, y + h)],
              fill=(150, 116, 74))
    d.polygon([(x + 108, y + h), (x + 206, y + 26), (x + w, y + h)],
              fill=(128, 96, 58))
    d.polygon([(x + 76, y + 26), (x + 88, y + 16), (x + 100, y + 26)],
              fill=(255, 252, 244))
    hx = x + w - 88
    d.line([(hx, y + h - 6), (hx + 20, y + 30)], fill=INK, width=4)
    d.line([(hx + 40, y + h - 6), (hx + 20, y + 30)], fill=INK, width=4)
    d.line([(hx + 4, y + h - 32), (hx + 36, y + h - 32)], fill=INK, width=3)
    d.ellipse([hx + 13, y + 23, hx + 27, y + 37], outline=INK, width=3)


leads = [
    ("1  KYIV - WAR IN UKRAINE", RED, ill_ukraine,
     "Russia's overnight barrage kills at least 12 across Ukraine",
     "123 drones and 25 cruise missiles struck overnight; ballistic "
     "missiles hit Kyiv and the Kaniv hydro dam on the Dnipro. At Doha, "
     "MI6's chief put Russian casualties above 1.6 million."),
    ("2  STRAIT OF HORMUZ", BLUE, ill_hormuz,
     "US F-16 down at Hormuz; Iran claims five tankers hit",
     "The pilot was rescued and is in good shape. Iran first claimed "
     "the shootdown, then said friendly fire; its Guards say five "
     "tankers burned east of the strait - not yet verified."),
    ("3  BALOCHISTAN - PAKISTAN", TEAL, ill_mine,
     "Reko Diq mine siege ends: 8 hostages and 7 gunmen dead",
     "Separatists seized 30 workers at Barrick's copper-gold mine, "
     "including foreigners. Pakistan's army retook the camp on "
     "Saturday; eight hostages did not survive."),
]
for i, (kick, col, ill, head, body) in enumerate(leads):
    x = M + i * (LW + 14)
    d.rectangle([x, LY, x + LW, LY + LH], fill=CARD, outline=RULE, width=1)
    d.rectangle([x, LY, x + LW, LY + 20], fill=col)
    d.text((x + 8, LY + 4), kick, font=F(SANS_B, 11), fill=(255, 255, 255))
    ill(x + 8, LY + 26, LW - 16, 56)
    yy = text_block(d, x + 9, LY + 88, head, F(SANS_B, 15), LW - 18, 18,
                    max_lines=2)
    text_block(d, x + 9, yy + 3, body, F(SANS, 11), LW - 18, 14, max_lines=4)

# ---------------------------------------------------------------- secondary
SY = LY + LH + 8
SH = 80
SW = (W - 2 * M - 14) // 2
secondary = [
    ("FUJIAN, CHINA", RED,
     "Tunnel truck fire kills 26 in a deadliest-in-years road disaster",
     "A semi-trailer caught fire in a Fujian highway tunnel on Friday "
     "evening; 26 died, mostly from smoke. The driver was arrested."),
    ("FORT HOOD, USA", BLUE,
     "US military executes Fort Hood shooter, first execution in decades",
     "Nidal Hasan, who killed 13 people in 2009, was executed by firing "
     "squad after the Supreme Court declined to block it."),
    ("LUSAKA, ZAMBIA - HEALTH", TEAL,
     "Twice-yearly HIV prevention reaches Zambia at about $40 a person",
     "Generic lenacapavir, nearly 100% effective, arrives for some "
     "190,000 people via the Global Fund and Unitaid."),
    ("DEEP SPACE - CHINA", GOLD,
     "Tianwen-2 samples the smallest asteroid ever touched",
     "China's probe sampled asteroid Kamo'oalewa (2016 HO3) from 30 "
     "metres; the samples are due back on Earth in 2027."),
    ("WASHINGTON", BLUE,
     "Five days to a shutdown: no funding bill, Iran war is the price",
     "Funding lapses in five days. Senate Democrats make limits on the "
     "Iran war the price of their votes (AP, Washington Post)."),
    ("BANJUL, THE GAMBIA", TEAL,
     "Gambians vote in a presidential election counted in marbles",
     "About 1.14 million registered voters cast marble ballots on "
     "Saturday, in a voting system unique to The Gambia."),
    ("DAVOS / FRANKFURT", GOLD,
     "Lagarde chosen to chair the World Economic Forum",
     "The WEF board unanimously offered its chair to ECB president "
     "Christine Lagarde, to start around March 2027."),
    ("GAZA", RED,
     "Airstrike on a Gaza hospital kills six; flooded camps face disease",
     "An Israeli strike on a Gaza hospital killed six, while winter "
     "flooding of tent camps brought a meningitis warning."),
]
for i, (kick, col, head, body) in enumerate(secondary):
    x = M + (i % 2) * (SW + 14)
    y = SY + (i // 2) * (SH + 7)
    d.rectangle([x, y, x + SW, y + SH], fill=CARD, outline=(190, 184, 168), width=1)
    d.rectangle([x, y, x + 6, y + SH], fill=col)
    d.text((x + 14, y + 5), kick, font=F(SANS_B, 10), fill=col)
    yy = text_block(d, x + 14, y + 19, head, F(SANS_B, 13), SW - 24, 16,
                    max_lines=2)
    text_block(d, x + 14, yy + 1, body, F(SANS, 10), SW - 24, 13, max_lines=2)

# ---------------------------------------------------------------- bottom
BY = SY + 4 * (SH + 7) - 7 + 10
d.line([(M, BY), (W - M, BY)], fill=RULE, width=2)
BY += 6
BW2 = 640
d.rectangle([M, BY, M + BW2, BY + 62], fill=(252, 240, 224), outline=RED, width=2)
d.text((M + 10, BY + 6), "DATE CHECK - NOT TODAY", font=F(SANS_B, 12), fill=RED)
text_block(d, M + 10, BY + 24,
           "Left out on purpose: the Sarov nuclear-centre explosion and the US "
           "November jobs report (-6,000) were Friday 4 December news; the WMO "
           "El Nino report was Thursday 3 December.",
           F(SANS, 10), BW2 - 20, 13, max_lines=3)
RX = M + BW2 + 14
RW = W - M - RX
d.rectangle([RX, BY, RX + RW, BY + 62], fill=BAND)
d.text((RX + 10, BY + 6), "HOW SURE ARE WE?", font=F(SANS_B, 12), fill=INK)
text_block(d, RX + 10, BY + 24,
           "Multi-source: Ukraine toll, Reko Diq, Fujian, Hasan, Gambia. "
           "The five Hormuz tankers are an IRGC claim, NOT verified.",
           F(SANS, 10), RW - 20, 13, max_lines=3)

BY += 70
d.text((M, BY), "IN BRIEF - THE REST OF SATURDAY", font=F(SANS_B, 12), fill=INK)
briefs = [
    "Saudi Arabia announces a military response to Houthi attacks; a Houthi missile hits a Saudi port pier.",
    "France and Britain denounce a fake Macron-Burnham call transcript spread by Moscow.",
    "A small plane drops leaflets over Havana calling for transparent elections; Cuba protests.",
    "Belgium: PM De Wever calls coalition budget talks for Monday to avert a collapse (Reuters).",
    "Germany: the AfD seeks its first state premier, in Saxony-Anhalt (Reuters).",
    "At least 23 migrants, four of them children, die as a boat sinks off Tunisia; 15 rescued.",
    "Mike Waltz named White House press secretary from 1 January; Nvidia's Huang said 'I do not recall' 250+ times in testimony.",
    "Cognition raises $3bn+ at a $78bn valuation; Alibaba open-sources Qwen4 with a 1m-token context.",
    "A rare FAA ground stop, blamed on a copper-to-fibre upgrade, disrupts flights across the US.",
    "Eurovision legend Ralph Siegel, writer of 'Ein bisschen Frieden', dies in Munich at 81.",
    "Japan scrambles jets after a Russian helicopter flies near the Senkaku islands, a first in a decade.",
    "Pakistan's PM Sharif offers to host US-Iran talks; Tehran holds firm on its Hormuz terms at Doha.",
]
bf = F(SANS, 10)
colw = (W - 2 * M - 14) // 2
for i, b in enumerate(briefs):
    cx = M + (i % 2) * (colw + 14)
    cy = BY + 18 + (i // 2) * 27
    d.text((cx + 1, cy), "-", font=F(SANS_B, 10), fill=RED)
    text_block(d, cx + 12, cy, b, bf, colw - 12, 12, max_lines=2)

# ---------------------------------------------------------------- footer
d.line([(M, H - 30), (W - M, H - 30)], fill=RULE, width=2)
d.text((M, H - 26),
       "Sources (all 5 Dec 2026): Reuters - AP - BBC - Al Jazeera - Le Monde - UKMTO - FCDO (MI6 Doha speech) - Ukrainian officials.",
       font=F(SANS, 9), fill=GREY)
d.text((M, H - 13),
       "THE WORLD IN ONE DAY - Saturday, 5 December 2026 - Drawn at build time with PIL; no photograph is used.",
       font=F(SANS_B, 9), fill=INK)

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT))

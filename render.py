#!/usr/bin/env python3
"""Render entry.png for news-image-20261203 (build-time only).

Draws a 1024x1024 news front page with Pillow: a header naming the day and a
3x3 grid of nine verified stories from Thursday 3 December 2026. Each tile has
a simple geometric pictogram, a region kicker and a short factual headline.
Run: python3 render.py  -> writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (13, 27, 51)          # deep navy
CARD = (23, 38, 63)        # slate card
GOLD = (244, 200, 77)
WHITE = (245, 247, 250)
MUTED = (176, 190, 210)
INK = (13, 27, 51)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def starburst(d, cx, cy, r, colour):
    for i in range(8):
        ang = 3.14159 * i / 4
        x2, y2 = cx + r * __import__("math").cos(ang), cy + r * __import__("math").sin(ang)
        d.line([cx, cy, x2, y2], fill=colour, width=7)
    d.ellipse([cx - r // 2, cy - r // 2, cx + r // 2, cy + r // 2], fill=colour)


def draw_icon(d, kind, x, y, w, h, colour):
    """Simple geometric pictogram centred in the box (x, y, w, h)."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "mall":  # building + blast
        d.rectangle([cx - 34, cy - 8, cx + 34, cy + 30], fill=colour)
        for bx in (-24, -6, 12):
            d.rectangle([cx + bx, cy + 2, cx + bx + 12, cy + 14], fill=BG)
        starburst(d, cx + 26, cy - 26, 26, (255, 140, 40))
    elif kind == "tanker":  # ship hull + mine + flame
        d.polygon([(cx - 44, cy + 8), (cx + 44, cy + 8), (cx + 34, cy + 30),
                   (cx - 34, cy + 30)], fill=colour)
        d.rectangle([cx - 8, cy - 22, cx + 8, cy + 8], fill=colour)
        d.ellipse([cx + 18, cy - 34, cx + 42, cy - 10], fill=(220, 60, 50))
        for ang in range(0, 360, 45):
            import math
            a = math.radians(ang)
            d.line([cx + 30 + 12 * math.cos(a), cy - 22 + 12 * math.sin(a),
                    cx + 30 + 19 * math.cos(a), cy - 22 + 19 * math.sin(a)],
                   fill=(220, 60, 50), width=3)
        d.polygon([(cx - 40, cy - 6), (cx - 30, cy - 26), (cx - 20, cy - 6)],
                  fill=(255, 170, 40))
    elif kind == "chip":  # microchip
        d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=colour)
        d.rectangle([cx - 13, cy - 13, cx + 13, cy + 13], fill=BG)
        for i in (-18, 0, 18):
            d.line([cx + i, cy - 38, cx + i, cy - 26], fill=colour, width=5)
            d.line([cx + i, cy + 26, cx + i, cy + 38], fill=colour, width=5)
            d.line([cx - 38, cy + i, cx - 26, cy + i], fill=colour, width=5)
            d.line([cx + 26, cy + i, cx + 38, cy + i], fill=colour, width=5)
    elif kind == "bitcoin":  # coin + falling chart
        d.ellipse([cx - 32, cy - 32, cx + 32, cy + 32], fill=colour)
        d.text((cx, cy - 2), "B", font=font(FONT_B, 44), fill=INK, anchor="mm")
        d.line([(cx - 46, cy + 34), (cx - 16, cy + 18), (cx + 6, cy + 30),
                (cx + 40, cy + 2)], fill=(235, 70, 60), width=6)
        d.polygon([(cx + 40, cy + 2), (cx + 26, cy + 2), (cx + 40, cy + 16)],
                  fill=(235, 70, 60))
    elif kind == "lock":  # padlock + key dots
        d.arc([cx - 20, cy - 30, cx + 20, cy + 6], 180, 360, fill=colour, width=7)
        d.rounded_rectangle([cx - 30, cy - 4, cx + 30, cy + 34], 6, fill=colour)
        d.ellipse([cx - 5, cy + 6, cx + 5, cy + 16], fill=BG)
        d.rectangle([cx - 2, cy + 14, cx + 2, cy + 26], fill=BG)
        for dx in (-44, 44):
            d.ellipse([cx + dx - 4, cy - 6, cx + dx + 4, cy + 2], fill=GOLD)
    elif kind == "ballot":  # ballot box + paper + tick
        d.rectangle([cx - 34, cy - 2, cx + 34, cy + 32], fill=colour)
        d.rectangle([cx - 12, cy - 8, cx + 12, cy - 2], fill=BG)
        d.polygon([(cx - 8, cy - 26), (cx + 12, cy - 26), (cx + 8, cy - 6),
                   (cx - 12, cy - 6)], fill=WHITE)
        d.line([(cx - 22, cy + 14), (cx - 8, cy + 26), (cx + 26, cy - 12)],
               fill=(90, 220, 120), width=7)
    elif kind == "flags":  # Denmark + France flags
        d.rectangle([cx - 46, cy - 24, cx - 4, cy + 24], fill=(198, 12, 48))
        d.rectangle([cx - 46, cy - 6, cx - 4, cy + 6], fill=WHITE)
        d.rectangle([cx - 29, cy - 24, cx - 21, cy + 24], fill=WHITE)
        for i, c in enumerate([(0, 85, 164), (255, 255, 255), (239, 65, 53)]):
            d.rectangle([cx + 8 + i * 14, cy - 24, cx + 8 + (i + 1) * 14, cy + 24],
                        fill=c)
    elif kind == "medal":  # medal + ribbon
        d.polygon([(cx - 14, cy - 38), (cx + 2, cy - 38), (cx - 6, cy - 8),
                   (cx - 22, cy - 8)], fill=(198, 12, 48))
        d.polygon([(cx + 14, cy - 38), (cx - 2, cy - 38), (cx + 6, cy - 8),
                   (cx + 22, cy - 8)], fill=(0, 85, 164))
        d.ellipse([cx - 28, cy - 12, cx + 28, cy + 44], fill=colour)
        d.text((cx, cy + 16), "\u2605", font=font(FONT_B, 34), fill=INK, anchor="mm")
    elif kind == "tent":  # tents + rain
        d.polygon([(cx - 44, cy + 30), (cx - 12, cy - 12), (cx + 20, cy + 30)],
                  fill=colour)
        d.polygon([(cx - 6, cy + 30), (cx + 18, cy + 2), (cx + 44, cy + 30)],
                  fill=(120, 170, 220))
        for dx in (-36, -8, 22):
            d.line([(cx + dx, cy - 34), (cx + dx - 5, cy - 22)],
                   fill=(120, 170, 220), width=4)


STORIES = [
    ("KYIV \u00b7 UKRAINE", "Russian strike hits a shopping centre \u2014 at least four killed",
     "mall", (255, 140, 40)),
    ("STRAIT OF HORMUZ", "Tanker explodes after hitting a sea mine",
     "tanker", (235, 70, 60)),
    ("WASHINGTON \u00b7 TECH", "Senators grill Nvidia chief Huang over chip smuggling",
     "chip", (80, 200, 120)),
    ("MARKETS \u00b7 CRYPTO", "Bitcoin plunges ~14% to a two-year low",
     "bitcoin", (247, 147, 26)),
    ("TECH \u00b7 SECURITY", "Big Tech: switch to post-quantum encryption now",
     "lock", (90, 160, 230)),
    ("ISRAEL \u00b7 POLITICS", "Eisenkot back on track to unseat Netanyahu",
     "ballot", (140, 180, 255)),
    ("EUROPE \u00b7 DEFENCE", "Denmark and France sign nuclear-deterrence pact",
     "flags", (200, 210, 235)),
    ("NORWAY \u00b7 NOBEL", "Nobel Peace Prize committee chair removed",
     "medal", (244, 200, 77)),
    ("GAZA \u00b7 HUMANITARIAN", "Winter storms flood more than 20,000 tents",
     "tent", (120, 170, 220)),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.text((W // 2, 52), "THE WORLD IN ONE DAY", font=font(FONT_B, 52),
           fill=WHITE, anchor="mm")
    d.text((W // 2, 116), "Thursday 3 December 2026", font=font(FONT_B, 38),
           fill=GOLD, anchor="mm")
    d.line([(60, 152), (W - 60, 152)], fill=GOLD, width=3)

    # 3x3 grid
    margin, gap = 16, 12
    tw = (W - 2 * margin - 2 * gap) // 3
    th = 258
    top = 168
    f_kick = font(FONT_B, 15)
    f_head = font(FONT_B, 21)
    for i, (kicker, headline, icon, colour) in enumerate(STORIES):
        r, c = divmod(i, 3)
        x = margin + c * (tw + gap)
        y = top + r * (th + gap)
        d.rounded_rectangle([x, y, x + tw, y + th], 10, fill=CARD)
        # icon band
        d.rounded_rectangle([x, y, x + tw, y + 96], 10, fill=(16, 28, 50))
        d.rectangle([x, y + 80, x + tw, y + 96], fill=(16, 28, 50))
        draw_icon(d, icon, x, y + 4, tw, 88, colour)
        # kicker + headline
        d.text((x + 14, y + 110), kicker, font=f_kick, fill=colour)
        lines = wrap(d, headline, f_head, tw - 28)
        yy = y + 136
        for line in lines[:3]:
            d.text((x + 14, yy), line, font=f_head, fill=WHITE)
            yy += 27

    # Footer
    d.text((W // 2, 1002), "Sources: Reuters \u00b7 Just Security \u00b7 Open Chronicle",
           font=font(FONT_R, 14), fill=MUTED, anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

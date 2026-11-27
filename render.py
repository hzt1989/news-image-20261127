#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page (1024x1024 PNG).

A newspaper front page: masthead and date, then six story cards in a
2-by-3 grid. Each card carries a flat pictogram, a section kicker, a bold
headline and a short summary. Every story below was reported on
27 November 2026; no other facts or figures are used.
"""
import math

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
BG = (250, 246, 236)          # newsprint
INK = (22, 22, 22)
GREY = (104, 98, 86)
CARD_BG = (255, 255, 255)
CARD_LINE = (214, 208, 194)
ACCENT = (176, 36, 28)        # masthead rule red

SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

# (kicker, accent colour, headline, summary, icon kind)
STORIES = [
    ("NEW ZEALAND", (0, 90, 70),
     "Ruling coalition falls\none seat short",
     "Final results give Luxon's coalition 65 of 130 seats, one short of a "
     "majority. It now needs the centrist Opportunity Party to govern.",
     "ballot"),
    ("DIPLOMACY", (29, 78, 216),
     "Trump: Putin 'would like\nto make a deal'",
     "Speaking on Thanksgiving, Trump said Putin wants a deal to end the "
     "Ukraine war and would be welcome at the G20 summit in Florida.",
     "talk"),
    ("MIDDLE EAST", (176, 36, 28),
     "Strikes kill 10 in Gaza;\ndrones kill 2 in Kuwait",
     "Israeli strikes killed 10 people in Gaza. Debris from Iranian drones "
     "shot down over Kuwait killed two Italian technicians.",
     "burst"),
    ("EUROPE", (109, 40, 217),
     "EU leaders fail to agree\nbudget and Ukraine loan",
     "After 12 hours of talks in Brussels, EU leaders left with no deal on "
     "the 2028-34 budget or a new $49bn loan for Ukraine.",
     "stars"),
    ("ECONOMY", (180, 83, 9),
     "AI could displace 24m\njobs in five years",
     "A JP Morgan report warns AI could displace 24 million knowledge-worker "
     "jobs worldwide in five years, about 1.3% of the workforce a year.",
     "robot"),
    ("ASIA", (15, 118, 110),
     "Blast rocks Bangkok\nrefinery, nine hurt",
     "An explosion and fire at Bangchak's Phra Khanong refinery injured nine "
     "and forced evacuations; the plant shut down.",
     "flame"),
]


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns the lines that fit inside max_w pixels."""
    out, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def pictogram(d, kind, x, y, s, colour):
    """Flat white pictogram on a coloured rounded tile at (x, y), size s."""
    d.rounded_rectangle([x, y, x + s, y + s], radius=15, fill=colour)
    cx, cy = x + s // 2, y + s // 2
    white = (255, 255, 255)
    if kind == "ballot":
        # ballot box with a slot and a tick
        d.rectangle([x + 20, y + 34, x + 72, y + 74], outline=white, width=5)
        d.line([x + 26, y + 24, x + 66, y + 24], fill=white, width=6)
        d.line([(x + 32, y + 56), (x + 42, y + 66), (x + 62, y + 42)],
               fill=white, width=6, joint="curve")
    elif kind == "talk":
        d.rounded_rectangle([x + 14, y + 20, x + 58, y + 50], radius=9, fill=white)
        d.polygon([(x + 22, y + 50), (x + 22, y + 62), (x + 34, y + 50)], fill=white)
        d.rounded_rectangle([x + 38, y + 44, x + 80, y + 72], radius=9, fill=white)
        d.polygon([(x + 68, y + 72), (x + 68, y + 82), (x + 56, y + 72)], fill=white)
    elif kind == "burst":
        for k in range(8):
            a = math.pi * k / 4
            d.line([(cx + int(13 * math.cos(a)), cy + int(13 * math.sin(a))),
                    (cx + int(33 * math.cos(a)), cy + int(33 * math.sin(a)))],
                   fill=white, width=6)
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=white)
    elif kind == "stars":
        for k in range(12):
            a = math.pi * 2 * k / 12 - math.pi / 2
            sx = cx + int(30 * math.cos(a))
            sy = cy + int(30 * math.sin(a))
            d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=white)
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=white)
    elif kind == "robot":
        d.rounded_rectangle([x + 22, y + 28, x + 70, y + 66], radius=10, fill=white)
        d.line([(cx, y + 14), (cx, y + 28)], fill=white, width=5)
        d.ellipse([cx - 5, y + 8, cx + 5, y + 18], fill=white)
        d.ellipse([cx - 13, cy - 8, cx - 5, cy], fill=colour)
        d.ellipse([cx + 5, cy - 8, cx + 13, cy], fill=colour)
        d.line([(cx - 10, cy + 12), (cx + 10, cy + 12)], fill=colour, width=4)
    elif kind == "flame":
        # teardrop flame: a pointed top curving out to a round base
        outer = [(cx, y + 10), (cx + 10, y + 30), (cx + 24, y + 44),
                 (cx + 26, y + 62), (cx + 14, y + 78), (cx - 14, y + 78),
                 (cx - 26, y + 62), (cx - 24, y + 44), (cx - 10, y + 30)]
        d.polygon(outer, fill=white)
        inner = [(cx, y + 38), (cx + 7, y + 52), (cx + 11, y + 62),
                 (cx + 6, y + 72), (cx - 6, y + 72), (cx - 11, y + 62),
                 (cx - 7, y + 52)]
        d.polygon(inner, fill=colour)


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    d = ImageDraw.Draw(img)
    margin = 28

    # --- Masthead -------------------------------------------------------
    d.text((SIZE // 2, 28), "WORLD NEWS", font=load(SERIF, 88),
           fill=INK, anchor="ma")
    d.line([(margin, 146), (SIZE - margin, 146)], fill=INK, width=3)
    d.text((SIZE // 2, 158), "FRIDAY, 27 NOVEMBER 2026",
           font=load(SANS_B, 33), fill=INK, anchor="ma")
    d.line([(margin, 210), (SIZE - margin, 210)], fill=ACCENT, width=4)
    d.text((SIZE // 2, 222), "Six stories from a single day",
           font=load(SANS_R, 21), fill=GREY, anchor="ma")

    # --- Story cards ----------------------------------------------------
    top = 268
    gap = 16
    cw = (SIZE - 2 * margin - gap) // 2
    ch = 224
    head_w = cw - 16 - (16 + 92 + 14)

    # One headline size for all cards: the largest size at which every
    # two-line headline still fits.
    size = 29
    while size > 21:
        f = load(SANS_B, size)
        fits = True
        for _, _, head, _, _ in STORIES:
            total = 0
            for part in head.split("\n"):
                total += len(wrap_text(d, part.strip(), f, head_w))
            if total > 2:
                fits = False
                break
        if fits:
            break
        size -= 1

    for i, (kick, colour, head, summ, icon) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x0 = margin + col * (cw + gap)
        y0 = top + row * (ch + gap)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=10,
                            fill=CARD_BG, outline=CARD_LINE, width=2)
        ix, iy = x0 + 16, y0 + 16
        pictogram(d, icon, ix, iy, 92, colour)
        tx = ix + 92 + 14
        d.text((tx, iy + 5), f"0{i + 1}  \u00b7  {kick}",
               font=load(SANS_B, 19), fill=colour, anchor="la")
        f = load(SANS_B, size)
        lines = []
        for part in head.split("\n"):
            lines += wrap_text(d, part.strip(), f, head_w)
        hy = iy + 35
        for ln in lines:
            d.text((tx, hy), ln, font=f, fill=INK, anchor="la")
            hy += size + 8
        sf = load(SANS_R, 20)
        sy = iy + 92 + 14
        for ln in wrap_text(d, summ, sf, cw - 32)[:3]:
            d.text((x0 + 16, sy), ln, font=sf, fill=(62, 60, 54), anchor="la")
            sy += 27

    # --- Footer ---------------------------------------------------------
    fy = top + 3 * ch + 2 * gap + 16
    d.line([(margin, fy), (SIZE - margin, fy)], fill=CARD_LINE, width=2)
    d.text((SIZE // 2, fy + 10),
           "All six events happened or were first reported on 27 November 2026.",
           font=load(SANS_R, 18), fill=GREY, anchor="ma")

    out = "/home/hatch/workspace/makefun/news-image-entry-1127/entry.png"
    img.save(out, "PNG", optimize=True)
    print("saved", out)


if __name__ == "__main__":
    main()

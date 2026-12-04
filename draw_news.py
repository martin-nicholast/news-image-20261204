#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

The image is drawn from scratch with Pillow: no photos, no network, no
external assets. Every headline comes from news first reported on
Friday 4 December 2026 (see SOURCES in the README).
Run: python3 draw_news.py  -> writes assets/entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 38, 74)
NAVY_LIGHT = (36, 58, 102)
RED = (178, 34, 34)
GOLD = (232, 179, 60)
INK = (24, 24, 24)
GREY = (90, 90, 90)
CARD = (255, 255, 255)
TEAL = (14, 110, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 62)
F_DATE = font("DejaVuSans-Bold.ttf", 38)
F_KICK = font("DejaVuSans-Bold.ttf", 25)
F_HEAD = font("DejaVuSans-Bold.ttf", 54)
F_HEAD2 = font("DejaVuSans-Bold.ttf", 40)
F_HEAD3 = font("DejaVuSans-Bold.ttf", 26)
F_BODY = font("DejaVuSans.ttf", 29)
F_BODY2 = font("DejaVuSans.ttf", 26)
F_BODY3 = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 21)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = leading or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def card(draw, x0, y0, x1, y1, accent):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                           outline=(200, 192, 175), width=2)
    draw.rectangle([x0, y0 + 10, x0 + 8, y1 - 10], fill=accent)


def draw_train(draw, x0, y0, x1, y1):
    """Simple red locomotive with two carriages on a track."""
    draw.rectangle([x0, y1 - 14, x1, y1 - 8], fill=INK)          # rail
    for tx in range(x0 + 10, x1 - 10, 46):                       # sleepers
        draw.rectangle([tx, y1 - 18, tx + 22, y1 - 4], fill=(120, 110, 95))
    body_y0, body_y1 = y0 + 30, y1 - 22
    # carriages
    draw.rounded_rectangle([x0 + 8, body_y0, x0 + 120, body_y1], radius=8,
                           fill=RED)
    draw.rounded_rectangle([x0 + 128, body_y0, x0 + 240, body_y1], radius=8,
                           fill=(200, 60, 50))
    # loco cab
    draw.rounded_rectangle([x0 + 248, body_y0 - 26, x1 - 8, body_y1], radius=8,
                           fill=(150, 22, 22))
    for wx in (x0 + 26, x0 + 72, x0 + 146, x0 + 192, x0 + 268):
        draw.rounded_rectangle([wx, body_y0 + 14, wx + 34, body_y0 + 48],
                               radius=4, fill=(190, 225, 240))
    for cx in (x0 + 48, x0 + 168, x0 + 296):
        draw.ellipse([cx - 20, body_y1 - 6, cx + 20, body_y1 + 26],
                     fill=INK)
        draw.ellipse([cx - 8, body_y1 + 6, cx + 8, body_y1 + 22],
                     fill=(150, 150, 150))
    # flags on the loco
    draw.rectangle([x0 + 268, body_y0 - 62, x0 + 272, body_y0 - 26], fill=INK)
    draw.polygon([(x0 + 272, body_y0 - 62), (x0 + 318, body_y0 - 50),
                  (x0 + 272, body_y0 - 38)], fill=(222, 41, 16))
    draw.text((x0 + 8, y0), "BEIJING", font=F_KICK, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 132], fill=NAVY)
    d.text((40, 14), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    d.text((40, 82), "FRIDAY, 4 DECEMBER 2026", font=F_DATE, fill=GOLD)
    d.rectangle([0, 132, W, 138], fill=GOLD)

    # --- lead story ---
    card(d, 28, 156, 996, 470, RED)
    d.text((56, 176), "LEAD STORY  ·  ASIA", font=F_KICK, fill=RED)
    y = para(d, 56, 212, "KIM JONG UN", F_HEAD, 560, NAVY)
    y = para(d, 56, y + 2, "VISITS CHINA", F_HEAD, 560, NAVY)
    para(d, 56, y + 14,
         "North Korea's leader arrives in Beijing by armoured train "
         "for a state visit at Xi Jinping's invitation.",
         F_BODY, 560, INK)
    draw_train(d, 648, 190, 968, 440)

    # --- middle row ---
    card(d, 28, 486, 502, 742, TEAL)
    d.text((56, 504), "DISASTER  ·  ALASKA", font=F_KICK, fill=TEAL)
    para(d, 56, 540, "7.5 QUAKE SHAKES ALASKA", F_HEAD2, 420, NAVY)
    para(d, 56, 648, "Tsunami warning for the Aleutian Islands after a "
         "magnitude 7.5 earthquake.", F_BODY2, 420, INK)

    card(d, 522, 486, 996, 742, NAVY)
    d.text((550, 504), "DIPLOMACY  ·  NATO", font=F_KICK, fill=NAVY_LIGHT)
    para(d, 550, 540, "RUBIO WARNS OF SPILLOVER", F_HEAD2, 420, NAVY)
    para(d, 550, 648, "US Secretary of State tells NATO the Russia–Ukraine "
         "war risks a wider conflict.", F_BODY2, 420, INK)

    # --- bottom row: three stories ---
    cols = [
        (28, 268, RED, "MIDDLE EAST",
         "UAE QUITS QUAD",
         "Emirates leaves the group working on Sudan."),
        (362, 602, TEAL, "AFRICA",
         "UN HUNGER APPEAL",
         "UN seeks $2.8bn to fight famine in the Horn of Africa."),
        (646, 996, NAVY, "ASIA",
         "INDIA WOMEN'S BILL",
         "Parliament approves women's reservation in legislatures."),
    ]
    for x0, x1, accent, kick, head, body in cols:
        card(d, x0, 758, x1, 960, accent)
        d.text((x0 + 24, 774), kick, font=F_KICK, fill=accent)
        para(d, x0 + 24, 804, head, F_HEAD3, x1 - x0 - 48, NAVY)
        para(d, x0 + 24, 876, body, F_BODY3, x1 - x0 - 48, INK)

    # --- footer strip ---
    d.text((40, 980),
           "ALSO: Record El Niño set to peak  ·  5.5 quake hits Turkey  ·  "
           "Gukesh draws Game 7",
           font=F_FOOT, fill=GREY)

    os.makedirs("assets", exist_ok=True)
    img.save("assets/entry.png", optimize=True)
    print("wrote assets/entry.png",
          os.path.getsize("assets/entry.png"), "bytes")


if __name__ == "__main__":
    main()

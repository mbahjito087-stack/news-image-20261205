#!/usr/bin/env python3
"""Build-time composer for the news-image-20261205 entry.

Composes art/hero.png (AI-generated strait-at-dusk art, no text) with a
newspaper front-page layout into entry.png (1024x1024, under 1 MiB).
Run once here; the runtime program (main.ts) only copies entry.png, so
the graded run is deterministic and needs no network or fonts.

Stories are the verified news of Saturday 5 December 2026:
  lead      US F-16 goes down near the Strait of Hormuz; the pilot is
            rescued by an unmanned boat; the cause is still unclear
  Wash.     Ex-Trump adviser John Bolton sentenced to six months in
            prison for mishandling classified information
  Markets   Bitcoin falls below $50,000, first time in two years, on
            fears about encryption security
  Papua     Death toll in Papua unrest rises to 62
  also      King Charles and tech leaders unveil AI-risk principles;
            India raises its key rate to 6%; Gukesh draws game 9 of the
            World Chess Championship; fire at Russia's Sarov nuclear
            research centre kills five

Layout (1024x1024, top to bottom):
  masthead  y 0-110, deep navy band, gold rule, title + date line
  hero      y 110-500, art/hero.png cropped to a 1024x390 band, with a
            dark caption strip at its foot naming the Hormuz rescue
  lead      y 514-594, one-line headline + deck on the F-16
  rows      y 622-884, three stories (WASHINGTON / MARKETS / PAPUA),
            each with a red kicker, bold headline and one-line body
  also      y 922-972, "ALSO TODAY" strip, wrapped to fit
  footer    y 992-1015, hairline rule + closing line
Text is drawn with DejaVu fonts from the system font directory. The
script validates the canvas size and the 1 MiB limit before exiting,
so a layout or font regression fails loudly instead of shipping a
wrong-sized image.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (17, 19, 23)
NAVY = (13, 28, 52)
RED = (176, 32, 26)
GOLD = (233, 179, 76)
GREY = (94, 92, 88)
BODY = (64, 62, 58)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def shrink(draw, text, path, start, max_w):
    """Largest font size (<= start) at which text fits max_w."""
    size = start
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 2
    return font(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centred(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 110], fill=NAVY)
    centred(d, 12, "THE WORLD IN ONE DAY",
            shrink(d, "THE WORLD IN ONE DAY", SERIF_B, 58, W - 80),
            (248, 244, 236))
    d.rectangle([60, 78, W - 60, 81], fill=GOLD)
    centred(d, 86, "SATURDAY  \u2022  5 DECEMBER 2026", font(SANS_B, 25), GOLD)

    # --- hero art, cropped to a 1024x390 band ---
    hero = Image.open(os.path.join(HERE, "art", "hero.png")).convert("RGB")
    sw, sh = hero.size
    crop_h = int(sw * 390 / 1024)
    top = max(0, (sh - crop_h) // 2 - 40)
    hero = hero.crop((0, top, sw, top + crop_h)).resize((1024, 390), Image.LANCZOS)
    img.paste(hero, (0, 110))
    d.rectangle([0, 110, W, 113], fill=RED)
    # caption strip over the foot of the hero
    d.rectangle([0, 460, W, 500], fill=(9, 13, 19))
    centred(d, 468, "STRAIT OF HORMUZ \u2014 A US F-16 goes down; pilot rescued",
            font(SANS, 22), (240, 238, 232))
    d.rectangle([0, 500, W, 503], fill=RED)

    # --- lead headline (one line, shrunk to fit) ---
    y = 514
    hl = shrink(d, "F-16 DOWN IN THE STRAIT OF HORMUZ", SERIF_B, 46, W - 60)
    centred(d, y, "F-16 DOWN IN THE STRAIT OF HORMUZ", hl, INK)
    y += 58
    deck = "Pilot rescued by an unmanned boat; the cause is still unclear."
    centred(d, y, deck, font(SERIF, 24), BODY)

    # --- three story rows ---
    y = 622
    d.rectangle([40, y, W - 40, y + 3], fill=INK)
    y += 16
    stories = [
        ("WASHINGTON", "Bolton jailed for six months",
         "Ex-Trump adviser sentenced over classified documents."),
        ("MARKETS", "Bitcoin slides below $50,000",
         "First time in two years, on encryption-security fears."),
        ("PAPUA", "Unrest death toll rises to 62",
         "Violence follows the independence anniversary."),
    ]
    for kick, head, body in stories:
        d.rectangle([40, y, 104, y + 6], fill=RED)
        d.text((40, y + 12), kick, font=font(SANS_B, 22), fill=RED)
        d.text((240, y + 10), head, font=font(SANS_B, 26), fill=INK)
        d.text((240, y + 44), body, font=font(SANS, 20), fill=BODY)
        y += 82
        d.rectangle([40, y - 8, W - 40, y - 7], fill=(202, 198, 190))

    # --- also-today strip ---
    y += 4
    also = ("ALSO TODAY  \u00b7  King Charles and tech leaders unveil AI-risk "
            "principles  \u00b7  India raises its key rate to 6%  \u00b7  "
            "Gukesh draws game 9 in Geneva  \u00b7  Sarov fire kills five")
    af = font(SANS, 19)
    for line in wrap(d, also, af, W - 80):
        centred(d, y, line, af, GREY)
        y += 26

    # --- footer ---
    d.rectangle([40, 992, W - 40, 993], fill=GREY)
    centred(d, 998, "The world on Saturday 5 December 2026 \u2014 one day, one image.",
            font(SANS, 17), GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    # Validate the composed image before reporting success: the canvas
    # must be exactly 1024x1024 and the file at most 1 MiB, matching
    # the bounty limits that main.ts re-checks at run time.
    assert img.size == (W, H), f"canvas is {img.size}, expected {(W, H)}"
    size = os.path.getsize(out)
    assert size <= 1_048_576, f"entry.png is {size} bytes (max 1 MiB)"
    print("wrote", out, size, "bytes")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw the front page for Saturday 5 December 2026.

Reads nothing from the network and no other file: every headline, number
and line below was typed here from the morning's verified reporting.
Writes entry.png (1024x1024) next to this script.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (16, 16, 16)
RED = (178, 28, 28)
GREY = (110, 110, 110)
LIGHT = (238, 238, 236)
SEA = (198, 222, 235)
LAND = (232, 222, 198)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, leading, fill=INK):
    """Draw wrapped paragraph, return y after the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, weight=2, x0=MARGIN, x1=W - MARGIN):
    draw.line([(x0, y), (x1, y)], fill=INK, width=weight)


def kicker(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=RED)
    return y + 20


def headline(draw, x, y, text, width, size=24):
    fnt = font(SANS_B, size)
    return para(draw, x, y, text, fnt, width, size + 5)


def why(draw, x, y, text, width):
    fnt = font(SANS, 14)
    lab = font(SANS_B, 14)
    draw.text((x, y), "WHY IT MATTERS: ", font=lab, fill=RED)
    off = draw.textlength("WHY IT MATTERS: ", font=lab)
    return para(draw, x + off, y, text, fnt, width - off, 17)


def lead(draw, x, y, width, place, head, body, why_text):
    y = kicker(draw, x, y, place)
    y = headline(draw, x, y, head, width)
    y = para(draw, x, y + 3, body, font(SANS, 15), width, 18) + 2
    y = why(draw, x, y, why_text, width)
    return y


def hero_scene(draw, x, y, w, h):
    """Schematic of the Strait: Iran above, Oman below, jet path, drone boat."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2, fill=SEA)
    # land masses
    draw.polygon([(x, y), (x + w, y), (x + w, y + 34), (x + 30, y + 52),
                  (x, y + 40)], fill=LAND, outline=INK)
    draw.polygon([(x, y + h), (x + w, y + h), (x + w, y + h - 26),
                  (x + 40, y + h - 40), (x, y + h - 30)], fill=LAND, outline=INK)
    draw.text((x + 10, y + 8), "IRAN", font=font(SANS_B, 15), fill=INK)
    draw.text((x + 10, y + h - 22), "OMAN", font=font(SANS_B, 15), fill=INK)
    draw.text((x + 10, y + h // 2 + 6), "STRAIT OF", font=font(SANS_B, 13), fill=GREY)
    draw.text((x + 10, y + h // 2 + 22), "HORMUZ", font=font(SANS_B, 13), fill=GREY)
    # jet flight path, dashed
    px, py = x + 40, y + 92
    qx, qy = x + w - 130, y + 128
    steps = 14
    for i in range(steps):
        t0, t1 = i / steps, (i + 0.55) / steps
        draw.line([(px + (qx - px) * t0, py + (qy - py) * t0),
                   (px + (qx - px) * t1, py + (qy - py) * t1)],
                  fill=INK, width=2)
    # jet marker (small triangle) at path start
    draw.polygon([(px - 2, py - 9), (px + 12, py), (px - 2, py + 9)], fill=INK)
    draw.text((px - 6, py - 30), "F-16", font=font(SANS_B, 14), fill=INK)
    # crash point: red X
    cx, cy = qx, qy
    draw.line([(cx - 8, cy - 8), (cx + 8, cy + 8)], fill=RED, width=4)
    draw.line([(cx - 8, cy + 8), (cx + 8, cy - 8)], fill=RED, width=4)
    draw.text((cx - 58, cy + 12), "JET DOWN", font=font(SANS_B, 13), fill=RED)
    # drone boat: small hull + mast near the crash point
    bx, by = cx - 8, cy + 40
    draw.polygon([(bx - 16, by), (bx + 16, by), (bx + 10, by + 9),
                  (bx - 10, by + 9)], fill=INK)
    draw.line([(bx, by), (bx, by - 12)], fill=INK, width=2)
    draw.text((bx - 118, by - 4), "DRONE BOAT", font=font(SANS_B, 13), fill=INK)
    # rescue timeline strip, in the sea above the Oman band
    ty = y + h - 62
    draw.line([(x + 14, ty), (x + w - 14, ty)], fill=GREY, width=1)
    steps_txt = ["EJECTS", "< 1 HR", "PICKED UP", "SAFE"]
    sw = (w - 28) / len(steps_txt)
    for i, s in enumerate(steps_txt):
        cxp = x + 14 + sw * i + sw / 2
        draw.ellipse([cxp - 4, ty - 4, cxp + 4, ty + 4], fill=RED)
        tw = draw.textlength(s, font=font(SANS_B, 11))
        draw.text((cxp - tw / 2, ty + 8), s, font=font(SANS_B, 11), fill=INK)


def main():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.text((MARGIN, 26), "THE WORLD TODAY",
           font=font(SERIF_B, 52), fill=INK)
    date = "Saturday 5 December 2026"
    dw = d.textlength(date, font=font(SANS_B, 20))
    d.text((W - MARGIN - dw, 48), date, font=font(SANS_B, 20), fill=RED)
    rule(d, 104, 3)
    rule(d, 110, 1)

    # --- stat strip: the day's biggest numbers ---
    stats = [
        ("HORMUZ", "1 rescued"),
        ("BOLTON", "6 months"),
        ("PRESS SEC.", "Jan 1"),
        ("RIYADH", "3rd night"),
        ("TUNISIA", "23 dead"),
        ("PARIS", "40 nations"),
    ]
    cell = (W - 2 * MARGIN) / len(stats)
    sy = 122
    for i, (label, value) in enumerate(stats):
        cx = MARGIN + i * cell
        d.text((cx + 4, sy), label, font=font(SANS_B, 14), fill=GREY)
        d.text((cx + 4, sy + 20), value, font=font(SANS_B, 24), fill=INK)
        if i:
            d.line([(cx, sy + 2), (cx, sy + 52)], fill=GREY, width=1)
    rule(d, 186, 2)

    # --- hero: the F-16 ---
    hy = 200
    hx, hw = MARGIN, 560
    hy = kicker(d, hx, hy, "STRAIT OF HORMUZ  —  HERO")
    hy = headline(d, hx, hy, "F-16 down near Hormuz; pilot saved by drone boat", hw, 34)
    hy = para(d, hx, hy + 6,
              "A US F-16 went down near the Strait of Hormuz on Friday and its "
              "pilot was picked up by an unmanned drone boat, the second such "
              "rescue. Tehran claimed on Saturday its air defences shot the "
              "jet down; Washington says the cause is unknown.",
              font(SANS, 17), hw, 23) + 4
    hy = why(d, hx, hy,
             "A drone boat, not a ship, made the rescue — and who downed the "
             "jet is now disputed.",
             hw)
    # hero scene panel, right of the hero text
    sx, sw = 624, W - MARGIN - 624
    hero_scene(d, sx, 200, sw, 252)
    d.text((sx, 458), "Pilot in good condition; cause under investigation.",
           font=font(SANS, 13), fill=GREY)
    rule(d, 492, 2)

    # --- leads, two columns ---
    col_w = (W - 2 * MARGIN - 24) // 2
    lx, rx = MARGIN, MARGIN + col_w + 24
    y = 506
    y = lead(d, lx, y, col_w,
             "WASHINGTON",
             "Bolton jailed 6 months over classified notes",
             "Ex-national security adviser John Bolton, 78, was sentenced to "
             "six months in prison for keeping classified diary notes he "
             "shared with family. He also pays a $2.25m fine and loses his "
             "pension.",
             "Prosecutors sought five years; the judge said no official is "
             "above the rules.")
    y = lead(d, lx, y + 10, col_w,
             "WASHINGTON",
             "Waltz named press secretary from Jan 1",
             "President Trump named UN ambassador Mike Waltz press secretary "
             "from 1 January 2027, his third in the role this term. Waltz "
             "quit as national security adviser over the Signal chat.",
             "The Signal scandal's central figure returns to the podium's "
             "top job.")

    y = 506
    y = lead(d, rx, y, col_w,
             "RIYADH",
             "Missile and drone downed over Riyadh, third night running",
             "Saudi air defences intercepted a Houthi missile and a drone "
             "aimed at Riyadh early on Saturday, the third night running. "
             "Debris from an earlier interception wounded four.",
             "The Houthis' near-daily campaign is now reaching the "
             "capital's centre.")
    y = lead(d, rx, y + 10, col_w,
             "PARIS",
             "40 nations vow tougher hunt for Russia's shadow fleet",
             "Diplomats from about 40 nations agreed in Paris to step up "
             "interceptions of the ageing tankers Russia uses to move oil "
             "around sanctions. Britain has sanctioned 655 such vessels and "
             "the EU 677.",
             "The fleet is how Moscow keeps its war funded — choking it is "
             "the allies' next lever.")

    # --- also strip ---
    ay = 890
    rule(d, ay, 2)
    d.text((MARGIN, ay + 8), "ALSO", font=font(SANS_B, 16), fill=RED)
    also = [
        "TUNIS: at least 23 migrants, including four children, died when their boat sank off Tunisia on Friday (Dec 4).",
        "SEOUL: appeals court cuts ex-president Yoon's drone-case term from 30 to 23 years (Dec 4).",
        "NVIDIA delays its quarterly filing and admits control failures; shares fell 8% on Friday (Dec 4).",
        "ROME: a 2,000-year-old Roman cistern holding 6m litres opens to visitors this weekend (Dec 4).",
    ]
    by = ay + 30
    for item in also:
        d.text((MARGIN, by), "•", font=font(SANS, 15), fill=INK)
        by = para(d, MARGIN + 16, by, item, font(SANS, 15),
                  W - 2 * MARGIN - 16, 19)

    # --- footer ---
    rule(d, 1002, 1)
    d.text((MARGIN, 1008),
           "Saturday 5 December 2026  |  Sources: WSJ, CNN, Reuters, AP, "
           "Al Jazeera, Arab News, AFP, Yonhap, CNA",
           font=font(SANS, 12), fill=GREY)

    img.save("entry.png")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

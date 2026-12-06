#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Sunday 6 December 2026.

Renders a 1024x1024 newspaper front page summing up the day's world news
to entry.png (next to this script). Pure Pillow, no network, deterministic:
the same bytes every run.

Stories (all as reported 5-6 Dec 2026):
- Lead: US F-16 down in the Strait of Hormuz; pilot rescued by a drone boat;
  Iran says it seized the boat and blames another US jet (WSJ, BBC, CENTCOM).
- Fort Hood shooter Nidal Hasan executed by firing squad, first US military
  firing-squad execution since the Second World War (CNN, US Army).
- Truck fire in a Fujian expressway tunnel kills 26, most on a trapped bus
  (CCTV, Xinhua, Reuters).
- Saudi-led coalition says it destroyed a Houthi ballistic missile aimed at
  the Riyadh region, then struck Houthi targets (Reuters).
- Bitcoin falls below $42,000, lowest since January 2024, after a US warning
  that AI advances threaten some encryption (Bloomberg, CNBC, Reuters).
- The Gambia votes by marble as President Barrow seeks a third term; results
  expected on Sunday night (AP, Reuters).
- US admiral warns of a new military challenge after China tested a
  projectile fired from an orbiting satellite in October (Reuters).
Also today: Nvidia delays its 10-Q; MI6 chief calls for AI crisis hotlines;
Ireland qualify for the Women's World Cup; Papua riots kill 64; gunmen kill
eight at a Pakistan gold mine.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GRAY = (96, 92, 84)
LIGHT = (233, 227, 210)
GOLD = (184, 134, 11)
ORANGE = (214, 96, 24)
SKY = (178, 205, 224)
SEA = (64, 110, 138)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_R = "DejaVuSerif.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"

M = 36  # page margin


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to max_w pixels; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, y, x0=M, x1=W - M, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_lead_art(draw, x, y, w, h):
    """Strait of Hormuz scene: sky, sea, jet, drone boat, sun."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.rectangle([x + 2, y + 2, x + w - 2, y + int(h * 0.62)], fill=SKY)
    draw.rectangle([x + 2, y + int(h * 0.62), x + w - 2, y + h - 2], fill=SEA)
    # sun
    draw.ellipse([x + w - 72, y + 18, x + w - 28, y + 62], fill=(240, 196, 90))
    # clouds
    for cx, cy, cw in ((x + 22, y + 26, 84), (x + 130, y + 44, 66)):
        draw.ellipse([cx, cy, cx + cw, cy + 20], fill=(245, 246, 240))
    # jet silhouette (side view, nose right, swept wings + tail fin)
    jx, jy = x + 40, y + 92
    jet = [(jx, jy + 10), (jx + 150, jy), (jx + 205, jy + 8), (jx + 150, jy + 16),
           (jx + 128, jy + 14), (jx + 122, jy + 26), (jx + 104, jy + 16),
           (jx + 62, jy + 17), (jx + 48, jy + 4), (jx + 40, jy + 14),
           (jx + 18, jy + 22), (jx + 34, jy + 12)]
    draw.polygon(jet, fill=INK)
    # contrail
    draw.line([(jx - 2, jy + 8), (jx - 58, jy + 2)], fill=(245, 246, 240), width=4)
    # waves
    for wy in (y + int(h * 0.68), y + int(h * 0.76)):
        for k in range(5):
            wx = x + 12 + k * 66
            draw.arc([wx, wy, wx + 44, wy + 16], 180, 360, fill=(220, 232, 240), width=3)
    # drone boat: low hull with sensor mast
    bx, by = x + 118, y + int(h * 0.78)
    draw.polygon([(bx, by), (bx + 108, by), (bx + 94, by + 18), (bx + 14, by + 18)],
                 fill=(240, 240, 238), outline=INK)
    draw.rectangle([bx + 50, by - 30, bx + 57, by], fill=INK)
    draw.ellipse([bx + 45, by - 39, bx + 62, by - 22], fill=RED)
    # dark caption band
    draw.rectangle([x + 2, y + h - 28, x + w - 2, y + h - 2], fill=INK)
    draw.text((x + 12, y + h - 25), "STRAIT OF HORMUZ", font=font(SANS_B, 15),
              fill=(235, 240, 244))


def icon_flag(draw, x, y, s):
    """Small US flag pictogram, s = width."""
    h = int(s * 0.53)
    draw.rectangle([x, y, x + s, y + h], outline=INK, width=2)
    for i in range(7):
        if i % 2 == 0:
            draw.rectangle([x + 2, y + 2 + i * (h // 7), x + s - 2,
                            y + 2 + (i + 1) * (h // 7)], fill=RED)
    draw.rectangle([x + 2, y + 2, x + int(s * 0.42), y + 2 + 4 * (h // 7)],
                   fill=NAVY)
    for r in range(3):
        for c in range(4):
            draw.ellipse([x + 8 + c * 12, y + 6 + r * 9, x + 13 + c * 12,
                          y + 11 + r * 9], fill=(255, 255, 255))


def icon_flame(draw, x, y, s):
    h = int(s * 0.9)
    draw.rectangle([x, y, x + s, y + h], fill=(52, 44, 40))
    draw.arc([x + 6, y + 6, x + s - 6, y + h - 4], 180, 360, fill=(120, 110, 100),
             width=3)
    flame = [(x + s * 0.50, y + 10), (x + s * 0.78, y + h * 0.45),
             (x + s * 0.66, y + h * 0.45), (x + s * 0.72, y + h * 0.62),
             (x + s * 0.50, y + h * 0.78), (x + s * 0.28, y + h * 0.62),
             (x + s * 0.34, y + h * 0.45), (x + s * 0.22, y + h * 0.45)]
    draw.polygon(flame, fill=ORANGE)
    draw.polygon([(x + s * 0.50, y + h * 0.45), (x + s * 0.62, y + h * 0.66),
                  (x + s * 0.50, y + h * 0.76), (x + s * 0.38, y + h * 0.66)],
                 fill=(240, 196, 60))


def icon_rocket(draw, x, y, s):
    h = int(s * 0.9)
    draw.rectangle([x, y, x + s, y + h], fill=(226, 232, 238))
    # trail
    draw.line([(x + s * 0.5, y + h - 8), (x + s * 0.32, y + h - 30)],
              fill=GRAY, width=3)
    draw.line([(x + s * 0.5, y + h - 8), (x + s * 0.68, y + h - 30)],
              fill=GRAY, width=3)
    # body
    draw.polygon([(x + s * 0.50, y + 6), (x + s * 0.66, y + h * 0.42),
                  (x + s * 0.66, y + h * 0.72), (x + s * 0.34, y + h * 0.72),
                  (x + s * 0.34, y + h * 0.42)], fill=INK)
    draw.polygon([(x + s * 0.34, y + h * 0.42), (x + s * 0.18, y + h * 0.66),
                  (x + s * 0.34, y + h * 0.62)], fill=RED)
    draw.polygon([(x + s * 0.66, y + h * 0.42), (x + s * 0.82, y + h * 0.66),
                  (x + s * 0.66, y + h * 0.62)], fill=RED)
    draw.polygon([(x + s * 0.42, y + h * 0.72), (x + s * 0.50, y + h * 0.86),
                  (x + s * 0.58, y + h * 0.72)], fill=ORANGE)


def icon_bitcoin(draw, x, y, s):
    h = int(s * 0.9)
    draw.rectangle([x, y, x + s, y + h], fill=(250, 244, 222))
    draw.ellipse([x + s * 0.18, y + h * 0.08, x + s * 0.82, y + h * 0.92],
                 fill=(240, 178, 32), outline=(150, 100, 0), width=2)
    draw.text((x + s * 0.38, y + h * 0.20), "B", font=font(SANS_B, int(s * 0.5)),
              fill=(255, 255, 255))


def icon_marble(draw, x, y, s):
    h = int(s * 0.9)
    draw.rectangle([x, y, x + s, y + h], fill=(232, 238, 230))
    # drum
    draw.rectangle([x + s * 0.28, y + h * 0.30, x + s * 0.72, y + h * 0.86],
                   fill=NAVY, outline=INK, width=2)
    draw.ellipse([x + s * 0.28, y + h * 0.22, x + s * 0.72, y + h * 0.38],
                 fill=(90, 120, 160), outline=INK, width=2)
    # marble dropping in
    draw.ellipse([x + s * 0.44, y + 4, x + s * 0.56, y + 16], fill=RED,
                 outline=INK)
    draw.line([(x + s * 0.50, y + 16), (x + s * 0.50, y + h * 0.24)],
              fill=GRAY, width=2)


def icon_satellite(draw, x, y, s):
    h = int(s * 0.9)
    draw.rectangle([x, y, x + s, y + h], fill=(18, 24, 38))
    # orbit arc
    draw.arc([x - 6, y + h * 0.42, x + s + 6, y + h * 1.15], 200, 340,
             fill=(140, 160, 190), width=2)
    # panels
    draw.rectangle([x + s * 0.06, y + h * 0.38, x + s * 0.34, y + h * 0.52],
                   fill=(70, 110, 160), outline=(180, 200, 220))
    draw.rectangle([x + s * 0.66, y + h * 0.38, x + s * 0.94, y + h * 0.52],
                   fill=(70, 110, 160), outline=(180, 200, 220))
    # body
    draw.rectangle([x + s * 0.38, y + h * 0.30, x + s * 0.62, y + h * 0.60],
                   fill=(200, 205, 210), outline=INK)
    draw.ellipse([x + s * 0.46, y + h * 0.38, x + s * 0.54, y + h * 0.46],
                 fill=RED)
    # stars
    for sx, sy in ((0.16, 0.16), (0.84, 0.14), (0.72, 0.78), (0.20, 0.82)):
        draw.ellipse([x + s * sx, y + h * sy, x + s * sx + 3, y + h * sy + 3],
                     fill=(255, 255, 255))


def card(draw, x, y, w, h, kicker, headline, body, icon=None, kcolor=RED):
    draw.rectangle([x, y, x + w, y + h], outline=(180, 172, 150), width=1)
    draw.rectangle([x, y, x + w, y + 4], fill=kcolor)
    cx, cy = x + 14, y + 14
    if icon is not None:
        icon(draw, cx, cy, 46)
        tx = cx + 58
    else:
        tx = cx
    draw.text((tx, cy + 14), kicker, font=font(SANS_B, 15), fill=kcolor)
    cy += 58
    cy = para(draw, x + 14, cy, headline, font(SERIF, 23), w - 28, 27)
    cy += 4
    para(draw, x + 14, cy, body, font(SANS, 16), w - 28, 20)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((W // 2, 30), "THE WORLD TODAY", font=font(SERIF, 66),
           fill=INK, anchor="ma")
    rule(d, 108, width=3)
    rule(d, 113, width=1)
    d.text((W // 2, 124), "SUNDAY  6  DECEMBER  2026", font=font(SANS_B, 33),
           fill=RED, anchor="ma")
    d.text((M, 168), "ONE DAY'S WORLD NEWS — IN ONE PAGE",
           font=font(SANS_B, 15), fill=GRAY)
    d.text((W - M, 168), "No. 340  ·  PRICE: FREE", font=font(SANS_B, 15),
           fill=GRAY, anchor="ra")
    rule(d, 192, width=2)

    # ---- lead story ----
    ly = 204
    d.text((M, ly), "THE GULF  ·  LEAD STORY", font=font(SANS_B, 18), fill=NAVY)
    ly += 28
    ly = para(d, M, ly, "F-16 DOWN IN THE STRAIT OF HORMUZ",
              font(SERIF, 40), 600, 44)
    ly += 8
    ly = para(d, M, ly,
              "A US F-16 went down near the Strait of Hormuz; its pilot was "
              "picked up by an unmanned drone boat. Iran says it seized the "
              "boat — and claims a US jet shot the F-16 down.",
              font(SANS, 19), 600, 24)
    ly += 8
    ly = para(d, M, ly,
              "Washington says the cause is still under investigation — the "
              "latest flashpoint over the waterway carrying a fifth of the "
              "world's oil.",
              font(SANS, 16), 600, 21, fill=GRAY)
    draw_lead_art(d, 668, 204, 320, 236)
    rule(d, 470, width=2)

    # ---- story cards, row 1 ----
    cw, ch, gap = 304, 208, 16
    y1 = 484
    card(d, M, y1, cw, ch, "UNITED STATES", "Fort Hood shooter executed",
         "Nidal Hasan was put to death by firing squad — the first US "
         "military execution by that method since the Second World War.",
         icon=icon_flag)
    card(d, M + cw + gap, y1, cw, ch, "CHINA", "26 killed in tunnel fire",
         "A truck fire filled a Fujian expressway tunnel with smoke; most "
         "of the dead were on a bus trapped behind it.",
         icon=icon_flame)
    card(d, M + 2 * (cw + gap), y1, cw, ch, "MIDDLE EAST",
         "Missile aimed at Riyadh shot down",
         "The Saudi-led coalition says it destroyed a Houthi missile aimed "
         "at Riyadh, then struck back at Houthi targets.",
         icon=icon_rocket)

    # ---- story cards, row 2 ----
    y2 = 706
    card(d, M, y2, cw, ch, "MARKETS", "Bitcoin below $42,000",
         "Lowest since January 2024, after a US warning that AI advances "
         "threaten some encryption. $3.8bn was liquidated.",
         icon=icon_bitcoin, kcolor=NAVY)
    card(d, M + cw + gap, y2, cw, ch, "AFRICA", "Gambia votes — by marble",
         "1.1 million voters dropped marbles into drums as President "
         "Barrow seeks a third term. Results due Sunday night.",
         icon=icon_marble, kcolor=NAVY)
    card(d, M + 2 * (cw + gap), y2, cw, ch, "SPACE", "China's orbital weapon",
         "A US admiral warns of a new military challenge after Beijing "
         "tested a projectile fired from a satellite in October.",
         icon=icon_satellite, kcolor=NAVY)

    # ---- also today ----
    rule(d, 926, width=2)
    d.text((M, 938), "ALSO TODAY", font=font(SANS_B, 16), fill=RED)
    para(d, M + 124, 938,
         "Nvidia delays its quarterly filing  ·  MI6 chief seeks AI crisis "
         "hotlines  ·  Ireland reach the Women's World Cup  ·  Papua riots "
         "kill 64  ·  Eight killed at a Pakistan gold mine",
         font(SANS, 15), W - M - (M + 124), 19)

    # ---- footer ----
    rule(d, 984, width=1, fill=GRAY)
    d.text((W // 2, 992),
           "Sources: Reuters · AP · BBC · CNN · Xinhua · US Central Command — "
           "as reported 5–6 December 2026",
           font=font(SANS, 12), fill=GRAY, anchor="ma")

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()

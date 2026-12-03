#!/usr/bin/env python3
"""Draw the front page of 3 December 2026 in one image.

A program for make.fun bounty news-image-20261203. It draws a newspaper
front page summing up Thursday 3 December 2026's world news and writes it
to $MAKEFUN_OUTPUT_DIR/entry.png (or ./output/entry.png when run locally).

The news is baked into the program as verified facts (see README.md for
sources). The program takes no input, makes no network calls and uses no
randomness, so two runs write identical bytes.

Layout (1024 x 1024):
  masthead -> lead story (Kim in Beijing) + Kyiv column
  -> three tiles (Mauritania boat, India parliament, UN Lebanon report)
  -> "also today" strip and sources line.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 231)   # warm newsprint
INK = (25, 25, 25)        # near-black ink
RED = (179, 32, 44)       # headline red
NAVY = (22, 50, 79)       # deep navy
GOLD = (198, 154, 66)     # muted gold rule
GREY = (90, 86, 78)       # caption grey
LIGHT_BLUE = (214, 228, 240)
SEA = (28, 68, 110)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    """Load a DejaVu font by name, falling back to PIL's built-in font."""
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit `width` pixels."""
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    leading = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_star(draw, cx, cy, r, fill, points=5, inner=0.45):
    """A five-pointed star centred at (cx, cy)."""
    import math

    verts = []
    for i in range(points * 2):
        ang = -math.pi / 2 + i * math.pi / points
        rad = r if i % 2 == 0 else r * inner
        verts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(verts, fill=fill)


def draw_flag_china(draw, x, y, w, h):
    """Flag of China: red field, one large and four small yellow stars."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    draw_star(draw, x + w * 0.18, y + h * 0.28, h * 0.20, (255, 222, 0))
    for sx, sy in ((0.38, 0.12), (0.46, 0.24), (0.46, 0.40), (0.38, 0.50)):
        draw_star(draw, x + w * sx, y + h * sy, h * 0.08, (255, 222, 0))


def draw_flag_nk(draw, x, y, w, h):
    """Flag of North Korea: blue-white-red-white-blue bands, red star."""
    band = h / 6.0
    draw.rectangle([x, y, x + w, y + band], fill=(2, 74, 160))
    draw.rectangle([x, y + band, x + w, y + 2 * band], fill=(255, 255, 255))
    draw.rectangle([x, y + 2 * band, x + w, y + 4 * band], fill=(237, 28, 36))
    draw.rectangle([x, y + 4 * band, x + w, y + 5 * band], fill=(255, 255, 255))
    draw.rectangle([x, y + 5 * band, x + w, y + 6 * band], fill=(2, 74, 160))
    draw.ellipse([x + w * 0.10, y + h * 0.14, x + w * 0.36, y + h * 0.86],
                 fill=(255, 255, 255))
    draw_star(draw, x + w * 0.23, y + h * 0.5, h * 0.30, (237, 28, 36))


def draw_beijing_scene(draw, x, y, w, h):
    """Stylised Beijing: sky, sun, skyline, Tiananmen gate, two flags."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    # sun
    draw.ellipse([x + w - 78, y + 14, x + w - 28, y + 64], fill=(214, 140, 60))
    # distant skyline
    for bx, bw, bh in ((8, 46, 52), (62, 34, 74), (104, 52, 44), (430, 40, 66),
                       (478, 56, 48), (540, 34, 78)):
        draw.rectangle([x + bx, y + h - 96 - bh, x + bx + bw, y + h - 96],
                       fill=(168, 152, 128))
    # ground
    draw.rectangle([x, y + h - 96, x + w, y + h], fill=(196, 178, 150))
    # red carpet
    draw.polygon([(x + 150, y + h - 96), (x + 430, y + h - 96),
                  (x + 470, y + h), (x + 110, y + h)], fill=(179, 32, 44))
    # Tiananmen-style gate: red wall, five arches, roof (fits above ground)
    gx, gy, gw, gh = x + 190, y + h - 96 - 76, 200, 76
    draw.polygon([(gx - 14, gy), (gx + gw + 14, gy),
                  (gx + gw, gy - 20), (gx, gy - 20)], fill=(146, 24, 24))
    draw.rectangle([gx, gy, gx + gw, gy + gh], fill=(178, 34, 34))
    draw.rectangle([gx, gy, gx + gw, gy + 8], fill=(240, 200, 90))
    for i in range(5):
        ax = gx + 18 + i * 36
        draw.pieslice([ax, gy + 34, ax + 24, gy + 64], 180, 360, fill=(60, 20, 20))
        draw.rectangle([ax, gy + 50, ax + 24, gy + gh], fill=(60, 20, 20))
    draw_star(draw, gx + gw / 2, gy + 24, 7, (240, 200, 90))
    # flag poles with the two flags
    for fx, flag in ((x + 30, draw_flag_china), (x + w - 96, draw_flag_nk)):
        draw.line([(fx + 4, y + 30), (fx + 4, y + h - 96)], fill=INK, width=3)
        flag(draw, fx + 7, y + 34, 62, 42)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def draw_kyiv_scene(draw, x, y, w, h):
    """Kyiv at night: dark sky, skyline, a blast over the opera house."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 34, 56))
    # stars
    for sx, sy in ((18, 16), (70, 34), (150, 12), (210, 30), (260, 14),
                   (40, 58), (120, 52), (300, 44)):
        draw.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 240, 180))
    # skyline with lit windows
    import random

    rng = random.Random(3)
    bx = x + 6
    while bx < x + w - 30:
        bw = rng.randint(22, 40)
        bh = rng.randint(38, 92)
        draw.rectangle([bx, y + h - 34 - bh, bx + bw, y + h - 34], fill=(12, 18, 34))
        for wy in range(y + h - 30 - bh, y + h - 40, 12):
            for wx in range(bx + 5, bx + bw - 5, 11):
                if rng.random() < 0.4:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 120))
        bx += bw + 6
    # opera house dome
    draw.rectangle([x + 96, y + h - 78, x + 208, y + h - 34], fill=(70, 84, 110))
    draw.pieslice([x + 118, y + h - 108, x + 186, y + h - 40], 180, 360,
                  fill=(120, 140, 168))
    draw.rectangle([x + 148, y + h - 118, x + 156, y + h - 108], fill=(200, 170, 90))
    # explosion burst
    cx, cy = x + w - 62, y + 62
    for r, col in ((52, (255, 120, 20)), (38, (255, 170, 40)), (24, (255, 220, 110))):
        spikes = []
        import math

        for i in range(24):
            ang = i * math.pi / 12
            rad = r if i % 2 == 0 else r * 0.55
            spikes.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        draw.polygon(spikes, fill=col)
    # smoke
    for sx, sy, sr in ((cx - 66, cy + 26, 22), (cx - 40, cy + 44, 28),
                       (cx - 84, cy + 52, 16)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def draw_boat_scene(draw, x, y, w, h):
    """A small boat on heavy Atlantic waves, at dusk."""
    draw.rectangle([x, y, x + w, y + h], fill=(240, 196, 120))
    draw.ellipse([x + w - 66, y + 12, x + w - 26, y + 52], fill=(226, 150, 70))
    draw.rectangle([x, y + h * 0.52, x + w, y + h], fill=SEA)
    for wy in (0.58, 0.72, 0.86):
        yy = y + h * wy
        for k in range(4):
            xx = x + k * (w // 3) + (20 if k % 2 else 0)
            draw.arc([xx, yy - 14, xx + 56, yy + 14], 180, 360,
                     fill=(180, 210, 235), width=3)
    # boat hull and mast
    draw.polygon([(x + 78, y + h * 0.52), (x + 208, y + h * 0.52),
                  (x + 188, y + h * 0.72), (x + 98, y + h * 0.72)],
                 fill=(96, 58, 30))
    draw.line([(x + 143, y + h * 0.52), (x + 143, y + h * 0.18)], fill=(70, 44, 22),
              width=4)
    draw.polygon([(x + 147, y + h * 0.20), (x + 196, y + h * 0.48),
                  (x + 147, y + h * 0.48)], fill=(232, 222, 200))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def draw_parliament_scene(draw, x, y, w, h):
    """India's parliament house: dome, columns and steps."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    # dome
    draw.pieslice([x + 96, y + 8, x + 190, y + 102], 180, 360, fill=(196, 120, 60))
    draw.rectangle([x + 140, y + 2, x + 146, y + 14], fill=(150, 90, 40))
    draw.rectangle([x + 84, y + 56, x + 202, y + 66], fill=(150, 90, 40))
    # colonnade
    draw.rectangle([x + 40, y + 66, x + 246, y + 108], fill=(214, 178, 120))
    for i in range(6):
        cx = x + 52 + i * 36
        draw.rectangle([cx, y + 70, cx + 14, y + 104], fill=(244, 232, 208))
    # steps and lawn
    draw.rectangle([x + 30, y + 108, x + 256, y + 114], fill=(168, 128, 84))
    draw.rectangle([x + 20, y + 114, x + 266, y + 120], fill=(150, 112, 70))
    draw.rectangle([x, y + 120, x + w, y + h], fill=(120, 150, 90))
    # small flag
    draw.line([(x + 143, y + 2), (x + 143, y - 14)], fill=INK, width=2)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def draw_scales_scene(draw, x, y, w, h):
    """Scales of justice over a pale globe."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    draw.ellipse([x + 28, y + 8, x + w - 28, y + h - 8], outline=(90, 120, 160),
                 width=2)
    draw.ellipse([x + 70, y + 8, x + w - 70, y + h - 8], outline=(90, 120, 160),
                 width=2)
    draw.line([(x + w / 2, y + 8), (x + w / 2, y + h - 8)], fill=(90, 120, 160),
              width=2)
    # scales
    cx, cy = x + w / 2, y + h * 0.42
    draw.line([(cx, cy - 34), (cx, cy + 46)], fill=INK, width=4)
    draw.line([(cx - 58, cy - 30), (cx + 58, cy - 30)], fill=INK, width=4)
    draw.ellipse([cx - 5, cy - 40, cx + 5, cy - 30], fill=GOLD)
    for side in (-1, 1):
        px = cx + side * 58
        draw.line([(px, cy - 30), (px - 24, cy + 6)], fill=INK, width=2)
        draw.line([(px, cy - 30), (px + 24, cy + 6)], fill=INK, width=2)
        draw.pieslice([px - 26, cy - 4, px + 26, cy + 22], 0, 180, fill=GOLD)
    draw.rectangle([cx - 26, cy + 46, cx + 26, cy + 54], fill=INK)
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30                      # outer margin
    R = W - M                   # right edge

    # ---- masthead ----
    rule(d, M, R, 30, width=3)
    rule(d, M, R, 36, width=1)
    mast = SERIF_B(86)
    d.text((W / 2, 44), "THE WORLD", font=mast, fill=INK, anchor="ma")
    date_f = SANS_B(17)
    d.text((M, 128), "THURSDAY 3 DECEMBER 2026", font=date_f, fill=INK)
    d.text((R, 128), "ONE IMAGE  ·  THE DAY'S NEWS", font=date_f, fill=RED,
           anchor="ra")
    rule(d, M, R, 154, width=2)

    # ---- lead story: Kim in Beijing (left) ----
    lx, lw = M, 610
    y = 172
    d.text((lx, y), "BEIJING  ·  STATE VISIT", font=SANS_B(17), fill=RED)
    y += 26
    d.text((lx, y), "KIM IN BEIJING", font=SERIF_B(54), fill=INK)
    y += 66
    y = para(d, lx, y,
             "North Korea's leader arrives by armoured train for his first "
             "state visit to China in 15 years. Xi Jinping welcomes him in "
             "Beijing.",
             SANS(19), lw, leading=26)
    draw_beijing_scene(d, lx, y + 8, lw, 190)
    y += 8 + 190 + 10
    d.text((lx, y), "Xi and Kim meet as Beijing weighs its only treaty ally.",
           font=SERIF(15), fill=GREY)

    # ---- right column: Kyiv ----
    rx, rw = 660, R - 660
    y = 172
    d.text((rx, y), "UKRAINE  ·  WAR", font=SANS_B(17), fill=RED)
    y += 26
    d.text((rx, y), "KYIV UNDER", font=SERIF_B(38), fill=INK)
    y += 44
    d.text((rx, y), "FIRE", font=SERIF_B(38), fill=INK)
    y += 52
    draw_kyiv_scene(d, rx, y, rw, 150)
    y += 150 + 12
    para(d, rx, y,
         "Russian drone strikes kill at least 21 people across Ukraine. A "
         "drone explodes outside the German embassy in Kyiv; the National "
         "Opera is damaged. Ten are dead in the capital.",
         SANS(17), rw, leading=23)

    rule(d, M, R, 585, width=2)

    # ---- three tiles ----
    tiles = [
        ("MAURITANIA  ·  MIGRATION", "TOLL PASSES 200",
         draw_boat_scene,
         "A boat carrying about 300 people from Senegal capsizes off "
         "Mauritania. At least 224 are dead, and the toll is rising."),
        ("INDIA  ·  PARLIAMENT", "A BIGGER HOUSE",
         draw_parliament_scene,
         "The Lok Sabha passes the Delimitation Bill 363–166. Parliament "
         "grows to 850 seats, with a third reserved for women."),
        ("LEBANON  ·  UNITED NATIONS", "WAR CRIMES, SAYS UN",
         draw_scales_scene,
         "A UN report finds Israel likely committed war crimes in Lebanon "
         "— and Hezbollah attacks on civilians were war crimes too."),
    ]
    tw, gap = 302, 20
    for i, (kicker, head, scene, body) in enumerate(tiles):
        tx = M + i * (tw + gap)
        y = 601
        d.text((tx, y), kicker, font=SANS_B(14), fill=RED)
        y += 22
        d.text((tx, y), head, font=SERIF_B(23), fill=INK)
        y += 34
        scene(d, tx, y, tw, 130)
        y += 130 + 10
        para(d, tx, y, body, SANS(16), tw, leading=22)

    # ---- footer ----
    rule(d, M, R, 884, width=2)
    y = 896
    d.text((M, y), "ALSO TODAY", font=SANS_B(16), fill=RED)
    y += 24
    y = para(d, M, y,
             "Nvidia chief grilled on Capitol Hill over AI chips reaching "
             "China  ·  Germany plans a €6.7bn space-defence shield  ·  "
             "Trump clears Syria for US military aid  ·  Epstein estate's "
             "$35m settlement approved  ·  Mystery boom shakes Riyadh",
             SANS(16), R - M, leading=22)
    rule(d, M, R, 972, width=1)
    d.text((W / 2, 982), "Sources: Reuters · BBC · AP · OHCHR  —  3 December 2026",
           font=SANS(14), fill=GREY, anchor="ma")
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img = build()
    img.save(path, format="PNG")
    os.chmod(path, 0o644)
    size = os.path.getsize(path)
    print(f"wrote {path}: {img.size[0]}x{img.size[1]}, {size} bytes")
    if size > 1048576:
        print("WARNING: over the 1 MiB gate limit", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Draw the "Today's News in One Image" page for Sunday 6 December 2026.

One 1024x1024 newspaper front page for the make.fun contest sponsored by
nenkmaulana98: a masthead naming the day, one lead story (the Fort Hood
firing-squad execution) drawn as a dawn scene, six smaller story cards,
a GLOBAL SIGNALS strip and a footer line. The twist of this contest is
that the judge has no news feed, so EVERY story on the page carries its
news source and the date 6 December 2026 printed right under it.
Run: python3 render.py  ->  writes entry.png beside this file.
"""
from PIL import Image as PImage, ImageDraw as PDraw, ImageFont as PFont

CANVAS = 1024
MARGIN = 24
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

PALETTE = {
    "paper": (250, 248, 243),
    "ink": (18, 20, 26),
    "white": (255, 255, 255),
    "grey": (92, 97, 108),
    "gold": (232, 178, 60),
    "red": (196, 36, 40),
    "navy": (13, 24, 48),
    "green": (22, 116, 60),
    "orange": (238, 120, 40),
    "dawn": (120, 44, 40),
    "ground": (38, 28, 26),
    "rule": (203, 197, 184),
    "band": (238, 240, 235),
    "muted": (168, 176, 192),
    "skytext": (208, 216, 233),
    "peach": (255, 170, 120),
    "sunlight": (255, 196, 110),
    "rust": (178, 84, 20),
    "figure": (12, 12, 16),
    "pole": (210, 214, 220),
    "flagblue": (40, 60, 120),
    "srcink": (140, 30, 30),
}


def load_font(bold, size):
    return PFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def split_lines(pen, text, font, width):
    """Greedy word wrap of one string into lines no wider than width."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=font) <= width or not current:
            current = trial
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def text_height(font, leading):
    asc, desc = font.getmetrics()
    return asc + desc + leading


def put_lines(pen, x, y, lines, font, color, leading=4):
    for line in lines:
        pen.text((x, y), line, font=font, fill=color)
        y += text_height(font, leading)
    return y


canvas = PImage.new("RGB", (CANVAS, CANVAS), PALETTE["paper"])
pen = PDraw.Draw(canvas, "RGBA")

# ---------------------------------------------------------------- masthead --
pen.rectangle([0, 0, CANVAS, 104], fill=PALETTE["ink"])
pen.text((MARGIN, 6), "TODAY'S NEWS IN ONE IMAGE",
         font=load_font(True, 50), fill=PALETTE["white"])
pen.text((MARGIN, 60), "SUNDAY, 6 DECEMBER 2026",
         font=load_font(True, 32), fill=PALETTE["gold"])
tag_font = load_font(True, 23)
for pos, line in enumerate(["ONE PAGE.", "EVERY STORY", "SOURCED + DATED."]):
    wide = pen.textlength(line, font=tag_font)
    pen.text((CANVAS - MARGIN - wide, 10 + pos * 30), line,
             font=tag_font, fill=PALETTE["muted"])

# ------------------------------------------------------- hero: Fort Hood ----
top, bottom = 116, 452
pen.rectangle([MARGIN, top, CANVAS - MARGIN, bottom], fill=PALETTE["navy"])
pen.rectangle([MARGIN, top, CANVAS - MARGIN, top + 8], fill=PALETTE["red"])
for step in range(20):
    row = top + 248 + step
    shade = step / 20
    pen.line([(MARGIN, row), (CANVAS - MARGIN, row)], fill=(
        int(PALETTE["navy"][0] + (PALETTE["dawn"][0] - PALETTE["navy"][0]) * shade),
        int(PALETTE["navy"][1] + (PALETTE["dawn"][1] - PALETTE["navy"][1]) * shade),
        int(PALETTE["navy"][2] + (PALETTE["dawn"][2] - PALETTE["navy"][2]) * shade),
    ))
stamp = "FORT HOOD, TEXAS  •  DEAD AT 1:17 P.M. CST"
stamp_font = load_font(True, 18)
pen.text((CANVAS - MARGIN - pen.textlength(stamp, font=stamp_font) - 16,
          top + 14), stamp, font=stamp_font, fill=PALETTE["peach"])
sun_x, sun_y = CANVAS - MARGIN - 150, top + 128
for radius in range(84, 0, -6):
    pen.ellipse([sun_x - radius, sun_y - radius, sun_x + radius, sun_y + radius],
                fill=(PALETTE["orange"][0], PALETTE["orange"][1],
                      PALETTE["orange"][2], max(0, 34 - radius // 6)))
pen.ellipse([sun_x - 47, sun_y - 47, sun_x + 47, sun_y + 47],
            fill=PALETTE["orange"])
pen.ellipse([sun_x - 37, sun_y - 37, sun_x + 37, sun_y + 37],
            fill=PALETTE["sunlight"])
horizon = top + 268
pen.rectangle([MARGIN, horizon, CANVAS - MARGIN, bottom], fill=PALETTE["ground"])
pen.line([(MARGIN, horizon), (CANVAS - MARGIN, horizon)],
         fill=PALETTE["gold"], width=3)


def rifleman(x, base, height):
    """One soldier silhouette, rifle level at the shoulder, on the ground."""
    body = PALETTE["figure"]
    head_w = height * 0.16
    pen.ellipse([x - head_w / 2, base - height, x + head_w / 2,
                 base - height + head_w], fill=body)
    pen.rectangle([x - height * 0.11, base - height + head_w,
                   x + height * 0.11, base - height * 0.52], fill=body)
    pen.rectangle([x - height * 0.11, base - height * 0.52,
                   x - height * 0.02, base], fill=body)
    pen.rectangle([x + height * 0.02, base - height * 0.52,
                   x + height * 0.11, base], fill=body)
    shoulder = base - height * 0.78
    pen.line([(x, shoulder), (x + height * 0.62, shoulder - height * 0.06)],
             fill=body, width=5)
    pen.line([(x + height * 0.30, shoulder),
              (x + height * 0.30, shoulder + height * 0.10)], fill=body, width=4)


ground_line = bottom - 10
for idx, spot in enumerate((486, 582, 678, 774, 866)):
    rifleman(spot, ground_line, 56 + (idx % 2) * 5)
pole_x = CANVAS - MARGIN - 62
pen.line([(pole_x, horizon + 8), (pole_x, bottom - 12)],
         fill=PALETTE["pole"], width=4)
for stripe in range(7):
    pen.rectangle([pole_x + 2, horizon + 10 + stripe * 6,
                   pole_x + 50, horizon + 10 + stripe * 6 + 4],
                  fill=PALETTE["red"] if stripe % 2 == 0 else PALETTE["white"])
pen.rectangle([pole_x + 2, horizon + 10, pole_x + 22, horizon + 10 + 24],
              fill=PALETTE["flagblue"])

tx = MARGIN + 32
pen.text((tx, top + 22), "USA  •  THE LEAD STORY",
         font=load_font(True, 24), fill=PALETTE["gold"])
head_font = load_font(True, 58)
pen.text((tx, top + 50), "FORT HOOD GUNMAN", font=head_font, fill=PALETTE["white"])
pen.text((tx, top + 114), "EXECUTED.", font=head_font, fill=PALETTE["white"])
pen.rectangle([tx, top + 184, tx + 300, top + 192], fill=PALETTE["red"])
body_font = load_font(False, 23)
deck = ("Nidal Hasan, 56, who killed 13 in 2009, was executed by a "
        "volunteer firing squad — a first in 65 years.")
put_lines(pen, tx, top + 202, split_lines(pen, deck, body_font, 620),
          body_font, PALETTE["skytext"], leading=4)
pen.text((tx, bottom - 32), "SOURCE: CNN  •  SUNDAY, 6 DECEMBER 2026",
         font=load_font(True, 20), fill=PALETTE["gold"])

# ------------------------------------------------------------- story cards --
def draw_card(x0, y0, width, height, story):
    pen.rectangle([x0, y0, x0 + width, y0 + height], fill=PALETTE["white"])
    pen.rectangle([x0, y0, x0 + 12, y0 + height], fill=story["accent"])
    pen.rectangle([x0, y0, x0 + width, y0 + height],
                  outline=PALETTE["rule"], width=2)
    text_x = x0 + 28
    kick_font = load_font(True, 20)
    pen.text((text_x, y0 + 10), story["kicker"], font=kick_font,
             fill=story["accent"])
    kick_w = pen.textlength(story["kicker"], font=kick_font)
    story["mark"](text_x + kick_w + 10, y0 + 8, story["accent"])
    body = load_font(False, 17)
    body_lines = split_lines(pen, story["sub"], body, width - 44)[:3]
    body_h = len(body_lines) * text_height(body, 1)
    size = 26
    while size > 20:
        trial = load_font(True, size)
        wrapped = split_lines(pen, story["head"], trial, width - 44)
        if 38 + len(wrapped) * text_height(trial, 3) + 4 + body_h <= height - 36:
            break
        size -= 2
    card_head = load_font(True, size)
    wrapped = split_lines(pen, story["head"], card_head, width - 44)
    after = put_lines(pen, text_x, y0 + 38, wrapped, card_head,
                      PALETTE["ink"], leading=3)
    put_lines(pen, text_x, after + 4, body_lines, body, PALETTE["grey"],
              leading=1)
    pen.line([text_x, y0 + height - 32, x0 + width - 16, y0 + height - 32],
             fill=PALETTE["rule"], width=1)
    src_text = "SOURCE: " + story["src"] + "  •  6 DEC 2026"
    src_size = 16
    while src_size > 12 and pen.textlength(
            src_text, font=load_font(True, src_size)) > width - 44:
        src_size -= 1
    pen.text((text_x, y0 + height - 27), src_text,
             font=load_font(True, src_size), fill=PALETTE["srcink"])


def mark_burst(x, y, color):
    pen.polygon([(x + 13, y), (x + 17, y + 9), (x + 26, y + 5), (x + 21, y + 14),
                 (x + 26, y + 21), (x + 17, y + 21), (x + 13, y + 27),
                 (x + 9, y + 21), (x, y + 21), (x + 5, y + 14), (x, y + 5),
                 (x + 9, y + 9)], fill=color)


def mark_flame(x, y, color):
    pen.polygon([(x + 13, y), (x + 25, y + 12), (x + 20, y + 20), (x + 25, y + 26),
                 (x + 13, y + 27), (x + 1, y + 26), (x + 6, y + 20),
                 (x + 1, y + 12)], fill=color)


def mark_target(x, y, color):
    pen.ellipse([x, y, x + 26, y + 26], outline=color, width=3)
    pen.ellipse([x + 7, y + 7, x + 19, y + 19], outline=color, width=2)
    pen.ellipse([x + 11, y + 11, x + 15, y + 15], fill=color)


def mark_wave(x, y, color):
    for crest in (y + 6, y + 16):
        pen.arc([x, crest, x + 26, crest + 14], 180, 360, fill=color, width=3)


def mark_satellite(x, y, color):
    pen.rectangle([x + 9, y + 8, x + 17, y + 19], fill=color)
    pen.rectangle([x, y + 11, x + 8, y + 16], outline=color, width=2)
    pen.rectangle([x + 18, y + 11, x + 26, y + 16], outline=color, width=2)
    pen.line([x + 13, y + 8, x + 20, y + 1], fill=color, width=2)
    pen.ellipse([x + 18, y - 1, x + 22, y + 3], fill=color)


def mark_star(x, y, color):
    pen.polygon([(x + 13, y), (x + 16, y + 8), (x + 25, y + 8), (x + 18, y + 14),
                 (x + 21, y + 23), (x + 13, y + 18), (x + 5, y + 23),
                 (x + 8, y + 14), (x + 1, y + 8), (x + 10, y + 8)], fill=color)


P = PALETTE
STORIES = [
    {"kicker": "PAKISTAN • ATTACK", "accent": P["red"],
     "head": "8 HOSTAGES KILLED AT BARRICK MINE",
     "sub": "BLF gunmen stormed Barrick's Reko Diq mine. Eight hostages "
            "were executed; all 7 attackers killed.",
     "src": "REUTERS", "mark": mark_burst},
    {"kicker": "CHINA • DISASTER", "accent": P["orange"],
     "head": "26 DIE IN FUJIAN TUNNEL FIRE",
     "sub": "A truck tire fire filled the Jikeng Tunnel with smoke, "
            "trapping 58 vehicles. Five detained.",
     "src": "CHINA DAILY / CCTV", "mark": mark_flame},
    {"kicker": "UKRAINE • WAR", "accent": P["navy"],
     "head": "UKRAINE HITS RUSSIAN FUEL PLANT",
     "sub": "Missiles and drones struck the Redkino plant in Tver Oblast. "
            "Ukraine says it makes missile fuel.",
     "src": "KYIV INDEPENDENT", "mark": mark_target},
    {"kicker": "GAZA • STORM", "accent": P["green"],
     "head": "GAZA BRACES FOR ANOTHER STORM",
     "sub": "Storms damaged 103,000 tents and affected 220,000 displaced "
            "people. Another wave is forecast.",
     "src": "TRT WORLD", "mark": mark_wave},
    {"kicker": "CHINA • SPACE", "accent": P["gold"],
     "head": "CHINA FIRED A WEAPON IN ORBIT",
     "sub": "A Shiyan-33 projectile hit an Earth-launched missile in a "
            "late-October test revealed today.",
     "src": "REUTERS", "mark": mark_satellite},
    {"kicker": "USA • IMMIGRATION", "accent": P["rust"],
     "head": "MAN SHOT BY ICE CRITICAL, STABLE",
     "sub": "A 48-year-old man shot by an ICE officer in San Antonio is "
            "critical but stable, a rights group says.",
     "src": "ASSOCIATED PRESS", "mark": mark_star},
]
grid_y, card_w, card_h, card_gap = 464, 317, 198, 12
for pos, story in enumerate(STORIES):
    draw_card(MARGIN + (pos % 3) * (card_w + card_gap),
              grid_y + (pos // 3) * (card_h + card_gap),
              card_w, card_h, story)

# ------------------------------------------------------------ signals strip --
strip_y = grid_y + 2 * card_h + card_gap + 12
pen.rectangle([MARGIN, strip_y, CANVAS - MARGIN, strip_y + 88],
              fill=PALETTE["band"])
pen.rectangle([MARGIN, strip_y, CANVAS - MARGIN, strip_y + 88],
              outline=PALETTE["rule"], width=2)
pen.text((MARGIN + 20, strip_y + 6), "GLOBAL SIGNALS",
         font=load_font(True, 20), fill=PALETTE["ink"])
SIGNALS = [
    ("IRAN — TASS • 6 DEC", P["red"],
     "CIA CHIEF: U.S. NEEDS NO PEACE DEAL WITH IRAN"),
    ("NEW YORK — AL JAZEERA • 6 DEC", P["navy"],
     "MARCH HONOURS CHEF KILLED IN SUBWAY ATTACK"),
    ("HORMUZ — DUNYA NEWS • 6 DEC", P["green"],
     "IRAN: STRAIT STAYS SHUT UNTIL U.S. MEETS TERMS"),
]
col_w = (CANVAS - 2 * MARGIN - 40) // 3
for pos, (label, color, line) in enumerate(SIGNALS):
    col_x = MARGIN + 20 + pos * col_w
    if pos:
        pen.line([col_x - 10, strip_y + 32, col_x - 10, strip_y + 82],
                 fill=PALETTE["rule"], width=2)
    pen.text((col_x, strip_y + 32), label, font=load_font(True, 14), fill=color)
    sig_font = load_font(True, 15)
    put_lines(pen, col_x, strip_y + 50,
              split_lines(pen, line, sig_font, col_w - 16)[:2],
              sig_font, PALETTE["ink"], leading=1)

# ----------------------------------------------------------------- ticker ---
tick_y = strip_y + 88 + 8
pen.rectangle([0, tick_y, CANVAS, CANVAS], fill=PALETTE["ink"])
ticker = ("EVERY STORY ON THIS PAGE IS REAL, DATED SUNDAY 6 DECEMBER 2026, "
          "AND NAMED WITH ITS SOURCE")
tick_font = load_font(True, 20)
while pen.textlength(ticker, font=tick_font) > CANVAS - 2 * MARGIN:
    tick_font = load_font(True, tick_font.size - 1)
wide = pen.textlength(ticker, font=tick_font)
pen.text(((CANVAS - wide) / 2, tick_y + (CANVAS - tick_y - 26) / 2),
         ticker, font=tick_font, fill=PALETTE["white"])

canvas.save("entry.png", optimize=True)
print("entry.png written:", canvas.size)

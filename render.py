#!/usr/bin/env python3
"""Render the news-image-20261126 front page (1024x1024 PNG).

Original artwork drawn with Pillow only: flat vector-style panels, no
photos, no external assets. Run: python3 render.py  (writes entry.png).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 28                      # outer margin
GUT = 16                    # gutter
CW = W - 2 * M              # 968 content width

PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (179, 32, 42)
BLUE = (31, 58, 95)
TEAL = (18, 92, 86)
GOLD = (198, 142, 32)
GREY = (90, 86, 78)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"

def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)

F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 27)
F_KICK = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 30)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 25)
F_DECK = font("DejaVuSans.ttf", 19)
F_DECK_SM = font("DejaVuSans.ttf", 18)
F_SRC = font("DejaVuSans.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 15)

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

def text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=F_KICK, fill=color)
    return y + 24

# ---------------------------------------------------------------- artwork
def art_tariffs(d, x, y, w, h):
    # Globe with rising tariff bars and a red percent stamp.
    d.rectangle([x, y, x + w, y + h], fill=(23, 32, 54))
    cx, cy, r = x + w // 2, y + h // 2 - 4, 90
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 96, 140))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=3)
    for k in range(-1, 3):
        d.arc([cx - r, cy - r + k * 26, cx + r, cy + r + k * 26],
              200, 340, fill=(160, 200, 230), width=2)
    d.line([(cx - r, cy), (cx + r, cy)], fill=(160, 200, 230), width=2)
    d.line([(cx, cy - r), (cx, cy + r)], fill=(160, 200, 230), width=2)
    # rising bars at the foot
    base = y + h - 14
    for i, bh in enumerate([26, 44, 66, 92]):
        bx = x + 26 + i * 44
        d.rectangle([bx, base - bh, bx + 30, base], fill=GOLD)
    d.line([(x + 20, base - 100), (x + w - 24, base - 118)],
           fill=RED, width=5)
    d.polygon([(x + w - 40, base - 132), (x + w - 12, base - 132),
               (x + w - 26, base - 104)], fill=RED)
    d.text((x + w - 96, y + 12), "20%", font=font("DejaVuSans-Bold.ttf", 40),
           fill=(255, 255, 255))

def art_eu(d, x, y, w, h):
    # Blue field, circle of gold stars, parliament hemicycle.
    d.rectangle([x, y, x + w, y + h], fill=(18, 42, 92))
    cx, cy, r = x + w // 2, y + 66, 44
    for k in range(12):
        ang = -math.pi / 2 + k * math.pi / 6
        sx, sy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=GOLD)
    # hemicycle seats
    for row, rr in enumerate([26, 40, 54]):
        for k in range(9):
            ang = math.pi + (k + 0.5) * math.pi / 9
            sx = x + w // 2 + rr * 0.72 * math.cos(ang)
            sy = y + h - 24 + rr * 0.62 * math.sin(ang)
            d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4],
                      fill=GOLD if k % 3 else (255, 255, 255))
    d.rectangle([x + 12, y + h - 14, x + w - 12, y + h - 8], fill=GOLD)

def art_korea(d, x, y, w, h):
    # Night sky, missile arc and warning triangle.
    d.rectangle([x, y, x + w, y + h], fill=(10, 16, 38))
    for i in range(14):
        sx, sy = x + 10 + (i * 41) % (w - 20), y + 8 + (i * 29) % 90
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # missile rising diagonally
    mx, my = x + 30, y + h - 46
    d.polygon([(mx, my), (mx + 16, my - 10), (mx + 66, my - 62),
               (mx + 52, my - 74)], fill=(200, 200, 200))
    d.polygon([(mx + 66, my - 62), (mx + 52, my - 74), (mx + 76, my - 78)],
              fill=RED)
    d.polygon([(mx - 2, my - 2), (mx + 8, my + 8), (mx - 8, my + 14)],
              fill=(255, 176, 32))
    d.polygon([(mx + 6, my + 4), (mx + 14, my + 12), (mx + 2, my + 18)],
              fill=(255, 122, 26))
    # warning triangle
    tx, ty = x + w - 52, y + 14
    d.polygon([(tx, ty + 34), (tx + 34, ty + 34), (tx + 17, ty)],
              fill=GOLD)
    d.text((tx + 12, ty + 14), "!", font=font("DejaVuSans-Bold.ttf", 22),
           fill=(10, 16, 38))

def art_gaza(d, x, y, w, h):
    # Dusk skyline, smoke columns and a red alert band.
    d.rectangle([x, y, x + w, y + h], fill=(232, 190, 120))
    d.rectangle([x, y, x + w, y + 46], fill=(120, 60, 44))
    base = y + h
    for tx, th, tw in [(0, 96, 34), (40, 130, 30), (76, 88, 36)]:
        d.rectangle([x + tx, base - th, x + tx + tw, base], fill=(70, 44, 38))
        for wy in range(base - th + 10, base - 8, 18):
            d.rectangle([x + tx + 8, wy, x + tx + 16, wy + 8],
                        fill=(255, 214, 120))
    # smoke columns
    for sx, sy, sr in [(x + 56, y + 66, 12), (x + 96, y + 52, 15)]:
        for i, rr in enumerate([sr, sr - 3, sr - 6]):
            d.ellipse([sx - rr, sy - i * 14 - rr, sx + rr, sy - i * 14 + rr],
                      fill=(120, 110, 100))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=RED)
    d.text((x + 10, y + h - 24), "9", font=font("DejaVuSans-Bold.ttf", 20),
           fill=(255, 255, 255))

def art_giza(d, x, y, w, h):
    # Overturned tanker, flames and a charred road.
    d.rectangle([x, y, x + w, y + h], fill=(38, 38, 38))
    # road
    d.rectangle([x, y + h - 44, x + w, y + h], fill=(90, 86, 78))
    for i in range(4):
        d.rectangle([x + 10 + i * 34, y + h - 26, x + 26 + i * 34, y + h - 20],
                    fill=(255, 255, 255))
    # tanker on its side
    tx, ty = x + 14, y + h - 96
    d.ellipse([tx, ty, tx + 92, ty + 52], fill=(200, 200, 200),
              outline=(255, 255, 255), width=2)
    d.rectangle([tx + 92, ty + 8, tx + 116, ty + 44], fill=(150, 150, 150))
    d.ellipse([tx + 26, ty + 52, tx + 44, ty + 70], fill=(20, 20, 20))
    d.ellipse([tx + 76, ty + 52, tx + 94, ty + 70], fill=(20, 20, 20))
    # flames
    fx, fy = tx + 46, ty - 6
    for pts, c in [([(fx - 16, fy + 20), (fx, fy - 26), (fx + 18, fy + 20)], (255, 122, 26)),
                   ([(fx - 9, fy + 20), (fx, fy - 8), (fx + 10, fy + 20)], (255, 176, 32))]:
        d.polygon(pts, fill=c)
    d.text((x + 10, y + 10), "30", font=font("DejaVuSans-Bold.ttf", 30),
           fill=(255, 255, 255))

def art_bangkok(d, x, y, w, h):
    # Refinery towers at dusk, one stack venting steam.
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    d.rectangle([x, y, x + w, y + 34], fill=(200, 120, 40))
    base = y + h
    for tx, th, tw in [(0, 52, 26), (32, 70, 22), (60, 44, 30), (96, 60, 24)]:
        d.rectangle([x + tx, base - th, x + tx + tw, base], fill=(90, 86, 78))
    # distillation column with steam
    d.rectangle([x + w - 34, y + 22, x + w - 16, base], fill=(60, 60, 60))
    for i, rr in enumerate([7, 9, 11]):
        d.ellipse([x + w - 43 - rr, y + 18 - i * 7 - rr,
                   x + w - 43 + rr, y + 18 - i * 7 + rr],
                  fill=(255, 255, 255))

# ---------------------------------------------------------------- page
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# masthead
y = M
d.text((M, y), "THE WORLD IN ONE DAY", font=F_TITLE, fill=INK)
y += 72
d.rectangle([M, y, M + CW, y + 4], fill=INK)
y += 12
d.text((M, y), "THURSDAY  ·  26 NOVEMBER 2026", font=F_DATE, fill=RED)
d.text((M + 560, y + 4), "SIX STORIES  ·  FIVE REGIONS", font=F_KICK, fill=GREY)
y += 40
d.rectangle([M, y, M + CW, y + 4], fill=INK)
y += 14

# lead story
lead_h = 280
d.rectangle([M, y, M + CW, y + lead_h], outline=INK, width=3)
art_w = 400
art_tariffs(d, M + 3, y + 3, art_w, lead_h - 6)
tx = M + art_w + 24
ty = y + 16
ty = kicker(d, tx, ty, "TRADE  —  LEAD STORY")
lines = wrap(d, "US proposes tariffs on 14 trade partners", F_HEAD, M + CW - tx - 20)
ty = text_block(d, tx, ty, lines, F_HEAD, INK, 36)
ty += 8
deck = ("The trade chief unveils duties over excess factory capacity. "
        "China faces the highest rate, 20%, with the EU, India, Japan and "
        "South Korea also hit.")
lines = wrap(d, deck, F_DECK, M + CW - tx - 20)
ty = text_block(d, tx, ty, lines, F_DECK, INK, 26)
d.text((tx, y + lead_h - 30), "Source: Reuters / Al Jazeera", font=F_SRC, fill=GREY)
y += lead_h + GUT

# grid: stories 2-5
cell_w = (CW - GUT) // 2
cell_h = 204
stories = [
    ("EUROPE", "EU budget summit opens in Brussels",
     "Costa pushes a \u20ac1.58 trillion 2028-2034 plan and a $49bn loan "
     "for Ukraine; divisions run deep.", "AP / Reuters",
     art_eu),
    ("ASIA  ·  SECURITY", "Kim vows more nuclear weapons",
     "North Korea's leader calls deploying tactical nuclear arms an "
     "urgent task.", "Reuters",
     art_korea),
    ("MIDDLE EAST", "Israeli strikes kill nine in Gaza",
     "Overnight strikes kill a Hamas-appointed deputy minister and a "
     "senior operative.", "Reuters / IDF",
     art_gaza),
    ("AFRICA", "Fuel truck fire kills 30 in Giza",
     "A petroleum tanker overturns above a tunnel in Cairo's Warraq "
     "district; 27 vehicles burn.", "Reuters",
     art_giza),
]
for i, (kick, head, deck, src, art) in enumerate(stories):
    cx = M + (i % 2) * (cell_w + GUT)
    cy = y + (i // 2) * (cell_h + GUT)
    d.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=INK, width=2)
    iw = 132
    art(d, cx + 2, cy + 2, iw, cell_h - 4)
    tx = cx + iw + 16
    ty = cy + 12
    ty = kicker(d, tx, ty, kick)
    lines = wrap(d, head, F_HEAD_SM, cx + cell_w - tx - 12)
    ty = text_block(d, tx, ty, lines, F_HEAD_SM, INK, 30)
    ty += 4
    lines = wrap(d, deck, F_DECK_SM, cx + cell_w - tx - 12)
    text_block(d, tx, ty, lines, F_DECK_SM, INK, 23)
    d.text((tx, cy + cell_h - 24), "Source: " + src, font=F_SRC, fill=GREY)
y += 2 * cell_h + GUT

# bottom strip: story 6
strip_h = 92
d.rectangle([M, y, M + CW, y + strip_h], outline=INK, width=2)
art_bangkok(d, M + 2, y + 2, 132, strip_h - 4)
tx = M + 132 + 16
ty = y + 10
ty = kicker(d, tx, ty, "SOUTHEAST ASIA")
d.text((tx, ty), "Bangkok refinery fire under control",
       font=F_HEAD_SM, fill=INK)
d.text((tx, y + strip_h - 24),
       "Blast at the Bangchak refinery in Phra Khanong; evacuation advisory stays, no casualties.  Source: Yeni Safak",
       font=F_SRC, fill=GREY)
y += strip_h + 10

# footer
d.rectangle([M, y, M + CW, y + 2], fill=INK)
d.text((M, y + 8),
       "All six stories happened or were first reported on 26 November 2026.  Sources: Reuters, Al Jazeera, AP, IDF, Yeni Safak",
       font=F_FOOT, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

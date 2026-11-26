#!/usr/bin/env python3
"""Build entry.png: a one-page newspaper front page summing up the world news
of Wednesday 25 November 2026. Pure Pillow, no network, deterministic output."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 24, 29)
RED = (179, 32, 42)
NAVY = (16, 36, 62)
NAVY_LIGHT = (127, 178, 217)
GOLD = (160, 118, 20)
GRAY = (92, 96, 100)
SEA = (220, 235, 245)
LAND = (120, 165, 110)

NOTO = "/usr/share/fonts/truetype/noto/"
SERIF_B = NOTO + "NotoSerif-Bold.ttf"
SERIF = NOTO + "NotoSerif-Regular.ttf"
SANS_B = NOTO + "NotoSans-Bold.ttf"
SANS = NOTO + "NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=1.25):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 40  # margin

# ---------- masthead ----------
d.text((W // 2, 30), "THE WORLD TODAY", font=font(SERIF_B, 64), fill=INK, anchor="ma")
d.line([(M, 108), (W - M, 108)], fill=INK, width=3)
d.line([(M, 114), (W - M, 114)], fill=INK, width=1)
d.text((M, 122), "Wednesday, 25 November 2026", font=font(SANS_B, 21), fill=INK)
d.text((W - M, 122), "ONE DAY · ONE PAGE · THE WHOLE WORLD", font=font(SANS, 19), fill=GRAY, anchor="ra")
d.line([(M, 152), (W - M, 152)], fill=INK, width=1)

# ---------- lead story: Hormuz mines ----------
LY = 168
d.text((M, LY), "GULF SHIPPING  ·  STRAIT OF HORMUZ", font=font(SANS_B, 20), fill=RED)
lead_head = "TANKERS HIT MINES IN STRAIT OF HORMUZ"
hy = text_block(d, M, LY + 30, lead_head, font(SERIF_B, 44), INK, 610, leading=1.12)
lead_deck = ("Iran says tankers struck naval mines and caught fire after taking an "
             "unauthorised route through the strait, and warns ships to coordinate "
             "their passage. About a fifth of the world's oil normally moves "
             "through these waters.")
text_block(d, M, hy + 10, lead_deck, font(SERIF, 23), (40, 44, 48), 596, leading=1.3)

# globe visual (right of lead)
cx, cy, r = 822, 300, 108
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SEA, outline=INK, width=3)
for i, lat in enumerate((-58, -20, 20, 58)):
    w_ = int(r * (1 - (lat / 90) ** 2) ** 0.5)
    yy = cy + int(lat * r / 90)
    d.arc([cx - w_, yy - 14, cx + w_, yy + 14], 0, 360, fill=(150, 180, 200), width=1)
d.ellipse([cx - 78, cy - 62, cx - 18, cy - 8], fill=LAND)          # americas blob
d.ellipse([cx + 6, cy - 40, cx + 66, cy + 16], fill=LAND)          # europe/asia blob
d.ellipse([cx - 30, cy + 26, cx + 26, cy + 78], fill=LAND)         # africa blob
crack = [(cx - 60, cy - 100), (cx - 30, cy - 55), (cx - 48, cy - 12), (cx - 8, cy + 30),
         (cx - 26, cy + 66), (cx + 6, cy + 104)]
d.line(crack, fill=RED, width=6, joint="curve")
d.polygon([(cx + 58, cy + 96), (cx + 76, cy + 58), (cx + 94, cy + 96)], fill=(232, 120, 40))
d.polygon([(cx + 68, cy + 96), (cx + 76, cy + 74), (cx + 84, cy + 96)], fill=(245, 180, 60))
d.text((cx, cy + r + 10), "A STRAIT, ON EDGE", font=font(SANS_B, 17), fill=GRAY, anchor="ma")

d.line([(M, 486), (W - M, 486)], fill=INK, width=1)

# ---------- second story: Houthi attack on Saudi refinery ----------
SY = 502
d.rectangle([M, SY, W - M, SY + 176], fill=NAVY)
d.text((M + 24, SY + 16), "WAR IN THE GULF  ·  SAUDI ARABIA", font=font(SANS_B, 19), fill=(240, 190, 90))
text_block(d, M + 24, SY + 44, "HOUTHIS SAY THEY HIT SAUDI REFINERY",
           font(SERIF_B, 33), (245, 247, 250), 640, leading=1.15)
text_block(d, M + 24, SY + 118, "Houthis claim an attack on Ras Tanura, the kingdom's largest "
                                "refinery; the coalition says it shot down missiles and drones.",
           font(SANS, 19), (205, 218, 232), 636, leading=1.25)
# refinery silhouette
rx, ry = 730, SY + 96
TOWER = (52, 92, 138)
d.rectangle([rx, ry - 10, rx + 36, ry + 26], fill=TOWER)
d.rectangle([rx + 52, ry - 34, rx + 84, ry + 26], fill=TOWER)
d.rectangle([rx + 100, ry - 58, rx + 128, ry + 26], fill=TOWER)
d.rectangle([rx + 144, ry - 22, rx + 210, ry + 26], fill=TOWER)
d.line([(rx + 164, ry - 58), (rx + 164, ry - 22)], fill=TOWER, width=5)
d.polygon([(rx + 108, ry - 88), (rx + 124, ry - 58), (rx + 140, ry - 88)], fill=(240, 190, 90))
d.polygon([(rx + 116, ry - 76), (rx + 124, ry - 62), (rx + 132, ry - 76)], fill=(245, 180, 60))
for i in range(3):
    d.arc([rx - 10 + i * 74, ry + 30, rx + 60 + i * 74, ry + 52], 0, 180, fill=NAVY_LIGHT, width=3)

# ---------- grid of four ----------
GY = 700
items = [
    ("TRADE", RED, "U.S. PROPOSES TARIFFS ON 14 PARTNERS",
     "Rates reach as high as 40% for China; India faces 25%, or 17% with a trade deal. The EU rejects the premise."),
    ("SPACE", NAVY, "PAKISTAN'S FIRST ASTRONAUT REACHES TIANGONG",
     "Shenzhou-24 carries Muhammad Zeeshan Ali, the first Pakistani in orbit and the first foreigner aboard China's station."),
    ("DISASTER", GOLD, "CAIRO TANKER FIRE KILLS AT LEAST 31",
     "A fuel tanker overturns and ignites on Cairo's ring road; 21 are injured and dozens of cars burn in the blaze."),
    ("JUSTICE", (90, 60, 140), "U.S. JURY CONVICTS HUAWEI",
     "Huawei is found guilty on 10 of 12 counts, including bank fraud and trade-secret theft; acquitted of racketeering."),
]
col_w = (W - 2 * M - 24) // 2
row_y = GY
for row in range(2):
    row_h = 0
    for col in range(2):
        kick, color, head, deck = items[row * 2 + col]
        x = M + col * (col_w + 24)
        y = row_y
        d.text((x + 18, y), kick, font=font(SANS_B, 16), fill=color)
        hy = text_block(d, x + 18, y + 22, head, font(SERIF_B, 21), INK, col_w - 22, leading=1.1)
        dy = text_block(d, x + 18, hy + 3, deck, font(SANS, 15), (52, 56, 60), col_w - 22, leading=1.2)
        d.rectangle([x, y, x + 6, dy - 4], fill=color)
        row_h = max(row_h, dy - row_y)
    row_y += row_h + 10

# ---------- footer ----------
FY = 948
d.line([(M, FY), (W - M, FY)], fill=INK, width=2)
also = ("ALSO TODAY:  Russian missiles hit Kyiv, striking a shopping centre  ·  Leaked "
        "data puts Russian war deaths near 500,000  ·  Colombia frees all 76 hostages "
        "in a Cartagena supermarket siege  ·  Poland to create a no-fly zone")
text_block(d, M, FY + 10, also, font(SANS, 16), (52, 56, 60), W - 2 * M, leading=1.25)
d.text((W - M, H - 24), "Compiled from Reuters, BBC, Al Jazeera, NPR and Guardian reports, 25 Nov 2026",
       font=font(SANS, 14), fill=GRAY, anchor="ra")

img.save("/home/hatch/workspace/makefun/repos/news-image-20261125/entry.png", optimize=True)
print("saved")

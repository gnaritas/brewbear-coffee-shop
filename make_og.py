#!/usr/bin/env python3
# og.png 1200x630 for brewbear-coffee-shop (t_ed4b55bd) — clone pattern: rehams-cake-gallery/make_og.py
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG1, BG2 = "#f8f2e6", "#f1e7d3"
ESPRESSO, AMBER, MOCHA, HONEY, CREAM = "#241611", "#a8622d", "#6b4a32", "#c98a3c", "#f6e7c8"

img = Image.new("RGB", (W, H))
px = img.load()
top = (int(BG1[1:3], 16), int(BG1[3:5], 16), int(BG1[5:7], 16))
bot = (int(BG2[1:3], 16), int(BG2[3:5], 16), int(BG2[5:7], 16))
for y in range(H):
    t = y / H
    row = tuple(int(top[i] * (1 - t) + bot[i] * t) for i in range(3))
    for x in range(W):
        px[x, y] = row
d = ImageDraw.Draw(img)

FB = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
FR = "/System/Library/Fonts/Supplemental/Georgia.ttf"
f_big = ImageFont.truetype(FB, 92)
f_sub = ImageFont.truetype(FR, 38)
f_tag = ImageFont.truetype(FR, 28)

d.rectangle([0, 0, 14, H], fill=AMBER)

text_x = 84
d.text((text_x, 150), "Brew Bear", font=f_big, fill=ESPRESSO)
d.text((text_x, 258), "Coffee Shop", font=f_big, fill=AMBER)
d.line([(text_x, 392), (795, 392)], fill=ESPRESSO, width=3)
d.text((text_x, 412), "Coffee  ·  Breakfast  ·  Bakery", font=f_sub, fill=MOCHA)
d.text((text_x, 478), "Lac du Flambeau, Wisconsin — tribally owned, opened 2026", font=f_tag, fill=MOCHA)

# bear-in-mug mark, right side
cx, cy = 990, 315
d.ellipse([cx - 105, cy - 150, cx - 55, cy - 100], fill=HONEY)   # left ear
d.ellipse([cx + 55, cy - 150, cx + 105, cy - 100], fill=HONEY)   # right ear
d.ellipse([cx - 78, cy - 122, cx + 78, cy + 34], fill=HONEY)     # face
d.ellipse([cx - 40, cy - 28, cx + 40, cy + 22], fill=CREAM)      # muzzle
d.ellipse([cx - 30, cy - 82, cx - 14, cy - 66], fill=ESPRESSO)   # eyes
d.ellipse([cx + 14, cy - 82, cx + 30, cy - 66], fill=ESPRESSO)
d.polygon([(cx, cy - 46), (cx - 13, cy - 26), (cx + 13, cy - 26)], fill=ESPRESSO)  # nose
# mug below face
d.rounded_rectangle([cx - 118, cy + 44, cx + 118, cy + 184], radius=42, fill=AMBER)
d.arc([cx + 96, cy + 70, cx + 172, cy + 146], 300, 60, fill=AMBER, width=17)  # handle
d.rectangle([cx - 92, cy + 52, cx + 92, cy + 74], fill=BG1)  # rim highlight line
# steam curls above mug (left of the ears)
import math
def curl(sx, sy):
    pts = [(sx + 14 * math.sin(i / 2.2), sy - i * 3.4) for i in range(0, 22)]
    d.line(pts, fill=MOCHA, width=7, joint="curve")
curl(cx - 150, cy - 120); curl(cx - 110, cy - 160); curl(cx - 70, cy - 120)

img.save("/Users/rleon/.hermes/projects/websites/sites/brewbear-coffee-shop/public/og.png", "PNG", optimize=True)
print("og.png written")

# SPDX-License-Identifier: MIT
"""Tiny Robot Coffee Buddy Art Jam — make.fun entry.

Draws one square PNG (1024x1024) of a tiny robot buddy holding a cup of
coffee, deterministically, with Pillow only. No network, no API keys, no
downloaded assets. Writes to /output/entry.png (or $OUTPUT_PATH).
"""

import math
import os

from PIL import Image, ImageDraw

SIZE = 1024
SCALE = 2  # draw at 2x then downscale for clean antialiased edges
W = SIZE * SCALE

# Warm cozy palette.
CREAM_TOP = (255, 243, 224)
CREAM_BOTTOM = (255, 214, 164)
GLOW = (255, 205, 140)
GLOW_EDGE = (255, 183, 110)
OUTLINE = (62, 80, 74)          # deep warm slate for outlines
BODY = (127, 200, 188)          # soft robot teal
BODY_DARK = (94, 168, 156)
FACE = (255, 248, 236)          # cream face panel
BELLY = (214, 242, 233)         # light belly panel
CHEEK = (255, 158, 158)
EYE = (43, 52, 58)
CUP = (224, 120, 86)            # warm coral cup
CUP_DARK = (198, 96, 66)
CUP_BAND = (255, 236, 205)
COFFEE = (107, 66, 38)
STEAM = (176, 137, 104)
HEART = (235, 105, 105)
SHADOW = (214, 164, 110)
FLOOR = (247, 214, 170)
BEAN = (122, 79, 47)
SPARKLE = (255, 190, 90)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rounded(draw, box, radius, **kw):
    draw.rounded_rectangle(box, radius=radius, **kw)


def main():
    img = Image.new("RGB", (W, W), CREAM_TOP)
    d = ImageDraw.Draw(img, "RGBA")

    # --- warm vertical gradient background ---
    for y in range(W):
        d.line([(0, y), (W, y)], fill=lerp(CREAM_TOP, CREAM_BOTTOM, y / W))

    # --- soft glowing backdrop circle behind the robot ---
    cx = W // 2
    d.ellipse([cx - 700, 210, cx + 700, 1610], fill=GLOW + (255,))
    d.ellipse([cx - 700, 210, cx + 700, 1610], outline=GLOW_EDGE + (255,), width=10)

    # --- tiny sparkles and coffee beans floating around ---
    def sparkle(x, y, r):
        d.polygon(
            [(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y),
             (x + r * 0.28, y + r * 0.28), (x, y + r),
             (x - r * 0.28, y + r * 0.28), (x - r, y),
             (x - r * 0.28, y - r * 0.28)],
            fill=SPARKLE + (255,),
        )

    sparkle(300, 330, 34)
    sparkle(1760, 420, 28)
    sparkle(1680, 1150, 24)
    sparkle(360, 1080, 22)

    def bean(x, y, r, angle_deg):
        # coffee bean: dark ellipse with a light curved slit
        d.ellipse([x - r, y - int(r * 0.72), x + r, y + int(r * 0.72)],
                  fill=BEAN + (255,))
        a = math.radians(angle_deg)
        dx, dy = math.cos(a), math.sin(a)
        pts = []
        for t in range(-8, 9):
            tt = t / 8.0
            off = int(r * 0.28 * math.sin(tt * math.pi * 0.9))
            px = x + dx * tt * r * 1.1 - dy * off
            py = y + dy * tt * r * 1.1 + dx * off
            pts.append((px, py))
        d.line(pts, fill=(232, 205, 170, 255), width=10)

    bean(330, 700, 52, -30)
    bean(1730, 780, 46, 25)
    bean(1560, 300, 40, 60)

    # --- floor shadow + rug ---
    d.ellipse([cx - 520, 1560, cx + 520, 1700], fill=SHADOW + (255,))
    d.ellipse([cx - 430, 1580, cx + 430, 1680], fill=FLOOR + (255,))

    # --- robot: antenna ---
    d.line([(cx, 330), (cx, 470)], fill=OUTLINE + (255,), width=18)
    d.ellipse([cx - 42, 250, cx + 42, 334], fill=HEART + (255,),
              outline=OUTLINE + (255,), width=8)
    # antenna tip glow
    d.ellipse([cx - 18, 272, cx + 18, 308], fill=(255, 220, 220, 255))

    # --- robot: ears (side bolts) ---
    d.ellipse([330, 640, 420, 730], fill=BODY_DARK + (255,),
              outline=OUTLINE + (255,), width=8)
    d.ellipse([1630, 640, 1720, 730], fill=BODY_DARK + (255,),
              outline=OUTLINE + (255,), width=8)
    d.ellipse([352, 662, 398, 708], fill=(255, 230, 150, 255))
    d.ellipse([1652, 662, 1698, 708], fill=(255, 230, 150, 255))

    # --- robot: head ---
    rounded(d, [370, 470, 1680, 1010], radius=170,
            fill=BODY + (255,), outline=OUTLINE + (255,), width=12)
    # face panel
    rounded(d, [430, 540, 1620, 960], radius=120,
            fill=FACE + (255,), outline=OUTLINE + (255,), width=8)

    # happy eyebrows
    d.arc([560, 600, 780, 760], start=200, end=340, fill=OUTLINE + (255,), width=16)
    d.arc([1270, 600, 1490, 760], start=200, end=340, fill=OUTLINE + (255,), width=16)

    # big expressive eyes
    for ex in (700, 1350):
        d.ellipse([ex - 78, 700, ex + 78, 856], fill=EYE + (255,))
        d.ellipse([ex - 28, 716, ex + 28, 772], fill=(255, 255, 255, 255))
        d.ellipse([ex + 34, 780, ex + 62, 808], fill=(255, 255, 255, 255))
    # blush cheeks
    d.ellipse([480, 850, 620, 910], fill=CHEEK + (220,))
    d.ellipse([1430, 850, 1570, 910], fill=CHEEK + (220,))

    # open happy smile
    d.pieslice([880, 830, 1170, 1010], start=0, end=180,
               fill=(122, 62, 52, 255))
    d.pieslice([920, 900, 1130, 990], start=0, end=180,
               fill=(255, 140, 130, 255))

    # --- robot: body ---
    rounded(d, [470, 1020, 1580, 1520], radius=150,
            fill=BODY + (255,), outline=OUTLINE + (255,), width=12)
    # belly panel
    rounded(d, [620, 1100, 1430, 1470], radius=110,
            fill=BELLY + (255,), outline=OUTLINE + (255,), width=8)

    # --- robot: arms reaching forward to the cup ---
    # left arm (viewer left): shoulder to cup left side
    d.line([(500, 1150), (800, 1400)], fill=BODY_DARK + (255,), width=110)
    d.line([(500, 1150), (800, 1400)], fill=BODY + (255,), width=84)
    # right arm
    d.line([(1550, 1150), (1250, 1400)], fill=BODY_DARK + (255,), width=110)
    d.line([(1550, 1150), (1250, 1400)], fill=BODY + (255,), width=84)
    # hands (round mitts hugging the cup)
    d.ellipse([730, 1360, 860, 1490], fill=BODY + (255,),
              outline=OUTLINE + (255,), width=8)
    d.ellipse([1190, 1360, 1320, 1490], fill=BODY + (255,),
              outline=OUTLINE + (255,), width=8)

    # --- coffee mug, held up in front of the belly ---
    # handle (right side, clear loop outside the mug)
    d.arc([1245, 1360, 1445, 1560], start=270, end=90,
          fill=OUTLINE + (255,), width=36)
    d.arc([1245, 1360, 1445, 1560], start=270, end=90,
          fill=CUP + (255,), width=20)
    # mug body: tall tapered mug, wider at the rim
    d.polygon([(800, 1280), (1250, 1280), (1200, 1640), (850, 1640)],
              fill=CUP + (255,))
    d.polygon([(800, 1280), (1250, 1280), (1200, 1640), (850, 1640)],
              outline=OUTLINE + (255,))
    # rim band
    rounded(d, [788, 1268, 1262, 1340], radius=28,
            fill=CUP + (255,), outline=OUTLINE + (255,), width=10)
    # cream band around the mug
    d.polygon([(812, 1440), (1238, 1440), (1224, 1530), (826, 1530)],
              fill=CUP_BAND + (255,))
    # coffee surface
    d.ellipse([800, 1262, 1250, 1338], fill=COFFEE + (255,),
              outline=OUTLINE + (255,), width=8)
    d.ellipse([870, 1278, 1180, 1322], fill=(146, 94, 58, 255))

    # --- steam curls above the mug ---
    def steam(x, phase):
        pts = []
        for i in range(41):
            t = i / 40.0
            y = 1250 - t * 240
            xx = x + int(44 * math.sin(t * math.pi * 2.2 + phase))
            pts.append((xx, y))
        d.line(pts, fill=STEAM + (235,), width=16)

    steam(920, 0.0)
    steam(1025, 1.4)
    steam(1130, 2.6)

    # --- robot: feet (lower, clear of the mug) ---
    rounded(d, [540, 1600, 840, 1720], radius=55,
            fill=BODY_DARK + (255,), outline=OUTLINE + (255,), width=10)
    rounded(d, [1210, 1600, 1510, 1720], radius=55,
            fill=BODY_DARK + (255,), outline=OUTLINE + (255,), width=10)

    # --- floating hearts near the cup ---
    def heart(x, y, s):
        d.ellipse([x - s, y - s * 0.8, x, y + s * 0.2], fill=HEART + (255,))
        d.ellipse([x, y - s * 0.8, x + s, y + s * 0.2], fill=HEART + (255,))
        d.polygon([(x - s, y - s * 0.1), (x + s, y - s * 0.1), (x, y + s)],
                  fill=HEART + (255,))

    heart(1560, 1000, 44)
    heart(500, 950, 36)

    # --- soft frame border ---
    d.rounded_rectangle([14, 14, W - 14, W - 14], radius=60,
                        outline=(190, 140, 95, 255), width=12)

    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, format="PNG", optimize=True)
    print(f"Wrote {out} ({SIZE}x{SIZE})")


if __name__ == "__main__":
    main()

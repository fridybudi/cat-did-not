#!/usr/bin/env python3
"""Draw cat.png (1024x1024): a very innocent cat beside a freshly tipped mug.

Rendered at 2x with Pillow and downscaled for smooth edges. The joke reads at
a glance: calm wide-eyed cat, mug on its side, coffee everywhere, and a trail
of coffee paw prints leading straight from the spill to the cat.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024 * S
img = Image.new("RGB", (W, H), (246, 232, 205))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size * S)
        except OSError:
            continue
    return ImageFont.load_default()


# ---- kitchen wall + tiles -------------------------------------------------
for y in range(0, 640, 80):
    for x in range(0, 1024, 128):
        shade = 238 + ((x // 128 + y // 80) % 2) * 8
        d.rectangle(box(x, y, x + 128, y + 80), fill=(shade, shade - 18, shade - 62))
        d.rectangle(box(x, y, x + 128, y + 80), outline=(214, 192, 152), width=3 * S)

# window with morning light, top left
d.rounded_rectangle(box(56, 52, 330, 330), 18 * S, fill=(190, 224, 238), outline=(120, 88, 58), width=14 * S)
d.line([P(193, 52), P(193, 330)], fill=(120, 88, 58), width=10 * S)
d.line([P(56, 191), P(330, 191)], fill=(120, 88, 58), width=10 * S)
d.ellipse(box(86, 84, 158, 156), fill=(255, 214, 92))          # sun
d.ellipse(box(210, 96, 300, 140), fill=(255, 255, 255, 220))   # cloud
d.ellipse(box(240, 78, 322, 128), fill=(255, 255, 255, 220))
d.polygon([P(56, 330), P(210, 252), P(330, 330)], fill=(146, 190, 130))  # hill

# shelf with jars, top right
d.rectangle(box(640, 150, 980, 172), fill=(140, 96, 58))
for i, (jx, col) in enumerate([(668, (206, 84, 66)), (756, (86, 150, 140)), (844, (232, 172, 66))]):
    d.rounded_rectangle(box(jx, 78, jx + 66, 150), 10 * S, fill=col)
    d.rectangle(box(jx - 4, 64, jx + 70, 82), fill=(96, 66, 42))
d.ellipse(box(930, 96, 972, 150), fill=(104, 168, 96))  # little plant
d.polygon([P(936, 150), P(966, 150), P(958, 122), P(944, 122)], fill=(190, 104, 70))

# ---- counter --------------------------------------------------------------
d.rectangle(box(0, 640, 1024, 1024), fill=(168, 116, 72))
for y in range(680, 1024, 64):
    d.line([P(0, y), P(1024, y)], fill=(146, 98, 60), width=4 * S)
for _ in range(90):  # wood grain flecks
    x, y = random.uniform(0, 1024), random.uniform(650, 1010)
    d.line([P(x, y), P(x + random.uniform(24, 70), y)], fill=(156, 106, 64), width=3 * S)
d.rectangle(box(0, 632, 1024, 652), fill=(196, 144, 92))

# soft shadows
d.ellipse(box(500, 880, 930, 968), fill=(0, 0, 0, 46))   # under cat
d.ellipse(box(96, 800, 470, 900), fill=(0, 0, 0, 40))    # under mug/spill

# ---- coffee spill ---------------------------------------------------------
coffee = (84, 48, 26)
spill = [(150, 838), (250, 800), (380, 806), (452, 848), (430, 892),
         (330, 918), (196, 910), (128, 880)]
d.polygon([P(x, y) for x, y in spill], fill=coffee)
d.ellipse(box(180, 822, 400, 896), fill=(104, 62, 34))
d.ellipse(box(226, 836, 330, 874), fill=(128, 82, 46))   # sheen
for (x, y, r) in [(108, 826, 13), (486, 884, 11), (452, 806, 8), (140, 928, 9), (520, 842, 7)]:
    d.ellipse(box(x - r, y - r * 0.6, x + r, y + r * 0.6), fill=coffee)
# drip running toward the counter edge
d.polygon([P(300, 902), P(336, 902), P(326, 986), P(308, 986)], fill=coffee)
d.ellipse(box(302, 972, 334, 1006), fill=coffee)


def paw_print(cx, cy, scale=1.0, angle=0.0, col=coffee):
    """One coffee paw print: main pad + four toes, rotated by angle (deg)."""
    a = math.radians(angle)
    def rot(dx, dy):
        return P(cx + (dx * math.cos(a) - dy * math.sin(a)) * scale,
                 cy + (dx * math.sin(a) + dy * math.cos(a)) * scale)
    pad = [rot(-16, 6), rot(0, -4), rot(16, 6), rot(12, 20), rot(-12, 20)]
    d.polygon(pad, fill=col)
    for dx, dy in [(-24, -10), (-9, -20), (8, -20), (23, -9)]:
        tx, ty = rot(dx, dy)
        r = 7 * scale * S
        d.ellipse([tx - r, ty - r * 1.25, tx + r, ty + r * 1.25], fill=col)


# the damning trail: spill -> cat
paw_print(472, 876, 1.45, 78)
paw_print(548, 930, 1.45, 96)
paw_print(624, 882, 1.5, 80)
paw_print(692, 936, 1.5, 98)

# ---- tipped mug -----------------------------------------------------------
# body lying on its side, mouth facing right toward the spill
mug = (206, 62, 52)
mug_dark = (164, 42, 38)
d.polygon([P(168, 690), P(356, 716), P(356, 812), P(168, 838)], fill=mug)
d.polygon([P(168, 690), P(356, 716), P(356, 748), P(168, 722)], fill=(226, 92, 78))
d.ellipse(box(128, 684, 208, 844), fill=mug_dark)                    # base
d.ellipse(box(142, 700, 194, 828), fill=(226, 92, 78))
d.ellipse(box(316, 706, 396, 822), fill=(250, 240, 226))            # mouth rim
d.ellipse(box(330, 720, 382, 808), fill=coffee)                      # coffee inside
d.ellipse(box(338, 734, 368, 776), fill=(128, 82, 46))
# handle sticking up
d.arc(box(196, 612, 316, 726), start=180, end=360, fill=mug_dark, width=22 * S)
d.arc(box(196, 612, 316, 726), start=180, end=360, fill=mug, width=13 * S)
# label on the mug
d.rounded_rectangle(box(206, 740, 318, 792), 8 * S, fill=(250, 240, 226))
d.text(P(262, 766), "NOT\nME", font=font(21), fill=mug_dark, anchor="mm", align="center", spacing=0)
# last drops arcing from the mouth
for (x, y, r) in [(404, 756, 8), (428, 786, 6), (414, 818, 5)]:
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=coffee)

# spoon flung aside
d.line([P(96, 948), P(196, 912)], fill=(176, 182, 190), width=11 * S)
d.ellipse(box(186, 892, 238, 928), fill=(196, 202, 210), outline=(150, 156, 166), width=3 * S)

# ---- the cat (completely innocent) ---------------------------------------
fur = (238, 150, 66)
fur_dark = (206, 112, 42)
cream = (255, 238, 214)
ink = (52, 36, 26)

# tail curled around the side, tip twitching up
d.arc(box(806, 700, 986, 946), start=-40, end=190, fill=fur_dark, width=54 * S)
d.arc(box(806, 700, 986, 946), start=-40, end=190, fill=fur, width=40 * S)
for ang in (10, 60, 115):
    x = 896 + 88 * math.cos(math.radians(ang))
    y = 823 + 120 * math.sin(math.radians(ang))
    d.ellipse(box(x - 17, y - 13, x + 17, y + 13), fill=fur_dark)
d.ellipse(box(928, 668, 986, 736), fill=cream)  # tail tip

# body, sitting upright
d.ellipse(box(566, 560, 874, 952), fill=fur)
d.ellipse(box(636, 640, 806, 940), fill=cream)  # belly
# haunches
d.ellipse(box(548, 790, 680, 950), fill=fur)
d.ellipse(box(762, 790, 894, 950), fill=fur)
# back stripes
for i, y in enumerate((600, 648, 696)):
    d.arc(box(576 + i * 6, y, 700, y + 90), start=200, end=320, fill=fur_dark, width=13 * S)
    d.arc(box(742, y, 866 - i * 6, y + 90), start=220, end=340, fill=fur_dark, width=13 * S)

# front legs + paws (one paw has coffee on it — purely circumstantial)
d.rounded_rectangle(box(646, 760, 706, 936), 26 * S, fill=fur)
d.rounded_rectangle(box(736, 760, 796, 936), 26 * S, fill=fur)
d.ellipse(box(632, 912, 720, 962), fill=cream)
d.ellipse(box(722, 912, 810, 962), fill=cream)
for px in (662, 690, 752, 780):  # toe lines
    d.line([P(px, 930), P(px, 952)], fill=fur_dark, width=4 * S)
d.ellipse(box(640, 918, 692, 952), fill=(84, 48, 26, 190))  # coffee-soaked paw

# ears
for (pts, inner) in [
    ([(596, 372), (580, 226), (700, 300)], [(606, 344), (600, 262), (668, 306)]),
    ([(846, 372), (862, 226), (742, 300)], [(836, 344), (842, 262), (774, 306)]),
]:
    d.polygon([P(x, y) for x, y in pts], fill=fur)
    d.polygon([P(x, y) for x, y in inner], fill=(244, 168, 158))

# head
d.ellipse(box(566, 262, 876, 596), fill=fur)
d.ellipse(box(622, 420, 820, 592), fill=cream)  # muzzle/chin patch
# forehead stripes
for x in (676, 721, 766):
    d.line([P(x, 282), P(x + (x - 721) // 4, 338)], fill=fur_dark, width=12 * S)
# cheek stripes
for (x0, y0, x1, y1) in [(580, 430, 634, 446), (586, 478, 636, 484),
                         (862, 430, 808, 446), (856, 478, 806, 484)]:
    d.line([P(x0, y0), P(x1, y1)], fill=fur_dark, width=10 * S)

# raised innocent brows
d.arc(box(624, 352, 700, 404), start=200, end=335, fill=ink, width=9 * S)
d.arc(box(742, 352, 818, 404), start=205, end=340, fill=ink, width=9 * S)

# huge round eyes, looking straight at you (who, me?)
for cx in (662, 780):
    d.ellipse(box(cx - 44, 388, cx + 44, 488), fill=(255, 255, 255))
    d.ellipse(box(cx - 30, 402, cx + 30, 474), fill=(88, 168, 96))   # iris
    d.ellipse(box(cx - 15, 416, cx + 15, 460), fill=ink)              # pupil
    d.ellipse(box(cx - 20, 410, cx + 2, 434), fill=(255, 255, 255))   # glint
    d.ellipse(box(cx + 8, 448, cx + 20, 462), fill=(255, 255, 255, 200))

# nose + tiny 'o' mouth of pure surprise
d.polygon([P(704, 496), P(738, 496), P(721, 518)], fill=(232, 110, 120))
d.ellipse(box(706, 528, 736, 560), outline=ink, width=6 * S)
# blush
d.ellipse(box(596, 496, 656, 532), fill=(244, 150, 140, 130))
d.ellipse(box(786, 496, 846, 532), fill=(244, 150, 140, 130))
# whiskers
for (x0, y0, x1, y1) in [(640, 500, 536, 478), (640, 522, 540, 526), (644, 542, 556, 572),
                         (802, 500, 906, 478), (802, 522, 902, 526), (798, 542, 886, 572)]:
    d.line([P(x0, y0), P(x1, y1)], fill=(255, 255, 255), width=5 * S)

# coffee splatter on the chest — the cat has no comment
for (x, y, r) in [(700, 668, 10), (736, 700, 7), (676, 712, 6), (752, 656, 5)]:
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(84, 48, 26, 210))

# halo of innocence (slightly crooked)
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse(box(632, 168, 812, 222), outline=(255, 204, 64, 255), width=13 * S)
halo = halo.rotate(4, resample=Image.BICUBIC, center=P(721, 195))
img.paste(Image.alpha_composite(img.convert("RGBA"), halo).convert("RGB"), (0, 0))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("cat.png", optimize=True)
print("cat.png written", img.size)

"""Vendor map on SWC's own galaxy map (1000x1000 GIF, 1 px per galaxy unit, (0,0) at the centre, north up)."""
import sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

OUT, BASE = sys.argv[1], sys.argv[2]
PLAIN = "--plain" in sys.argv[3:]   # no markers: the page puts clickable ones on top
W, H = 1000, 1000
MAP_Y = 0                        # where the 1000x1000 map sits on the canvas
F = "C:/Windows/Fonts/"
def font(name, size): return ImageFont.truetype(F + name, size)
T_BOLD, T_REG, MONO = "trebucbd.ttf", "trebuc.ttf", "cour.ttf"

BG = (12, 9, 9)
RED, GOLD, GOLD_T = (192, 57, 43), (184, 146, 58), (212, 171, 78)
HI, DIM, MUTED, LINE, PANEL = (242, 235, 229), (185, 174, 166), (122, 106, 99), (43, 28, 26), (21, 16, 16)
GREEN = (111, 207, 127)

def to_px(x, y):
    return 500 + x, MAP_Y + 500 - y

# base: SWC map, desaturated and warmed so the red/gold markers carry the colour
base = Image.open(BASE).convert("RGB")
gray = ImageOps.grayscale(base)
warm = ImageOps.colorize(gray, black=(8, 6, 6), white=(235, 205, 180), mid=(110, 80, 66))
warm = ImageEnhance.Brightness(warm).enhance(0.62)   # dimmer, so the overlay reads first
img = Image.new("RGB", (W, H), BG)
img.paste(warm, (0, MAP_Y))
# fade the map's top and bottom edges into the background
fade = 60
for i in range(fade):
    a = 1 - i / fade
    for y in (MAP_Y + i, MAP_Y + 999 - i):
        row = img.crop((0, y, W, y + 1))
        img.paste(Image.blend(row, Image.new("RGB", (W, 1), BG), a), (0, y))
d = ImageDraw.Draw(img)

shops = [
    ("CSILLA", "Chiss Space", [("System", "Csilla (-320, 200)"), ("Planet", "Csilla (6, 14)"), ("City", "Ac`siel (5, 4)"), ("Ground", "(8, 6)")], ("RESTRICTED", GOLD_T), (-320, 200), "tl"),
    ("NIMBAN", "Hutt Space", [("System", "Nimban (340, 60)"), ("Planet", "Nimban (10, 6)"), ("City", "Nelvaan (8, 2)"), ("Ground", "(17, 15)")], ("PUBLIC", GREEN), (340, 60), "tr"),
    ("SHOWNAR", "Torch Nebula", [("System", "Shownar (194, -368)"), ("Orbit", "Position (9, 15)"), ("Station", "[SSS] Home Shop"), ("", "& Vehicle Pickup")], ("PUBLIC", GREEN), (194, -368), "bl"),
    ("TATOOINE", "Arkanis", [("System", "Tatoo (296, -248)"), ("Planet", "Tatooine (6, 12)"), ("City", "Mos Espa (9, 8)"), ("Ground", "(4, 11)")], ("PUBLIC", GREEN), (296, -248), "br"),
]
# Callouts are HTML boxes above (1 Csilla, 2 Nimban) and below (3 Shownar, 4 Tatooine) the picture.
# Each marker carries the same number as its box; each lead line is bold, outlined, and ends in an
# arrow at the picture edge inside the matching box's half.
LINE_C = (247, 200, 82)
CASE = (0, 0, 0)
paths = {
    "CSILLA":   lambda px, py: [(px, py), (px, 0)],
    "NIMBAN":   lambda px, py: [(px, py), (px, 0)],
    "SHOWNAR":  lambda px, py: [(px, py), (px, 950), (430, 950), (430, H)],
    "TATOOINE": lambda px, py: [(px, py), (px, H)],
}
f_num, f_lbl = font(T_BOLD, 24), font(T_BOLD, 24)
def poly(pts, fill, width):
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in pts[1:-1]:
        r = width / 2
        d.ellipse((x - r, y - r, x + r, y + r), fill=fill)
for n, (name, sector, lines, (tag, tagc), coords, corner) in enumerate([] if PLAIN else shops, 1):   # then markers and labels on top
    px, py = to_px(*coords)
    # numbered marker
    d.ellipse((px - 27, py - 27, px + 27, py + 27), outline=(120, 30, 22), width=4)
    d.ellipse((px - 19, py - 19, px + 19, py + 19), fill=RED, outline=HI, width=3)
    t = str(n)
    d.text((px - d.textlength(t, font=f_num) / 2, py - 15), t, font=f_num, fill=HI)
    # name label with a dark plate so it reads on the map
    lw = d.textlength(name, font=f_lbl)
    lx = px - 34 - lw if (name in ("SHOWNAR",) or px + 34 + lw > W - 10) else px + 34
    ly = py - 14
    d.rectangle((lx - 6, ly - 4, lx + lw + 6, ly + 30), fill=(12, 9, 9), outline=(70, 40, 32))
    d.text((lx, ly), name, font=f_lbl, fill=HI)
d.rectangle((0, 0, W - 1, H - 1), outline=LINE, width=2)

img.convert("RGB").save(OUT, quality=86, optimize=True, progressive=True)
print(img.size)

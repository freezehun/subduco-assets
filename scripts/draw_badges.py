"""Round number badges (1-4) matching the map markers; images, so SWC's editor can't square them off."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

OUTDIR, SIZE, SS = sys.argv[1], 48, 8
N = SIZE * SS
RED, RING, HI = (192, 57, 43), (242, 235, 229), (242, 235, 229)
BG = (21, 16, 16)   # box background, so the corners blend in
f = ImageFont.truetype("C:/Windows/Fonts/trebucbd.ttf", int(N * .5))
for n in range(1, 5):
    im = Image.new("RGB", (N, N), BG)
    d = ImageDraw.Draw(im)
    d.ellipse((SS, SS, N - SS, N - SS), fill=(120, 30, 22))
    d.ellipse((N * .09, N * .09, N * .91, N * .91), fill=RED, outline=RING, width=int(N * .07))
    t = str(n)
    l, tp, r, b = d.textbbox((0, 0), t, font=f)
    d.text(((N - (r - l)) / 2 - l, (N - (b - tp)) / 2 - tp), t, font=f, fill=HI)
    im.resize((SIZE, SIZE), Image.LANCZOS).save(os.path.join(OUTDIR, f"num-{n}.png"), optimize=True)
print("ok")

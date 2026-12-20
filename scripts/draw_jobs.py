"""Original job emblems for the Subduco page: one ringed badge per position, drawn at 4x and scaled down."""
import math, sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUTDIR = sys.argv[1]
SIZE, SS = 200, 4
N = SIZE * SS
C = N / 2
BG, PANEL = (12, 9, 9), (21, 16, 16)
RED, DRED = (192, 57, 43), (94, 38, 32)
GOLD, GOLD_HI, GOLD_LO = (212, 171, 78), (247, 214, 130), (132, 98, 38)
FONT = "C:/Windows/Fonts/trebucbd.ttf"

def P(x, y):  # unit coords (-1..1) to canvas
    return C + x * N * 0.30, C + y * N * 0.30

def base():
    im = Image.new("RGB", (N, N), BG)
    d = ImageDraw.Draw(im)
    # soft red glow behind the badge
    glow = Image.new("RGB", (N, N), (0, 0, 0))
    ImageDraw.Draw(glow).ellipse((C - N * .40, C - N * .40, C + N * .40, C + N * .40), fill=(70, 20, 14))
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(N * .06)), 0.6)
    d = ImageDraw.Draw(im)
    r1, r2 = N * .44, N * .40
    d.ellipse((C - r1, C - r1, C + r1, C + r1), fill=PANEL, outline=RED, width=SS * 5)
    d.ellipse((C - r2, C - r2, C + r2, C + r2), outline=DRED, width=SS * 2)
    # tick marks around the ring, like a seal
    for k in range(36):
        a = k * math.pi / 18
        ro, ri = N * .435, (N * .415 if k % 3 else N * .405)
        d.line((C + ri * math.cos(a), C + ri * math.sin(a), C + ro * math.cos(a), C + ro * math.sin(a)), fill=DRED, width=SS * 2)
    return im, d

def poly(d, pts, fill=None, outline=GOLD, w=6):
    pts = [P(*p) for p in pts]
    if fill: d.polygon(pts, fill=fill)
    d.line(pts + [pts[0]], fill=outline, width=SS * w, joint="curve")

def finish(im, name):
    im.resize((SIZE, SIZE), Image.LANCZOS).save(os.path.join(OUTDIR, name), quality=92)

# 1 Gofer: an isometric supply crate with a strap
im, d = base()
t, s = 0.58, 0.5
top = [(0, -t - .25), (t, -.25 - t / 2 + .04), (0, -.25 + .04 + 0.02), (-t, -.25 - t / 2 + .04)]
cube_l = [(-t, -.25 - t / 2 + .04), (0, -.25 + .06), (0, .62), (-t, .62 - t / 2 - .06)]
cube_r = [(0, -.25 + .06), (t, -.25 - t / 2 + .04), (t, .62 - t / 2 - .06), (0, .62)]
poly(d, cube_l, fill=(70, 52, 22)); poly(d, cube_r, fill=(110, 82, 34)); poly(d, top, fill=(150, 116, 50))
for f in (0.33, 0.66):  # plank lines
    y0 = -.25 + .06 + f * (.62 - (-.25 + .06))
    d.line([P(-t, -.25 - t / 2 + .04 + f * (.62 - t / 2 - .06 - (-.25 - t / 2 + .04))), P(0, y0)], fill=GOLD_LO, width=SS * 3)
    d.line([P(0, y0), P(t, -.25 - t / 2 + .04 + f * (.62 - t / 2 - .06 - (-.25 - t / 2 + .04)))], fill=GOLD_LO, width=SS * 3)
d.line([P(-t * .5, -.25 - t * .75 + .04 + .01), P(t * .5, -.25 - t / 4 + .04 + .02), P(t * .5, .62 - t / 4 - .03)], fill=RED, width=SS * 7)
finish(im, "job-gofer.jpg")

# 2 Prospector: a crystal cluster
im, d = base()
def crystal(cx, cy, h, w, ang, fill):
    pts = [(0, -h), (w, -h + w * 1.2), (w, h * .55), (0, h * .7), (-w, h * .55), (-w, -h + w * 1.2)]
    ca, sa = math.cos(ang), math.sin(ang)
    rp = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]
    poly(d, rp, fill=fill)
    mid = [(cx + 0 * ca - (-h) * sa, cy + 0 * sa + (-h) * ca), (cx + 0 * ca - (h * .7) * sa, cy + 0 * sa + (h * .7) * ca)]
    d.line([P(*mid[0]), P(*mid[1])], fill=GOLD_HI, width=SS * 3)
crystal(-.42, .25, .6, .2, -0.45, (96, 34, 28))
crystal(.42, .25, .6, .2, 0.45, (96, 34, 28))
crystal(0, .05, .95, .26, 0, (150, 48, 36))
d.line([P(-.85, .72), P(.85, .72)], fill=GOLD, width=SS * 6)   # ground line
finish(im, "job-prospector.jpg")

# 3 Peace Enforcement: a shield with a star
im, d = base()
sh = [(0, -.85), (.66, -.62), (.66, .05)] + [(.66 * math.cos(a), .05 + .8 * math.sin(a)) for a in [i * math.pi / 16 for i in range(1, 16)]] + [(-.66, .05), (-.66, -.62)]
poly(d, sh, fill=(96, 34, 28), w=7)
inner = [(x * .78, y * .78 + .02) for x, y in sh]
poly(d, inner, outline=GOLD_LO, w=3)
star = []
for k in range(10):
    a = -math.pi / 2 + k * math.pi / 5
    r = .42 if k % 2 == 0 else .17
    star.append((r * math.cos(a), .02 + r * math.sin(a)))
poly(d, star, fill=GOLD, outline=GOLD_HI, w=3)
finish(im, "job-enforcement.jpg")

# 4 Pirate Prevention: a skull under a targeting reticle
im, d = base()
d.ellipse((*P(-.42, -.62), *P(.42, .2)), fill=(150, 116, 50), outline=GOLD, width=SS * 5)        # cranium
d.rounded_rectangle((*P(-.26, .05), *P(.26, .42)), radius=SS * 10, fill=(150, 116, 50), outline=GOLD, width=SS * 5)  # jaw
d.rectangle((*P(-.23, .02), *P(.23, .12)), fill=(150, 116, 50))
for ex in (-.17, .17):
    d.ellipse((*P(ex - .12, -.3), *P(ex + .12, -.06)), fill=BG)
d.polygon([P(0, -.02), P(-.06, .1), P(.06, .1)], fill=BG)
for tx in (-.12, 0, .12):
    d.line([P(tx, .22), P(tx, .42)], fill=BG, width=SS * 4)
rr = .78
d.ellipse((*P(-rr, -rr - .1), *P(rr, rr - .1)), outline=RED, width=SS * 6)
for (x1, y1, x2, y2) in ((0, -.98, 0, -.62), (0, .42, 0, .78), (-.98, -.1, -.62, -.1), (.62, -.1, .98, -.1)):
    d.line([P(x1, y1), P(x2, y2)], fill=RED, width=SS * 6)
finish(im, "job-pirate-prevention.jpg")

# 5 Blind Application: a sealed envelope with a question mark
im, d = base()
env = [(-.72, -.42), (.72, -.42), (.72, .5), (-.72, .5)]
poly(d, env, fill=(96, 34, 28), w=6)
d.line([P(-.72, -.42), P(0, .12), P(.72, -.42)], fill=GOLD, width=SS * 6, joint="curve")
d.line([P(-.72, .5), P(-.2, .02)], fill=GOLD_LO, width=SS * 4)
d.line([P(.72, .5), P(.2, .02)], fill=GOLD_LO, width=SS * 4)
d.ellipse((*P(-.2, -.06), *P(.2, .34)), fill=RED, outline=GOLD, width=SS * 4)   # wax seal
f = ImageFont.truetype(FONT, int(N * .17))
q = "?"
qw = d.textlength(q, font=f)
d.text((C - qw / 2, P(0, -.02)[1] - N * .015), q, font=f, fill=GOLD_HI)
finish(im, "job-blind-application.jpg")
print("ok")

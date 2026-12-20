#!/usr/bin/env python3
"""Draw the two plates of the cover: paper-cut layers.

art/plate_front.png and art/plate_back.png, 1800 x 2700 px (6 x 9 in at 300 dpi),
flat 2D, no lettering, no watermark.  The type is set over the plates in LaTeX
(source/cover_front.tex and source/cover_back.tex); nothing here draws a glyph.

Front plate: horizontal paper strips (slate-blue, bone, oxblood, ivory) over a
near-black slate ground; a slot cut in the shape of the curve Y^2 = 4x^3 - 4x + 1
(the completed form of 37a1, y^2 + y = x^3 - x) passes through the strips and
shows the ground; five circular holes mark five rational points on the curve; a
faint pin-hole lattice sits on the bone strip; a vertical slot and three square
cuts at the right stand for s = 1 and the order of vanishing; one larger round
hole is left open, empty, where the leading coefficient would sit.

Back plate: six contour bands seen edge-on, each band cut with one more small
window than the one below it; the top band carries one large open oval, empty,
and the band beneath it a row of thin cut slots.
"""
import math
import pathlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
ART = ROOT / "art"
W, H = 1800, 2700
SS = 2  # supersampling for the masks

GROUND = (20, 24, 27)
SLATE = (38, 51, 58)
SLATEBLUE = (61, 90, 105)
OXBLOOD = (110, 31, 38)
BONE = (227, 215, 188)
IVORY = (243, 236, 218)


def hexrgb(c):
    return np.array(c, dtype=np.float32)


def to_pil(mask):
    return Image.fromarray(np.clip(mask * 255.0, 0, 255).astype(np.uint8), mode="L")


def from_pil(img):
    return np.asarray(img, dtype=np.float32) / 255.0


def offset(img, shift):
    dx, dy = shift
    out = Image.new("L", img.size, 0)
    out.paste(img, (dx, dy))
    return out


def blur(mask, radius, shift=(0, 0)):
    img = to_pil(mask)
    if shift != (0, 0):
        img = offset(img, shift)
    return from_pil(img.filter(ImageFilter.GaussianBlur(radius)))


def mask_from(draw_fn):
    """Rasterise a shape at SS x and return a float mask at W x H."""
    img = Image.new("L", (W * SS, H * SS), 0)
    d = ImageDraw.Draw(img)
    draw_fn(d, SS)
    img = img.resize((W, H), Image.LANCZOS)
    return from_pil(img)


def rect(x0, y0, x1, y1, r=0):
    def fn(d, s):
        d.rounded_rectangle([x0 * s, y0 * s, x1 * s, y1 * s], radius=r * s, fill=255)
    return fn


def stroke(points, width):
    def fn(d, s):
        d.line([(x * s, y * s) for x, y in points], fill=255, width=int(width * s),
               joint="curve")
        r = width * s / 2.0
        for (x, y) in points:
            d.ellipse([x * s - r, y * s - r, x * s + r, y * s + r], fill=255)
    return fn


def disc(cx, cy, r):
    def fn(d, s):
        d.ellipse([(cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s], fill=255)
    return fn


def oval(cx, cy, rx, ry):
    def fn(d, s):
        d.ellipse([(cx - rx) * s, (cy - ry) * s, (cx + rx) * s, (cy + ry) * s], fill=255)
    return fn


def multiply(masks):
    out = masks[0]
    for m in masks[1:]:
        out = out * m
    return out


def union(masks):
    out = masks[0]
    for m in masks[1:]:
        out = np.maximum(out, m)
    return out


def composite(img, sheet_mask, cut_mask, colour, grain, shadow=0.34, edge=0.26):
    """Place a paper sheet with cut-outs over img and cast its shadows."""
    visible = sheet_mask * (1.0 - cut_mask)
    cut_in_sheet = cut_mask * sheet_mask
    sh_cut = blur(cut_in_sheet, 6.0, (0, 5))
    img = img * (1.0 - shadow * sh_cut * (1.0 - visible))[..., None]
    sh_edge = blur(sheet_mask, 7.0, (0, 6))
    img = img * (1.0 - edge * sh_edge * (1.0 - sheet_mask))[..., None]
    tex = np.clip(colour[None, None, :] + grain[..., None], 0, 255)
    return img * (1.0 - visible[..., None]) + tex * visible[..., None]


def make_grain(rng, amount=2.6):
    fine = rng.normal(0, amount, (H, W)).astype(np.float32)
    coarse = rng.normal(0, 1.0, (H // 6, W // 6)).astype(np.float32)
    coarse = (coarse - coarse.min()) / (coarse.max() - coarse.min() + 1e-9) * 255.0
    coarse = np.asarray(Image.fromarray(coarse.astype(np.uint8)).resize((W, H), Image.BILINEAR),
                        dtype=np.float32)
    return fine + (coarse - 128.0) / 128.0 * amount * 1.6


def build_front():
    rng = np.random.default_rng(20261220)
    grain = make_grain(rng)
    img = np.ones((H, W, 3), dtype=np.float32) * hexrgb(GROUND)[None, None, :]
    img = img + grain[..., None]

    strips = [
        (rect(0, 760, 1800, 1040), SLATEBLUE, 0.20),
        (rect(0, 1040, 1800, 1480), BONE, 0.30),
        (rect(0, 1480, 1800, 1900), OXBLOOD, 0.30),
        (rect(0, 1900, 1800, 2160), IVORY, 0.30),
    ]

    def px(x):
        return 330.0 + (x + 1.5) / 3.2 * 1140.0

    def py(Y):
        return 1330.0 - Y / 3.0 * 420.0

    def fy(x):
        return 4.0 * x ** 3 - 4.0 * x + 1.0

    roots = np.sort(np.roots([4.0, 0.0, -4.0, 1.0]).real)
    x0, x1, x2 = roots[0], roots[1], roots[2]

    xs = np.linspace(x0, x1, 220)
    top = [(px(x), py(math.sqrt(max(0.0, fy(x))))) for x in xs]
    bot = [(px(x), py(-math.sqrt(max(0.0, fy(x))))) for x in xs[::-1]]
    oval_slot = mask_from(stroke(top + bot, 26))

    xs = np.linspace(x2, 1.52, 200)
    up = [(px(x), py(math.sqrt(max(0.0, fy(x))))) for x in xs]
    dn = [(px(x), py(-math.sqrt(max(0.0, fy(x))))) for x in xs[::-1]]
    branch_slot = mask_from(stroke(up + dn, 26))
    curve_mask = union([oval_slot, branch_slot])

    pts = [(-1.0, 1.0), (-1.0, -1.0), (0.0, 1.0), (0.0, -1.0), (1.0, 1.0)]
    point_mask = union([mask_from(disc(px(x), py(Y), 25)) for x, Y in pts])

    vslot = mask_from(rect(1556, 760, 1574, 2160))
    squares = union([mask_from(rect(1608, 1040, 1688, 1120, 4)),
                     mask_from(rect(1630, 1200, 1690, 1260, 4)),
                     mask_from(rect(1650, 1320, 1690, 1360, 4))])

    def pinholes(d, s):
        dx = 36.0
        dy = dx * math.sqrt(3) / 2.0
        row = 0
        y = 1090.0
        while y < 1460:
            x = 300.0 + (row % 2) * dx / 2.0
            while x < 1500.0:
                d.ellipse([x * s - 3.2 * s, y * s - 3.2 * s, x * s + 3.2 * s, y * s + 3.2 * s],
                          fill=255)
                x += dx
            y += dy
            row += 1
    pin = mask_from(pinholes)

    hole = mask_from(disc(340, 1965, 92))

    global_cut = union([curve_mask, point_mask, vslot, squares, hole])

    for i, (mask_fn, colour, strength) in enumerate(strips):
        sm = mask_from(mask_fn)
        cut = multiply([sm, global_cut])
        if i == 1:
            cut = union([cut, multiply([sm, pin])])
        img = composite(img, sm, cut, hexrgb(colour), grain, edge=strength)

    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")
    ART.mkdir(exist_ok=True)
    out.save(ART / "plate_front.png", optimize=True)
    print("wrote art/plate_front.png")


def build_back():
    rng = np.random.default_rng(20261221)
    grain = make_grain(rng)
    img = np.ones((H, W, 3), dtype=np.float32) * hexrgb(GROUND)[None, None, :]
    img = img + grain[..., None]

    # six bands, top to bottom; y of the top edge of each band
    ys = [800.0, 1140.0, 1420.0, 1660.0, 1860.0, 2030.0, 2160.0]
    colours = [IVORY, BONE, OXBLOOD, SLATEBLUE, BONE, OXBLOOD]

    def edge_mask(k, phase):
        y0 = ys[k]

        def fn(d, s):
            pts = [(0, 2160.0)]
            for x in range(0, W + 1, 12):
                y = y0 + 8.5 * math.sin(2 * math.pi * (1.35 + 0.22 * k) * x / W + phase)
                pts.append((x, y))
            pts.append((W, 2160.0))
            d.polygon([(x * s, y * s) for x, y in pts], fill=255)
        return mask_from(fn)

    edges = [edge_mask(k, 0.6 + 0.5 * k) for k in range(len(ys))]

    # band region (between its top edge and the next edge below)
    def region(k):
        if k + 1 < len(ys):
            return np.clip(edges[k] - edges[k + 1], 0, 1)
        return edges[k]

    # cuts: band k (top = 0) gets 6 - k small windows at the right
    band_cuts = []
    for k in range(6):
        cuts = []
        for j in range(6 - k):
            x0 = 1180 + j * 62
            y0 = ys[k] + 44
            cuts.append(mask_from(rect(x0, y0, x0 + 44, y0 + 44, 5)))
        if cuts:
            band_cuts.append(multiply([region(k), union(cuts)]))
        else:
            band_cuts.append(np.zeros((H, W), dtype=np.float32))

    # top band: the large open oval, empty
    band_cuts[0] = union([band_cuts[0], multiply([region(0), mask_from(oval(900, 985, 190, 110))])])
    # band beneath: a row of thin slots cut into the paper
    slots = union([mask_from(rect(724 + i * 62, 1198, 724 + i * 62 + 15, 1318, 3))
                   for i in range(6)])
    band_cuts[1] = union([band_cuts[1], multiply([region(1), slots])])

    # paint from the bottom band up
    for k in range(5, -1, -1):
        img = composite(img, region(k), band_cuts[k], hexrgb(colours[k]), grain, edge=0.30)

    out = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), mode="RGB")
    ART.mkdir(exist_ok=True)
    out.save(ART / "plate_back.png", optimize=True)
    print("wrote art/plate_back.png")


if __name__ == "__main__":
    import sys
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "front"):
        build_front()
    if which in ("all", "back"):
        build_back()

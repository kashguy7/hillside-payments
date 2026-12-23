"""Draw the Hillside Pay wordmark as SVG paths from Overpass SemiBold.

Geometry is taken from Faraz's print file HillsidePay-BusinessCard-Print.pdf
(page 2: the sign box). Glyph x positions are the card's own, in points,
with "Hillside" at 12.5 pt and "Pay" at 7 pt (0.56 of Hillside), raised
3.85 pt. Re-run only if the wordmark changes:

    pip install fonttools
    fonttools varLib.instancer "Overpass[wght].ttf" wght=600 -o ovp-600.ttf
    python3 make_wordmark.py ovp-600.ttf > wordmark-paths.json
"""
import json, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

font = TTFont(sys.argv[1])
gs = font.getGlyphSet()
cmap = font.getBestCmap()
upem = font["head"].unitsPerEm

# card coordinates (PDF points, y up). Box: x 23.4..93.291, y 119.575..138.6
BOX = (23.4, 119.575, 93.291, 138.6)
HILL = list(zip("Hillside", [28.05, 37.4125, 41.2625, 45.2125, 49.1625, 55.65625, 59.50625, 67.09375]))
PAY = list(zip("Pay", [75.284, 79.827, 83.8625]))
S = 8.0  # output units per point: Hillside cap ~ 100 units tall-ish

def glyph_path(ch, x, base, size):
    pen = SVGPathPen(gs, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    k = size / upem * S
    # PDF y-up -> SVG y-down: y_svg = (BOX top - y_pdf) * S
    t = TransformPen(pen, (k, 0, 0, -k, (x - BOX[0]) * S, (BOX[3] - base) * S))
    gs[font.getBestCmap()[ord(ch)]].draw(t)
    adv = gs[cmap[ord(ch)]].width * size / upem
    return pen.getCommands(), x + adv

hill = []
for ch, x in HILL:
    d, _ = glyph_path(ch, x, 124.575, 12.5); hill.append(d)
pay = []
end = 0
for ch, x in PAY:
    d, end = glyph_path(ch, x, 128.425, 7.0); pay.append(d)

w = (BOX[2] - BOX[0]) * S
h = (BOX[3] - BOX[1]) * S
print(json.dumps({
    "width": round(w, 2), "height": round(h, 2),
    "radius": round(1.712 * S, 2),
    "pay_end_pt": round(end, 3),
    "hillside": " ".join(hill), "pay": " ".join(pay),
}))

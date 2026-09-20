"""Draw the home-screen icons.

Two cards mid-deal: one still face down with the table's diagonal weave, one
turned over. That pairing is the whole game, and it survives being shrunk to a
home-screen tile better than any single symbol would.

    python tools/make_icons.py
"""
import os
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GROUND = (12, 17, 15)
BACK = (45, 85, 70)
BACK_2 = (36, 70, 58)
FACE = (233, 238, 233)
MARK = (217, 139, 74)


def cards(size, rounded, inset=0.15):
    scale = 4
    s = size * scale
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    if rounded:
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.215), fill=GROUND)
    else:
        d.rectangle([0, 0, s - 1, s - 1], fill=GROUND)

    pad = s * inset
    w = (s - pad * 2)
    cw, ch = w * 0.46, w * 0.62
    r = int(cw * 0.17)
    top = (s - ch) / 2

    # face-down card, sitting back and left. The weave is drawn on its own
    # layer and pasted through a rounded mask, or the strokes run off the card.
    bx = pad
    cwi, chi = int(cw) + 1, int(ch) + 1
    tile = Image.new("RGBA", (cwi, chi), BACK + (255,))
    td = ImageDraw.Draw(tile)
    step = max(2, int(s * 0.022))
    for off in range(-chi, cwi + 1, step * 2):
        td.line([(off, chi), (off + chi, 0)], fill=BACK_2, width=step)
    mask = Image.new("L", (cwi, chi), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, cwi - 1, chi - 1], radius=r, fill=255)
    img.paste(tile, (int(bx), int(top)), mask)

    # turned-over card, overlapping to the right
    fx = pad + w - cw
    d.rounded_rectangle([fx, top, fx + cw, top + ch], radius=r, fill=GROUND)
    pad2 = max(2, int(s * 0.014))
    d.rounded_rectangle([fx + pad2, top + pad2, fx + cw - pad2, top + ch - pad2], radius=r, fill=FACE)

    # a plain mark on the face: a filled circle, legible at any size
    cr = cw * 0.24
    cx, cy = fx + cw / 2, top + ch / 2
    d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=MARK)

    return img.resize((size, size), Image.LANCZOS)


def out(img, name):
    img.save(os.path.join(HERE, name))
    print("wrote", name)


if __name__ == "__main__":
    # iOS masks apple-touch-icon itself, so hand it a full square
    out(cards(180, rounded=False), "icon-180.png")
    out(cards(192, rounded=True), "icon-192.png")
    out(cards(512, rounded=True), "icon-512.png")
    # maskable: keep everything inside the middle 80%
    out(cards(512, rounded=False, inset=0.24), "icon-maskable-512.png")
    out(cards(32, rounded=True, inset=0.10), "favicon-32.png")

#!/usr/bin/env python3
"""Normalise a Vero plugin's two logos to the standard (STANDARD.md, section 5).

    scripts/logos.py <assets dir>          rewrites <assets dir>/horizontal-logo.png and logo.png in place

The drafts can be any size: the icon and the text are measured, scaled to the standard
heights and centred on the standard canvas over the standard background. Nothing is
redrawn. Needs Pillow (`pip install pillow`).
"""
import sys
from PIL import Image
BG = (3, 4, 9)
FLAT = 26            # pixels darker than this are the logo's own background: flattened to BG
DETECT = 40          # pixels brighter than this count as content when measuring

def load(path):
    im = Image.open(path).convert('RGB'); px = im.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            if max(px[x, y]) < FLAT: px[x, y] = BG
    return im
def is_bg(p): return max(p) < DETECT
def bbox(im, box=None):
    px = im.load(); w, h = im.size; x0, y0, x1, y1 = box or (0, 0, w, h)
    xs = [x for x in range(x0, x1) if any(not is_bg(px[x, y]) for y in range(y0, y1))]
    ys = [y for y in range(y0, y1) if any(not is_bg(px[x, y]) for x in range(x0, x1))]
    return (min(xs), min(ys), max(xs) + 1, max(ys) + 1)
def runs(flags, offset):
    out = []; s = None
    for i, f in enumerate(list(flags) + [False]):
        if f and s is None: s = i
        if not f and s is not None: out.append((offset + s, offset + i)); s = None
    return out
def col_runs(im, box):
    px = im.load(); x0, y0, x1, y1 = box
    return runs([any(not is_bg(px[x, y]) for y in range(y0, y1)) for x in range(x0, x1)], x0)
def row_runs(im, box):
    px = im.load(); x0, y0, x1, y1 = box
    return [r for r in runs([any(not is_bg(px[x, y]) for x in range(x0, x1)) for y in range(y0, y1)], y0) if r[1] - r[0] > 8]
def scaled(part, height):
    s = height / part.size[1]
    return part.resize((max(1, round(part.size[0] * s)), height), Image.LANCZOS)

# The first glyph of a row of text (the `V` of the wordmark, the slogan's capital): its box.
# Heights are taken from it, so a descender (the p of VeroCopiato) changes no size.
def first_glyph(im, box):
    run = col_runs(im, box)[0]
    return bbox(im, (run[0], box[1], run[1], box[3]))
# A row of text cut out and scaled so that its first glyph is `cap` tall; with it, how far
# that glyph's top sits below the cut's top, to stand every logo on the same lines.
def text_row(im, box, cap):
    row = bbox(im, box); g = first_glyph(im, row)
    s = cap / (g[3] - g[1])
    part = im.crop(row)
    return part.resize((max(1, round(part.size[0] * s)), max(1, round(part.size[1] * s))), Image.LANCZOS), round((g[1] - row[1]) * s)
def shrunk(parts, s):
    return [p.resize((max(1, round(p.size[0] * s)), max(1, round(p.size[1] * s))), Image.LANCZOS) for p in parts]

# --- horizontal: 1024x368, icon 232 tall, the wordmark's V 88 tall from y 104, the slogan's
# capital 40 tall from y 224, both starting at one left edge, icon-text gap 52, the whole
# centred; a logo wider than the canvas less a 40 margin each side is made smaller as one
W, H, ICON_H, WORD_H, GAP, SLOGAN_H, SLOGAN_GAP, MARGIN = 1024, 368, 232, 88, 52, 40, 32, 40
def horizontal(path):
    im = load(path)
    bb = bbox(im); cr = col_runs(im, bb)
    gaps = [(cr[i + 1][0] - cr[i][1], i) for i in range(len(cr) - 1)]; _, i = max(gaps)
    icon_box = bbox(im, (bb[0], bb[1], cr[i][1], bb[3])); text_box = bbox(im, (cr[i + 1][0], bb[1], bb[2], bb[3]))
    rows = row_runs(im, text_box)
    icon = scaled(im.crop(icon_box), ICON_H)
    word, word_top = text_row(im, (text_box[0], rows[0][0], text_box[2], rows[0][1]), WORD_H)
    parts = [icon, word]; tops = [0, word_top]
    if len(rows) > 1:
        slogan, slogan_top = text_row(im, (text_box[0], rows[1][0], text_box[2], rows[-1][1]), SLOGAN_H)
        parts.append(slogan); tops.append(slogan_top)
    total = icon.size[0] + GAP + max(p.size[0] for p in parts[1:])
    s = min(1, (W - 2 * MARGIN) / total)
    if s < 1:
        parts = shrunk(parts, s); tops = [round(v * s) for v in tops]
    icon = parts[0]; gap = round(GAP * s)
    total = icon.size[0] + gap + max(p.size[0] for p in parts[1:])
    lines_h = (WORD_H + (SLOGAN_GAP + SLOGAN_H if len(parts) > 2 else 0)) * s
    out = Image.new('RGB', (W, H), BG)
    x = (W - total) // 2; y = round((H - lines_h) / 2)
    out.paste(icon, (x, (H - icon.size[1]) // 2))
    out.paste(parts[1], (x + icon.size[0] + gap, y - tops[1]))
    if len(parts) > 2:
        out.paste(parts[2], (x + icon.size[0] + gap, y + round((WORD_H + SLOGAN_GAP) * s) - tops[2]))
    out.save(path, optimize=True)
    print('horizontal-logo.png: icon', icon.size, 'wordmark', parts[1].size, 'scale', round(s, 3), 'side margin', x)

# --- square: 1024x1024, icon 352 tall, the wordmark's V 84 tall, gap 40, block centred; a
# wordmark wider than the canvas less an 80 margin each side makes the logo smaller as one
SQ, SICON_H, SWORD_H, SGAP, SMARGIN = 1024, 352, 84, 40, 80
def square(path):
    im = load(path)
    bb = bbox(im); rr = row_runs(im, bb)
    icon = scaled(im.crop(bbox(im, (bb[0], rr[0][0], bb[2], rr[0][1]))), SICON_H)
    word, word_top = text_row(im, (bb[0], rr[1][0], bb[2], rr[-1][1]), SWORD_H)
    s = min(1, (SQ - 2 * SMARGIN) / max(icon.size[0], word.size[0]))
    if s < 1:
        icon, word = shrunk([icon, word], s); word_top = round(word_top * s)
    gap = round(SGAP * s)
    out = Image.new('RGB', (SQ, SQ), BG)
    y = round((SQ - (icon.size[1] + gap + SWORD_H * s)) / 2)
    out.paste(icon, ((SQ - icon.size[0]) // 2, y))
    out.paste(word, ((SQ - word.size[0]) // 2, y + icon.size[1] + gap - word_top))
    out.save(path, optimize=True)
    print('logo.png: icon', icon.size, 'wordmark', word.size, 'scale', round(s, 3))

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    import os
    d = sys.argv[1]
    horizontal(os.path.join(d, 'horizontal-logo.png'))
    square(os.path.join(d, 'logo.png'))

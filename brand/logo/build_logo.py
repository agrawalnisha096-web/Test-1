#!/usr/bin/env python3
"""Build Mosta Group AI logo SVGs (option E, two-strand M) with the wordmark as outlines.
Usage: python3 build_logo.py <dir with montserrat-latin-{400,600,700}-normal.woff2> <out dir>
"""
import sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTDIR, OUT = sys.argv[1], sys.argv[2]
NAVY, BLUE, CYAN, WHITE = '#16264D', '#2F5BFF', '#19C8E8', '#FFFFFF'
AI_LIGHT, AI_DARK = '#2F5BFF', '#6F95FF'  # 'AI' on light and on dark backgrounds
fonts = {w: TTFont(os.path.join(FONTDIR, f'montserrat-latin-{w}-normal.woff2')) for w in (400, 600, 700)}

def text_path(txt, weight, size, x0, baseline, tracking=0.0):
    f = fonts[weight]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f['head'].unitsPerEm
    s = size / upm; x = x0; d = []
    for ch in txt:
        g = cmap.get(ord(ch))
        if g is None:
            continue
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, baseline)))
        d.append(pen.getCommands())
        x += gs[g].width * s + tracking * size
    return ' '.join(d), x - tracking * size

def cap(weight):
    f = fonts[weight]; return f['OS/2'].sCapHeight / f['head'].unitsPerEm

def mark(x, y, h, left, right, grad_id=None, right_opacity=0.92):
    s = h / 48.0  # mark drawn in a 48-unit box (8..56)
    tf = f'translate({x - 8 * s:.2f} {y - 8 * s:.2f}) scale({s:.4f})'
    r = f'url(#{grad_id})' if grad_id else right
    return (f'<g transform="{tf}"><path d="M8 56V8h12l18 26-6 9-12-17v30Z" fill="{left}"/>'
            f'<path d="M56 56V8H44L26 34l6 9 12-17v30Z" fill="{r}" opacity="{right_opacity}"/></g>')

def grad(gid):
    return (f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="64" x2="64" y2="0">'
            f'<stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>')

def svg(w, h, body, defs='', title='Mosta Group AI'):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">'
            f'<title>{title}</title><defs>{defs}</defs>{body}</svg>\n')

# grad in mark space: gradient coordinates are applied inside the mark's transform (0..64 units)
def mark_g(x, y, h, left, right=None, gradient=True, right_opacity=0.92):
    s = h / 48.0
    tf = f'translate({x - 8 * s:.2f} {y - 8 * s:.2f}) scale({s:.4f})'
    fill_r = 'url(#g)' if gradient else right
    return (f'<g transform="{tf}"><path d="M8 56V8h12l18 26-6 9-12-17v30Z" fill="{left}"/>'
            f'<path d="M56 56V8H44L26 34l6 9 12-17v30Z" fill="{fill_r}" opacity="{right_opacity}"/></g>')

def write(name, content):
    open(os.path.join(OUT, name), 'w').write(content)

os.makedirs(OUT, exist_ok=True)
G = grad('g')

# ---- marks (64 x 64 artboard, mark 48 high with 8 padding)
for name, left, right, gradient, op in [
    ('mosta-mark.svg', NAVY, None, True, 0.92),
    ('mosta-mark-on-dark.svg', WHITE, None, True, 0.95),
    ('mosta-mark-mono-navy.svg', NAVY, NAVY, False, 0.6),
    ('mosta-mark-mono-white.svg', WHITE, WHITE, False, 0.6)]:
    write(name, svg(64, 64, mark_g(8, 8, 48, left, right, gradient, op), G if gradient else ''))

# ---- horizontal lockup
def horizontal(text_col, left, right=None, gradient=True, op=0.92, bg=None, ai_col=None):
    H = 64; size = H * 0.62 / cap(700); base = H  # baseline aligned to mark bottom
    x0 = H + 18
    d1, x1 = text_path('Mosta', 700, size, x0, base, -0.015)
    d2, x2 = text_path('Group', 400, size, x1 + size * 0.02, base, -0.015)
    d3, x3 = text_path('AI', 700, size, x2 + size * 0.26, base, -0.015)
    W = x3 + 4
    bgr = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ''
    body = bgr + mark_g(0, 0, H, left, right, gradient, op) + f'<path d="{d1}" fill="{text_col}"/><path d="{d2}" fill="{text_col}"/><path d="{d3}" fill="{ai_col or text_col}"/>'
    return svg(W, H + 4, body, G if gradient else '')
write('mosta-logo-horizontal.svg', horizontal(NAVY, NAVY, ai_col=AI_LIGHT))
write('mosta-logo-horizontal-on-dark.svg', horizontal(WHITE, WHITE, op=0.95, ai_col=AI_DARK))
write('mosta-logo-horizontal-mono-navy.svg', horizontal(NAVY, NAVY, NAVY, False, 0.6))
write('mosta-logo-horizontal-mono-white.svg', horizontal(WHITE, WHITE, WHITE, False, 0.6))

# ---- stacked lockup with tagline
def stacked(text_col, left, right=None, gradient=True, op=0.92, ai_col=None):
    size = 56; capw = cap(700) * size
    d1, x1 = text_path('Mosta', 700, size, 0, 0, -0.015)
    d2, x2 = text_path('Group', 400, size, x1 + size * 0.02, 0, -0.015)
    d3, x3 = text_path('AI', 700, size, x2 + size * 0.26, 0, -0.015)
    wordw = x3
    tsize = 15; tag = 'AI & AUTOMATION CONSULTING'
    dt, xt = text_path(tag, 600, tsize, 0, 0, 0.2)
    rule = 34; gap = 14
    tagw = xt + 2 * (rule + gap)
    W = max(wordw, tagw) + 8; mk = 76
    cx = W / 2
    y_mark = 0; y_word = mk + 22 + capw; y_tag = y_word + 30 + cap(600) * tsize
    H = y_tag + 6
    body = mark_g(cx - mk / 2, y_mark, mk, left, right, gradient, op)
    body += f'<g transform="translate({cx - wordw / 2:.2f} {y_word:.2f})"><path d="{d1}" fill="{text_col}"/><path d="{d2}" fill="{text_col}"/><path d="{d3}" fill="{ai_col or text_col}"/></g>'
    tx = cx - xt / 2; ry = y_tag - cap(600) * tsize / 2
    body += f'<g transform="translate({tx:.2f} {y_tag:.2f})"><path d="{dt}" fill="{text_col}"/></g>'
    body += f'<rect x="{tx - gap - rule:.2f}" y="{ry - 0.75:.2f}" width="{rule}" height="1.5" fill="{text_col}"/><rect x="{tx + xt + gap:.2f}" y="{ry - 0.75:.2f}" width="{rule}" height="1.5" fill="{text_col}"/>'
    return svg(W, H, body, G if gradient else '')
write('mosta-logo-stacked.svg', stacked(NAVY, NAVY, ai_col=AI_LIGHT))
write('mosta-logo-stacked-on-dark.svg', stacked(WHITE, WHITE, op=0.95, ai_col=AI_DARK))
write('mosta-logo-stacked-mono-navy.svg', stacked(NAVY, NAVY, NAVY, False, 0.6))

# ---- app icon / avatar sources (square, navy background)
write('mosta-icon-navy.svg', svg(512, 512, f'<rect width="512" height="512" fill="{NAVY}"/>' + mark_g(136, 136, 240, WHITE, None, True, 0.95), G))
write('mosta-icon-white.svg', svg(512, 512, f'<rect width="512" height="512" fill="{WHITE}"/>' + mark_g(136, 136, 240, NAVY, None, True, 0.92), G))
print('done')

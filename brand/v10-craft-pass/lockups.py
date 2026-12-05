"""Lockups: THE + HARLEM + DANCER'S WAREHOUSE for every live design. Primary (stacked), horizontal, icon."""
import sys, re
sys.path[:0] = ['/home/claude/brand/work', '/home/claude/brand/v2']
from textpath import text_path, cap_height
from marks import A, B, f
R = '/home/claude/brand/rt/svg/'
INK = {'A': A['ink'], 'B': B['ink']}
BG = {'A': A['paper'], 'B': '#FFFFFF'}
def load(name):
    s = open(R + name + '.svg').read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    inner = s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    return inner, vb
def uniq(inner, tag):            # keep ids unique when one wordmark is used twice on a page
    ids = set(re.findall(r'id="([^"]+)"', inner))
    for i in sorted(ids, key=len, reverse=True):
        inner = inner.replace(f'id="{i}"', f'id="{i}_{tag}"').replace(f'url(#{i})', f'url(#{i}_{tag})')
    return inner
def text_fit(t, fn, cap, x, base, width, color):
    size = cap / (cap_height(fn, 1000) / 1000)
    _, w0 = text_path(t, fn, size, 0, 0, 0)
    tr = (width - w0) * 1000 / ((len(t) - 1) * size)
    d, w = text_path(t, fn, size, x, base, tr)
    return f'<path d="{d}" fill="{color}"/>', w
def text_at(t, fn, cap, x, base, color, tr=120):
    size = cap / (cap_height(fn, 1000) / 1000)
    d, w = text_path(t, fn, size, x, base, tr)
    return f'<path d="{d}" fill="{color}"/>', w
def place(inner, vb, x, y, h, tag):
    """place a viewBox'd drawing with its box height = h at (x, y top). returns (svg, placed width)"""
    k = h / vb[3]
    return f'<g transform="translate({f(x - vb[0]*k)} {f(y - vb[1]*k)}) scale({k:.5f})">{uniq(inner, tag)}</g>', vb[2] * k
def svg(body, W, H, bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {f(H)}"><rect width="{f(W)}" height="{f(H)}" fill="{bg}"/>{body}</svg>'

# ---- wordmark designs: the wordmark itself is HARLEM; THE sits above the H, DANCER'S WAREHOUSE below, justified.
def stacked_wm(wm, look, fn, tag, pad=24, ink=None):
    inner, vb = load(f'{wm}-{look}')
    ink = ink or INK[look]; m = 4                         # wordmark viewBox pad
    th_cap, d_cap = 11, 15
    top = pad
    the, _ = text_at('THE', fn, th_cap, pad + m * 1.0, top + th_cap, ink, 160)
    wy = top + th_cap + 6 - 10                     # wordmark box top (caps start 10 units into the box)
    g, W = place(inner, vb, pad, wy, 100, tag)
    ink_w = vb[2] - 2 * m
    base = wy + 90 + 16 + d_cap
    desc, _ = text_fit('DANCER’S WAREHOUSE', fn, d_cap, pad + m, base, ink_w, ink)
    return svg(the + g + desc, W + 2 * pad, base + pad, BG[look])
def horizontal_wm(wm, look, fn, tag, pad=24, ink=None):
    inner, vb = load(f'{wm}-{look}')
    ink = ink or INK[look]; m = 4
    th_cap = 11
    the, _ = text_at('THE', fn, th_cap, pad + m, pad + th_cap, ink, 160)
    wy = pad + th_cap + 6 - 10
    g, W = place(inner, vb, pad, wy, 100, tag)
    x2 = pad + W + 10
    l1, w1 = text_at('DANCER’S', fn, 32, x2, wy + 10 + 32, ink, 60)
    l2, w2 = text_at('WAREHOUSE', fn, 32, x2, wy + 90, ink, 60)
    wmax = max(w1, w2)                 # same size, same spacing, left-aligned: no forced justification
    return svg(the + g + l1 + l2, x2 + wmax + pad, wy + 90 + 8 + pad, BG[look])

# ---- icon designs: icon, then the plain HARLEM wordmark lockup
def stacked_icon(icon, look, fn, tag, pad=24):
    ii, ivb = load(icon)
    ink = INK[look]
    inner, vb = load(f'plain-{look}')
    W = vb[2]
    ic, iw = place(ii, ivb, pad + (W - 150) / 2, pad, 150, tag + 'i')
    the, _ = text_at('THE', fn, 11, pad + 4, pad + 150 + 18 + 11, ink, 160)
    wy = pad + 150 + 18 + 11 + 6 - 10
    g, _ = place(inner, vb, pad, wy, 100, tag)
    base = wy + 90 + 14 + 15
    desc, _ = text_fit('DANCER’S WAREHOUSE', fn, 15, pad + 4, base, W - 8, ink)
    return svg(ic + the + g + desc, W + 2 * pad, base + pad, BG[look])
def horizontal_icon(icon, look, fn, tag, pad=24):
    ii, ivb = load(icon)
    ink = INK[look]
    inner, vb = load(f'plain-{look}')
    H = 11 + 6 + 80 + 14 + 15                      # THE + caps + gap + descriptor
    ic, iw = place(ii, ivb, pad, pad - 6, H + 12, tag + 'i')
    x = pad + iw + 14
    the, _ = text_at('THE', fn, 11, x + 4, pad + 11, ink, 160)
    wy = pad + 11 + 6 - 10
    g, W = place(inner, vb, x, wy, 100, tag)
    desc, _ = text_fit('DANCER’S WAREHOUSE', fn, 15, x + 4, wy + 90 + 14 + 15, vb[2] - 8, ink)
    return svg(ic + the + g + desc, x + W + pad, pad + H + pad, BG[look])
def icon_tile(icon, look, tag):
    ii, ivb = load(icon)
    g, _ = place(ii, ivb, 0, 0, 100, tag)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{g}</svg>'

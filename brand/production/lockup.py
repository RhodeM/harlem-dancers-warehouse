"""Production lockups for the top 5: primary (stacked), horizontal, reversed, icon, favicon, one-colour.
Transparent backgrounds; text set as outlines (no font dependency)."""
import sys, os, re, json, subprocess
sys.path[:0] = ['/home/claude/brand/work', '/home/claude/brand/v2']
from textpath import text_path, cap_height
sys.path.insert(0, '/home/claude/brand/prod')
from build import PAL, SRC, OUT, WOOD

def f(v): return f'{v:.2f}'.rstrip('0').rstrip('.')
def load(name):
    s = open(SRC + name + '.svg').read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    return s.split('>', 1)[1].rsplit('</svg>', 1)[0], vb
def uniq(inner, tag):
    for i in sorted(set(re.findall(r'id="([^"]+)"', inner)), key=len, reverse=True):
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
    k = h / vb[3]
    return f'<g transform="translate({f(x - vb[0] * k)} {f(y - vb[1] * k)}) scale({k:.5f})">{uniq(inner, tag)}</g>', vb[2] * k
def svg(body, W, H, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {f(H)}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{body}</svg>')
TITLE = 'The Harlem Dancer’s Warehouse'
FIG = 'Figtree-700'

def the_over_h(wm, vb, fn, left, ink, base):
    """THE centred over the H (Rhoden, Dec 5): over the gate H (0-64) or between the Stencil's barre posts (0-100)."""
    hc = 50 if wm.startswith('stencil') else 32
    _, w = text_at('THE', fn, 11, 0, 0, ink, 160)
    return text_at('THE', fn, 11, left + (hc - vb[0]) * 100 / vb[3] - w / 2, base, ink, 160)

def stacked_wm(wm, fn, ink, tag, pad=24):
    inner, vb = load(wm); m = 4
    the, _ = the_over_h(wm, vb, fn, pad, ink, pad + 11)
    wy = pad + 11 + 6 - 10
    g, W = place(inner, vb, pad, wy, 100, tag)
    base = wy + 90 + 16 + 15
    desc, _ = text_fit('DANCER’S WAREHOUSE', fn, 15, pad + m, base, vb[2] - 2 * m, ink)
    return svg(the + g + desc, W + 2 * pad, base + pad, TITLE)
def horizontal_wm(wm, fn, ink, tag, pad=24):
    inner, vb = load(wm); m = 4
    the, _ = the_over_h(wm, vb, fn, pad, ink, pad + 11)
    wy = pad + 11 + 6 - 10
    g, W = place(inner, vb, pad, wy, 100, tag)
    x2 = pad + W + 10
    l1, w1 = text_at('DANCER’S', fn, 32, x2, wy + 10 + 32, ink, 60)
    l2, w2 = text_at('WAREHOUSE', fn, 32, x2, wy + 90, ink, 60)
    return svg(the + g + l1 + l2, x2 + max(w1, w2) + pad, wy + 90 + 8 + pad, TITLE)
def stacked_icon(icon, plain, fn, ink, tag, pad=24):
    ii, ivb = load(icon); inner, vb = load(plain)
    W = vb[2]
    ic, _ = place(ii, ivb, pad + (W - 150) / 2, pad, 150, tag + 'i')
    the, _ = the_over_h(plain, vb, fn, pad, ink, pad + 150 + 18 + 11)
    wy = pad + 150 + 18 + 11 + 6 - 10
    g, _ = place(inner, vb, pad, wy, 100, tag)
    base = wy + 90 + 14 + 15
    desc, _ = text_fit('DANCER’S WAREHOUSE', fn, 15, pad + 4, base, W - 8, ink)
    return svg(ic + the + g + desc, W + 2 * pad, base + pad, TITLE)
def horizontal_icon(icon, plain, fn, ink, tag, pad=24):
    ii, ivb = load(icon); inner, vb = load(plain)
    H = 11 + 6 + 80 + 14 + 15
    ic, iw = place(ii, ivb, pad, pad - 6, H + 12, tag + 'i')
    x = pad + iw + 14
    the, _ = the_over_h(plain, vb, fn, x, ink, pad + 11)
    wy = pad + 11 + 6 - 10
    g, W = place(inner, vb, x, wy, 100, tag)
    desc, _ = text_fit('DANCER’S WAREHOUSE', fn, 15, x + 4, wy + 90 + 14 + 15, vb[2] - 8, ink)
    return svg(ic + the + g + desc, x + W + pad, pad + H + pad, TITLE)

DESIGNS = [  # key, name, kind, wordmark/icon base, social-icon base, fonts
    ('spotlight', 'The Spotlight Stage', 'wm', 'spotlight', 'spotlight-icon', {'A': FIG, 'B': FIG}),
    ('stencil', 'The Stencil', 'wm', 'stencil', 'stencil-icon', {'A': 'BigShouldersDisplay-900', 'B': 'BricolageGrotesque-800'}),
    ('barre', 'Barre H', 'ic', 'barre', 'barre-icon', {'A': FIG, 'B': FIG}),
    ('gatea', 'The Gate A', 'wm', 'gatea', 'gatea-icon', {'A': FIG, 'B': FIG}),
    ('gatesup', 'Gates Up with Ms. Faye', 'ic', 'gatesup', 'gatesup-icon', {'A': FIG, 'B': FIG}),
    ('wooda', 'The Wood A', 'wm', 'wooda', 'wooda-icon', {'A': FIG, 'B': FIG}),
]

def one_colour(s, L, key):
    """ink on paper: light, beam and spill drop to paper; the bar, rail and figure go to ink.
    The stencil keeps its cut-out (paper), so she never disappears into the A."""
    p = PAL[L]
    m = {p['fig']: p['ink'], p['light']: p['paper'], p['spill']: p['paper'], p['slat']: p['paper'], WOOD: p['ink']}
    if p['bar'] != WOOD:
        m[p['bar']] = p['paper'] if key == 'stencil' else p['ink']
    if key == 'wooda':     # the wood A becomes an ink outline so she stays an ink figure
        s = s.replace('fill="%s"' % WOOD, 'fill="%s" stroke="%s" stroke-width="7" stroke-linejoin="round"' % (p['paper'], p['ink']))  # weight near the stems (safety read: hairline read as a box)
    if key == 'stencil':   # the wood A becomes an ink outline so she stays an ink figure, never a cut-out
        s = re.sub(r'<path d="(M[0-9.]+ 14 L[0-9.]+ 14 L[0-9.]+ 84 L[0-9.]+ 84 Z)" fill="%s"/>' % WOOD,
                   r'<path d="\1" fill="%s" stroke="%s" stroke-width="5" stroke-linejoin="round"/>' % (p['paper'], p['ink']), s)
    for a, b in m.items(): s = re.sub(re.escape(a), b, s, flags=re.I)
    s = re.sub(r'url\(#[^)]*s\)', p['paper'], s)  # flat the spill gradient
    return s

DIST = OUT + '/dist/'
MAN = {}
for key, name, kind, base, icon, fonts in DESIGNS:
    for L in 'AB':
        p = PAL[L]; fn = fonts[L]; d = DIST + f'{key}/{L}/'; os.makedirs(d, exist_ok=True); t = f'{key}{L}'
        if kind == 'wm':
            files = {
                'primary': stacked_wm(f'{base}-{L}', fn, p['ink'], t + 'p'),
                'primary-reversed': stacked_wm(f'{base}-rev-{L}', fn, p['paper'], t + 'pr'),
                'horizontal': horizontal_wm(f'{base}-{L}', fn, p['ink'], t + 'h'),
                'horizontal-reversed': horizontal_wm(f'{base}-rev-{L}', fn, p['paper'], t + 'hr'),
                'wordmark': open(SRC + f'{base}-{L}.svg').read(),
            }
        else:
            files = {
                'primary': stacked_icon(f'{base}-{L}', f'plain-{L}', fn, p['ink'], t + 'p'),
                'primary-reversed': stacked_icon(f'{base}-rev-{L}', f'plain-rev-{L}', fn, p['paper'], t + 'pr'),
                'horizontal': horizontal_icon(f'{base}-{L}', f'plain-{L}', fn, p['ink'], t + 'h'),
                'horizontal-reversed': horizontal_icon(f'{base}-rev-{L}', f'plain-rev-{L}', fn, p['paper'], t + 'hr'),
                'wordmark': open(SRC + f'{base}-{L}.svg').read(),
                # header logo for symbol designs: the name alone. A letter-shaped symbol beside HARLEM reads as part of
                # the word ("H HARLEM"), so the symbol lives in the stacked logo, footer, icon and favicon instead.
                'header': horizontal_wm(f'plain-{L}', fn, p['ink'], t + 'n'),
                'header-reversed': horizontal_wm(f'plain-rev-{L}', fn, p['paper'], t + 'nr'),
            }
        files['icon'] = open(SRC + f'{icon}-{L}.svg').read()
        files['one-colour'] = one_colour(files['primary'], L, key)
        for k2, v in files.items():
            open(d + f'hdw-{key}-{L.lower()}-{k2}.svg', 'w').write(v)
        MAN[f'{key}-{L}'] = dict(name=name, look=L, files=sorted(os.listdir(d)))
json.dump(MAN, open(OUT + '/manifest.json', 'w'), indent=1)
print('ok', len(MAN))

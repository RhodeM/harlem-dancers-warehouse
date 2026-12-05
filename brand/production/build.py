"""Production build of the top 5 logos for Look A and Look B.

Look B palette (Dec 5 decision): ink + stage light. Yellow is only ever light. The barre is wood in every look.
Every mark is drawn with a dedicated figure hex (visually identical to the ink) so reversed versions can swap
ink <-> paper without losing Ms. Faye inside the light.
"""
import sys, os, re, json, importlib.util
sys.path[:0] = ['/home/claude/brand/v11', '/home/claude/brand/v10', '/home/claude/brand/v8', '/home/claude/brand/v5']
import marks10
import marks8
from marks4 import barre

OUT = '/home/claude/brand/prod'
SRC = OUT + '/src/'
os.makedirs(SRC, exist_ok=True)
WOOD = '#B9874E'
PAL = {
    'A': dict(ink='#141414', fig='#141415', paper='#F5F3EE', slat='#F5F3EE', bar=WOOD, light='#F2E8D2', spill='#E5C27E',
              tile='#F5F3EE', dark='#141414', rail=WOOD, stencil_h=WOOD, font='BigShoulders', bg='#F5F3EE'),
    'B': dict(ink='#1B1530', fig='#1B1531', paper='#FBF9F6', slat='#FBF9F6', bar='#FFD24A', light='#FFF4D6', spill='#F2C14E',
              tile='#F6F1E7', dark='#1B1530', rail=WOOD, stencil_h=None, font='Bricolage', bg='#FFFFFF'),
}

def strip_bg(s):
    """drop a full-size background rect if the generator added one"""
    return re.sub(r'<rect width="10[0-9.]*" height="10[0-9.]*"(?: rx="[0-9.]+")? fill="#[0-9A-Fa-f]{6}"/>', '', s, count=1)

# ---------- 1 · base marks ----------
def spotlight(L):
    p = PAL[L]
    marks10.FLAT_SPILL = True
    from marks11 import spotlight_gate
    s = spotlight_gate(p['ink'], p['bar'], p['light'], p['fig'], p['spill'], uid='sp' + L)
    marks10.FLAT_SPILL = False
    return s
def spotlight_icon(L, tile=None):
    p = PAL[L]
    from polish11 import stage_icon
    return stage_icon(p['ink'], p['bar'], p['light'], p['fig'], p['spill'], tile or p['tile'], 'spi' + L)

def stencil(L, ink=None, figc=None):
    """The Stencil: barre H + a wood A with Ms. Faye standing in it. Safety read (Dec 5): she is dark in every
    version; a pale or white cut-out of the founder read as 'whitened'."""
    p = PAL[L]; ink = ink or p['ink']; figc = figc or p['fig']
    post = WOOD if L == 'A' else ink
    return marks8.a_cut2(post, WOOD, ink, figc, look=L, fill=WOOD)
def stencil_icon(L):
    p = PAL[L]
    return marks8.a_icon('stencil', WOOD, None, p['tile'], hole=p['fig'])

def barre_mark(L):
    p = PAL[L]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 112 112">{barre(p["ink"], p["rail"], p["ink"])}</svg>'

spec = importlib.util.spec_from_file_location('f10', '/home/claude/brand/v10/finals10.py')
f10 = importlib.util.module_from_spec(spec); spec.loader.exec_module(f10)
for L in 'AB':
    p = PAL[L]
    f10.LOOKS[L].update(ink=p['ink'], slat=p['slat'], bar=p['bar'], light=p['light'], spill_col=p['spill'], fig=p['fig'])
def gate_a(L): return f10.gate_a(L, uid='pg')
def gates_up(L):
    p = PAL[L]
    s = marks10.gates_up(p['ink'], p['slat'], p['bar'], p['light'], p['fig'], uid='pu' + L, who=None)
    fg, _ = marks10.figure('faye', 38, 50, 92, p['fig'])     # head just under the raised bar, front foot past the sill
    return s.replace('</svg>', fg + '</svg>').replace('viewBox="0 0 100 100"', 'viewBox="0 0 100 100" overflow="visible"')

def gate_a_icon(L):
    """the Gate A on its own, on a tile"""
    p = PAL[L]
    s, w = marks10.word('A', p['ink'], p['slat'], p['bar'], p['light'], gates={0}, dancers=[(0, 'faye', 29, 35, False, p['fig'])],
                        spill_col=p['spill'], uid='pai' + L)
    inner = s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    k = 78 / vb[3]; W = vb[2] * k
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="{p["tile"]}"/>'
            f'<g transform="translate({(100 - W) / 2 - vb[0] * k:.2f} {11 - vb[1] * k:.2f}) scale({k:.4f})">{inner}</g></svg>')

def tile(svg_s, L, size_frac=0.74):
    """put any square-ish mark on the look's tile"""
    p = PAL[L]
    inner = svg_s.split('>', 1)[1].rsplit('</svg>', 1)[0]
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg_s).group(1).split()]
    k = 100 * size_frac / max(vb[2], vb[3]); W, H = vb[2] * k, vb[3] * k
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" fill="{p["tile"]}"/>'
            f'<g transform="translate({(100 - W) / 2 - vb[0] * k:.2f} {(100 - H) / 2 - vb[1] * k:.2f}) scale({k:.4f})">{inner}</g></svg>')

def plain(L):
    s = open('/home/claude/brand/rt/svg/plain-%s.svg' % L).read()
    return s.replace('#1B1530', PAL[L]['ink']).replace('#141414', PAL[L]['ink'])

def wood_a(L, ink=None):
    """The Wood A (Route 3 rebuilt, Dec 5): HARLEM in the grid letters with a solid A in studio-floor wood and
    Ms. Faye standing on it in ink. Route 3 had her as a white cut-out (dropped for representation); she is now
    dark in every version, the same fix as the Stencil."""
    from marks11 import word_with, stencil_A
    p = PAL[L]; ink = ink or p['ink']
    return word_with(stencil_A(WOOD, p['fig']), 'HARLEM', ink, 'wa' + L)
def wood_a_icon(L):
    from marks11 import stencil_A
    g, w = stencil_A(WOOD, PAL[L]['fig'])
    return tile(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 8 74 84">{g}</svg>', L, 0.8)

BASE = {}
for L in 'AB':
    BASE[f'spotlight-{L}'] = spotlight(L)
    BASE[f'spotlight-icon-{L}'] = spotlight_icon(L)
    BASE[f'stencil-{L}'] = stencil(L)
    BASE[f'stencil-icon-{L}'] = stencil_icon(L)
    BASE[f'barre-{L}'] = barre_mark(L)
    BASE[f'barre-icon-{L}'] = tile(barre_mark(L), L, 0.78)
    BASE[f'gatea-{L}'] = gate_a(L)
    BASE[f'gatea-icon-{L}'] = gate_a_icon(L)
    BASE[f'gatesup-{L}'] = gates_up(L)
    BASE[f'gatesup-icon-{L}'] = tile(gates_up(L), L, 0.86)
    BASE[f'plain-{L}'] = plain(L)
    BASE[f'wooda-{L}'] = wood_a(L)
    BASE[f'wooda-icon-{L}'] = wood_a_icon(L)
for k, v in BASE.items():
    open(SRC + k + '.svg', 'w').write(v)

# ---------- 2 · reversed (for dark headers, footers and stage bands) ----------
def reverse(s, L):
    p = PAL[L]
    tmp = '#ZZZZZZ'
    s = re.sub(p['ink'], tmp, s, flags=re.I)
    s = re.sub(p['slat'], p['ink'], s, flags=re.I)
    if L == 'B': s = re.sub('#FFFFFF', p['ink'], s, flags=re.I)
    s = s.replace(tmp, p['paper'])
    s = re.sub(p['light'], p['spill'] if L == 'A' else '#FFE08A', s, flags=re.I)
    return s
for k in list(BASE):
    if '-icon-' in k: continue
    BASE[k.replace(f'-{k[-1]}', '') + f'-rev-{k[-1]}'] = reverse(BASE[k], k[-1])
    open(SRC + k.replace(f'-{k[-1]}', '') + f'-rev-{k[-1]}.svg', 'w').write(BASE[k.replace(f'-{k[-1]}', '') + f'-rev-{k[-1]}'])
# stencil reversed: a true stencil, the dark background shows through her cut-out (never a white figure)
for L in 'AB':
    p = PAL[L]
    v = stencil(L, ink=p['paper'], figc=p['fig'])
    BASE[f'stencil-rev-{L}'] = v; open(SRC + f'stencil-rev-{L}.svg', 'w').write(v)
# square tiles everywhere (platforms round them)
for k in [k for k in BASE if '-icon-' in k]:
    BASE[k] = BASE[k].replace('rx="22"', 'rx="0"'); open(SRC + k + '.svg', 'w').write(BASE[k])
json.dump(sorted(BASE), open(OUT + '/base.json', 'w'), indent=0)
print(len(BASE), 'base marks')

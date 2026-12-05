"""Wave 8: Gate Street. HARLEM spelled in the Gates Up motif (dark frame, roll-down shutter with grooves,
a coloured bar you lift, lit opening below), with dancers placed in some of the openings, not one per letter."""
import sys
sys.path[:0] = ['/home/claude/brand/v4', '/home/claude/brand/v2', '/home/claude/brand/v3', '/home/claude/brand/work']
from marks import A, B, f
from sil import sil_path

SIL = {k: f'/home/claude/brand/v9/sil_{k}.png' for k in ('faye', 'girl', 'hips', 'lunge')}
TOP, FLOOR, S = 10, 90, 15
SLAT_H, SLAT_GAP = 2.4, 8
SPILL = False
SPILL_COL = None

def fig(who, h, cx, bottom, color, flip=False):
    d, w, _ = sil_path(SIL[who], h, cx, bottom, eps=0.8, flip=flip)
    return f'<path d="{d}" fill="{color}"/>'

def P(pts):
    return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'

# Each letter: (width, solid strokes as path data, openings as [(polygon, rail_y)])
def letters():
    L = {}
    L['H'] = (62, [P([(0, TOP), (S, TOP), (S, FLOOR), (0, FLOOR)]), P([(62-S, TOP), (62, TOP), (62, FLOOR), (62-S, FLOOR)])],
              [([(S, TOP), (62-S, TOP), (62-S, FLOOR), (S, FLOOR)], 40)])
    L['A'] = (68, [P([(21, TOP), (47, TOP), (68, FLOOR), (53, FLOOR), (40, 26), (28, 26), (15, FLOOR), (0, FLOOR)])],
              [([(28, 26), (40, 26), (53, FLOOR), (15, FLOOR)], 55)])
    RC = [(S, 24), (38, 24), (43, 28), (43, 40), (38, 44), (S, 44)]
    L['R'] = (62, [P([(0, TOP), (40, TOP), (52, 14), (58, 22), (58, 46), (52, 54), (40, 58), (S, 58), (S, FLOOR), (0, FLOOR)]) + ' ' + P(RC[::-1]),
                   P([(26, 58), (42, 58), (62, FLOOR), (46, FLOOR)])],
              [(RC, 44)])      # bowl: gate fully down
    L['L'] = (48, [P([(0, TOP), (S, TOP), (S, FLOOR - S), (48, FLOOR - S), (48, FLOOR), (0, FLOOR)])], [])
    L['E'] = (50, [P([(0, TOP), (50, TOP), (50, 24), (S, 24), (S, 43), (44, 43), (44, 57), (S, 57), (S, FLOOR - 14),
                      (50, FLOOR - 14), (50, FLOOR), (0, FLOOR)])],
              [])
    L['M'] = (86, [P([(0, TOP), (22, TOP), (43, 38), (64, TOP), (86, TOP), (86, FLOOR), (71, FLOOR), (71, 36), (47, 60),
                      (39, 60), (S, 36), (S, FLOOR), (0, FLOOR)])],
              [([(S, 36), (39, 60), (47, 60), (71, 36), (71, FLOOR), (S, FLOOR)], 60)])
    return L

def gate_word(word, ink, slat, rail, light, dancers=(), gap=8, dark_shutter=True, shutter_fill=None, rails=None, uid='g', gates=None, extra=None):
    """dancers: list of (letter index, who, height, x offset within the letter, flip, colour)"""
    Ls = letters(); x = 0; o = []; defs = []
    for i, ch in enumerate(word):
        w, strokes, opens = Ls[ch]
        g = []
        if gates is not None and i not in gates:
            opens = []
            if ch == 'H': strokes = strokes + [P([(S, 43), (62 - S, 43), (62 - S, 57), (S, 57)])]
            if ch == 'A': strokes = strokes + [P([(20, 55), (48, 55), (50, 67), (18, 67)])]
        for j, (poly, ry) in enumerate(opens):
            if rails and (i, j) in rails: ry = rails[(i, j)]
            cid = f'{uid}{i}{j}'
            defs.append(f'<clipPath id="{cid}"><path d="{P(poly)}"/></clipPath>')
            ys = [p[1] for p in poly]; y0, y1 = min(ys), max(ys)
            inner = ''
            sh = shutter_fill or (ink if dark_shutter else 'none')
            inner += f'<rect x="-5" y="{y0}" width="{w+10}" height="{f(ry - y0)}" fill="{sh}"/>'
            yy = y0 + 4
            while yy < ry - 4:
                inner += f'<rect x="-5" y="{f(yy)}" width="{w+10}" height="{SLAT_H}" fill="{slat}"/>'
                yy += SLAT_GAP
            if ry < y1:
                inner += f'<rect x="-5" y="{f(ry + 6)}" width="{w+10}" height="{f(y1 - ry)}" fill="{light}"/>'
                inner += f'<rect x="-5" y="{f(ry)}" width="{w+10}" height="6" fill="{rail}"/>'
            g.append(f'<g clip-path="url(#{cid})">{inner}</g>')
            if SPILL and ry < y1:      # light spills out of the open gate onto the pavement: doors open
                fl = [p[0] for p in poly if p[1] == y1]; a0, a1 = min(fl), max(fl)
                defs.append(f'<linearGradient id="{cid}sp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SPILL_COL or light}"/><stop offset="1" stop-color="{SPILL_COL or light}" stop-opacity="0"/></linearGradient>')
                g.insert(0, f'<path d="{P([(a0, FLOOR), (a1, FLOOR), (a1 + 16, FLOOR + 9), (a0 - 16, FLOOR + 9)])}" fill="url(#{cid}sp)"/>')
        g += [f'<path d="{d}" fill="{ink}" fill-rule="evenodd"/>' for d in strokes]
        for (li, who, h, dx, flip, col) in dancers:
            if li == i:
                g.append(fig(who, h, dx, FLOOR, col, flip))
        o.append(f'<g transform="translate({f(x)} 0)">{"".join(g)}</g>')
        x += w + gap
        if extra and i in extra:          # free-standing dancers in the space after this letter
            ex_w, ex = extra[i]
            o.append(f'<g transform="translate({f(x)} 0)">{ex}</g>')
            x += ex_w + gap
    W = x - gap
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {f(W + 8)} 100"><defs>{"".join(defs)}</defs>{"".join(o)}</svg>'


# CHORUS LINE: HARLEM in heavy type as the backdrop; dancers stand on the same floor in front of it,
# cut from the letters by a paper outline so the word still reads.
sys.path.insert(0, '/home/claude/brand/work')
from textpath import text_path, cap_height
def chorus(ink, letters_col, bg, dancers, look='A', h_cap=80, floor=FLOOR):
    fn, tr = ('BigShouldersDisplay-900', 10) if look == 'A' else ('BricolageGrotesque-800', -10)
    size = h_cap / (cap_height(fn, 1000) / 1000)
    d, w = text_path('HARLEM', fn, size, 0, floor, tr)
    o = f'<path d="{d}" fill="{letters_col}"/>'
    for who, hh, x, flip, col in dancers:
        dd, ww, _ = sil_path(SIL[who], hh, x, floor, eps=0.8, flip=flip)
        o += f'<path d="{dd}" fill="{bg}" stroke="{bg}" stroke-width="4" stroke-linejoin="round"/><path d="{dd}" fill="{col}"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {f(w + 8)} 100">{o}</svg>', w


# CHORUS LINE v2: dancers stand in the spaces between letters, on the same floor. No outlines, no overlap.
def chorus2(ink, letters_col, plan, look='B', h_cap=80, floor=FLOOR):
    """plan: list of letters and dancers in order, e.g. ['H', ('faye', 60, False, col), 'A', ...]"""
    fn, tr = ('BigShouldersDisplay-900', 10) if look == 'A' else ('BricolageGrotesque-800', -10)
    size = h_cap / (cap_height(fn, 1000) / 1000)
    x = 0; o = ''
    for item in plan:
        if isinstance(item, str):
            d, w = text_path(item, fn, size, x, floor, 0)
            o += f'<path d="{d}" fill="{letters_col}"/>'; x += w + 4
        else:
            who, hh, flip, col = item
            _, ww, _ = sil_path(SIL[who], hh, 0, 0)
            dd, ww, _ = sil_path(SIL[who], hh, x + ww / 2 + 1, floor, eps=0.8, flip=flip)
            o += f'<path d="{dd}" fill="{col}"/>'; x += ww + 6
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 0 {f(x + 4)} 100">{o}</svg>'

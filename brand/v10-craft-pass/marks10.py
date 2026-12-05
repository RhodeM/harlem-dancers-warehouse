"""Wave 9: the craft pass on Rhoden's three picks (Gate A, Gate Street, Gates Up + Faye).
Letters drawn on one grid: cap height 80 (y 10..90), vertical stroke 16, horizontal stroke 14, flat terminals.
Each gate is a real roll-up gate: housing at the top, ribbed shutter, a bottom bar with two handles, lit
opening below, and light spilling onto the pavement."""
import sys
sys.path[:0] = ['/home/claude/brand/v4', '/home/claude/brand/v2', '/home/claude/brand/v3', '/home/claude/brand/work']
from marks import A, B, f
from sil import sil_path

SIL = {k: f'/home/claude/brand/v9/sil_{k}.png' for k in ('girl', 'hips', 'lunge')}
SIL['faye'] = '/home/claude/brand/v8/sil_faye_fifth.png'
SIL['faye_soft'] = '/home/claude/brand/v8/sil_faye_soft.png'
TOP, FLOOR, V, Hs = 10, 90, 16, 14
RIB0 = None
RIB_PITCH, RIB_H = 5.0, 2.0   # evenly spaced shutter ribs
FLAT_SPILL = False            # True: the light on the pavement is a flat shape (prints in one colour)
WOOD = '#B9874E'

def P(pts):
    return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts) + 'Z'

def figure(who, h, cx, bottom=FLOOR, color='#000', flip=False):
    d, w, _ = sil_path(SIL[who], h, cx, bottom, eps=0.7, flip=flip)
    return f'<path d="{d}" fill="{color}"/>', w

# ---- letters: (advance width, solid path(s) with evenodd holes, gate openings [(poly, default bar y)])
def glyphs():
    G = {}
    G['H'] = (64, [P([(0, TOP), (V, TOP), (V, FLOOR), (0, FLOOR)]), P([(64 - V, TOP), (64, TOP), (64, FLOOR), (64 - V, FLOOR)])],
              [([(V, TOP), (64 - V, TOP), (64 - V, FLOOR), (V, FLOOR)], 43, Hs, None)],   # the gate's bar IS the crossbar
              P([(V - .5, 43), (64 - V + .5, 43), (64 - V + .5, 57), (V - .5, 57)]))     # crossbar (overlaps stems: no seam)
    # A: flat apex 24 wide, legs 17 across horizontally, inner counter opens at y 27
    G['A'] = (70, [P([(22, TOP), (48, TOP), (70, FLOOR), (53, FLOOR), (40.5, 27), (29.5, 27), (17, FLOOR), (0, FLOOR)])],
              [([(29.5, 27), (40.5, 27), (53, FLOOR), (17, FLOOR)], 43, Hs, None)],      # and the A's crossbar
              P([(21, 55), (49, 55), (51.5, 68), (18.5, 68)]))
    # R: true bowl with round shoulder; counter is a closed shutter
    bowl = (f'M0 {TOP} L36 {TOP} C52 {TOP} 60 19 60 33 C60 46 52 56 38 57 L{V} 57 L{V} {FLOOR} L0 {FLOOR} Z '
            f'M{V} 24 L35 24 C42 24 44 28 44 33 C44 39 41 43 35 43 L{V} 43 Z')
    # 'Q' = the square A: the Gates Up portal used as the letter. Thin header like the Gates Up mark,
    # 16-unit legs, the gate's bar is the crossbar.
    G['Q'] = (70, [P([(0, TOP), (70, TOP), (70, FLOOR), (70 - V, FLOOR), (70 - V, TOP + Hs), (V, TOP + Hs), (V, FLOOR), (0, FLOOR)])],
              [([(V, TOP + Hs), (70 - V, TOP + Hs), (70 - V, FLOOR), (V, FLOOR)], 43, Hs, None)],     # roof = the E's top bar (Rhoden)
              P([(V - .5, 43), (70 - V + .5, 43), (70 - V + .5, 57), (V - .5, 57)]))
    G['R'] = (64, [bowl, P([(28, 55), (45, 55), (64, FLOOR), (46, FLOOR)])],
              [([(V, 24), (44, 24), (44, 43), (V, 43)], 43, 0, f'M{V} 24 L35 24 C42 24 44 28 44 33 C44 39 41 43 35 43 L{V} 43 Z')], None)
    G['L'] = (50, [P([(0, TOP), (V, TOP), (V, FLOOR - Hs), (50, FLOOR - Hs), (50, FLOOR), (0, FLOOR)])], [], None)
    G['E'] = (52, [P([(0, TOP), (52, TOP), (52, TOP + Hs), (V, TOP + Hs), (V, 43), (46, 43), (46, 57), (V, 57), (V, FLOOR - Hs),
                      (52, FLOOR - Hs), (52, FLOOR), (0, FLOOR)])], [], None)
    G['M'] = (88, [P([(0, TOP), (22, TOP), (44, 36), (66, TOP), (88, TOP), (88, FLOOR), (72, FLOOR), (72, 34), (48, 57),
                      (40, 57), (V, 34), (V, FLOOR), (0, FLOOR)])],
              [([(V, 34), (40, 57), (48, 57), (72, 34), (72, FLOOR), (V, FLOOR)], 50, Hs, None)], None)
    return G

KERN = {('H', 'A'): 4, ('A', 'R'): 4, ('H', 'Q'): 7, ('Q', 'R'): 7, ('R', 'L'): 6, ('L', 'E'): 8, ('E', 'M'): 8}

def gate_fill(poly, bar_y, w, ink, slat, bar, light, uid, defs, spill=True, spill_col=None, handles=False, bar_h=5,
              clip_d=None, anim=None):
    """One roll-up gate inside poly. Returns (back, front): back = lit opening + spill (drawn under dancers),
    front = the shutter, bar and handles (drawn over dancers). anim = delay in seconds to roll the gate up."""
    ys = [p[1] for p in poly]; y0, y1 = min(ys), max(ys)
    cid = f'{uid}c'
    defs.append(f'<clipPath id="{cid}"><path d="{clip_d or P(poly)}"/></clipPath>')
    open_ = bar_y < y1
    back = ''
    if open_:
        back = f'<g clip-path="url(#{cid})"><rect x="-2" y="{f(bar_y)}" width="{w + 4}" height="{f(y1 - bar_y + 1)}" fill="{light}"/></g>'
        if spill:
            lx, rx = _span(poly, FLOOR - 0.01)
            sc = spill_col or light
            defs.append(f'<linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sc}" stop-opacity=".95"/>'
                        f'<stop offset="1" stop-color="{sc}" stop-opacity="0"/></linearGradient>')
            cls = f' class="spill" style="animation-delay:{anim + 0.5:.2f}s"' if anim is not None else ''
            if FLAT_SPILL:
                back = f'<path{cls} d="{P([(lx, FLOOR), (rx, FLOOR), (rx + 9, FLOOR + 5), (lx - 9, FLOOR + 5)])}" fill="{sc}"/>' + back
            else:
                back = f'<path{cls} d="{P([(lx, FLOOR), (rx, FLOOR), (rx + 14, FLOOR + 8), (lx - 14, FLOOR + 8)])}" fill="url(#{uid}s)"/>' + back
    # the shutter extends upward past the housing so it can slide down to closed for the animation
    ext = (y1 - y0) if anim is not None else 0
    sh = f'<rect x="-2" y="{f(y0 - ext)}" width="{w + 4}" height="{f(bar_y - y0 + ext)}" fill="{ink}"/>'
    # evenly spaced ribs: one rib at the top edge, then a fixed pitch down to the bar, so every gap is equal
    # (including the last one above the bar)
    Lr = bar_y - y0
    n = max(2, round(Lr / RIB_PITCH))
    pitch = Lr / n
    for k in range(n):
        sh += f'<rect x="-2" y="{f(y0 + k * pitch)}" width="{w + 4}" height="{RIB_H}" fill="{slat}"/>'
    k = 1
    while y0 - k * pitch > y0 - ext:        # ribs continue upward for the roll-up animation
        sh += f'<rect x="-2" y="{f(y0 - k * pitch)}" width="{w + 4}" height="{RIB_H}" fill="{slat}"/>'; k += 1
    if open_ and bar_h:
        if anim is not None:     # a sliver of light under the bar hides the compositing seam during/after the roll-up
            sh += f'<rect x="-2" y="{f(bar_y + bar_h - 0.5)}" width="{w + 4}" height="2" fill="{light}"/>'
        sh += f'<rect x="-2" y="{f(bar_y)}" width="{w + 4}" height="{bar_h}" fill="{bar}"/>'
        if handles:
            lx, rx = _span(poly, bar_y + bar_h)
            for hx in (lx + (rx - lx) * 0.3, lx + (rx - lx) * 0.7):
                sh += f'<rect x="{f(hx - 1.6)}" y="{f(bar_y + bar_h - .2)}" width="3.2" height="2.6" rx=".6" fill="{bar}"/>'
    if anim is not None and open_:
        sh = f'<g class="lift" style="--d:{f(y1 - bar_y - bar_h + 3)}px;animation-delay:{anim:.2f}s">{sh}</g>'
    # handles hang just below the clip edge of the bar, so let the shutter group overflow by 3 units downward
    front = f'<g clip-path="url(#{cid}x)">{sh}</g>'
    if RIB_PITCH > 100 and clip_d is None:      # solid shutter: paint it unclipped and slightly oversized, so no seam shows
        lx0, rx0 = _span(poly, y0 + 0.01); lx1, rx1 = _span(poly, bar_y)
        front += f'<path d="{P([(lx0 - .6, y0 - .6), (rx0 + .6, y0 - .6), (rx1 + .6, bar_y + .2), (lx1 - .6, bar_y + .2)])}" fill="{ink}"/>'
    defs.append(f'<clipPath id="{cid}x"><path d="{clip_d or P(poly)}"/></clipPath>')
    return back, front

def _span(poly, y):
    """x extent of a convex-ish polygon at height y"""
    xs = []
    n = len(poly)
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 - y) * (y2 - y) <= 0 and y1 != y2:
            xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
    return (min(xs), max(xs)) if xs else (poly[0][0], poly[0][0])

def word(text, ink, slat, bar, light, gates=(), bars=None, dancers=(), uid='w', spill=True, spill_col=None, bg=None, pad=4, anim=None, light_shutter=(), paper=None):
    """gates: indices of letters drawn as gates; others are plain letters (H and A get their crossbars).
    dancers: (letter index, who, height, x within letter, flip, colour)."""
    G = glyphs(); x = 0; o = []; defs = []
    for i, ch in enumerate(text):
        w, solids, opens, cross = G[ch]
        back = front = ''
        is_gate = i in gates
        if is_gate:
            for j, (poly, by, bh, cd) in enumerate(opens):
                by = (bars or {}).get(i, by)
                sk, ss = (paper, ink) if i in light_shutter else (ink, slat)
                b_, f_ = gate_fill(poly, by, w, sk, ss, bar, light, f'{uid}{i}{j}', defs, spill, spill_col, bar_h=bh, clip_d=cd,
                                   anim=(None if anim is None else anim + 0.35 * len([g_ for g_ in gates if g_ < i])))
                back += b_; front += f_
        elif cross:
            solids = solids + [cross]
        figs = ''
        for d in dancers:              # (letter, who, height, x, flip, colour[, step]) ; step moves feet onto the pavement
            li, who, hh, dx, flip, col = d[:6]; step = d[6] if len(d) > 6 else 0
            if li == i: figs += figure(who, hh, dx, FLOOR + step, col, flip)[0]
        if figs and anim is not None and is_gate:     # dancers appear as their gate rises (no feet under a closed gate)
            k_ = len([g_ for g_ in gates if g_ < i])
            figs = f'<g class="spill" style="animation-delay:{anim + 0.35 * k_ + 0.45:.2f}s">{figs}</g>'
        g = back + figs + front + ''.join(f'<path d="{d}" fill="{ink}" fill-rule="evenodd"/>' for d in solids)
        o.append(f'<g transform="translate({f(x)} 0)">{g}</g>')
        x += w + (KERN.get((ch, text[i + 1]), 6) if i + 1 < len(text) else 0)
    W = x
    bgr = f'<rect x="-{pad}" y="0" width="{f(W + 2*pad)}" height="100" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-{pad} 0 {f(W + 2*pad)} 100"><defs>{"".join(defs)}</defs>{bgr}{"".join(o)}</svg>', W

# ---- Gates Up + Ms. Faye (square mark), redrawn on the same gate vocabulary
def gates_up(frame, slat, bar, light, fig_col, uid='gu', who='faye', spill=True, anim=None):
    """The square Gates Up mark, on the same rules as the wordmark A: legs 15, roof and bar 13 (the wordmark's
    14:16 bar-to-stem ratio), bar at crossbar height, evenly spaced ribs from the roof down."""
    defs = []
    L_, R_, T_, B_ = 12, 88, 10, 86          # outer frame
    k = (B_ - T_) / (FLOOR - TOP)                 # icon is the wordmark's square A scaled to the frame
    leg, roof = V * k, Hs * k
    bar_y = T_ + (43 - TOP) * k                   # exactly crossbar height, like the H and E
    poly = [(L_ + leg, T_ + roof), (R_ - leg, T_ + roof), (R_ - leg, B_), (L_ + leg, B_)]
    import marks10 as _m
    prev = _m.RIB0
    back, front = gate_fill(poly, bar_y, 100, frame, slat, bar, light, uid, defs, spill=False, bar_h=Hs * k, anim=anim)
    fg = figure(who, min(34, B_ - bar_y - roof - 3), 50, B_, fig_col)[0] if who else ''
    if anim is not None: fg = f'<g class="spill" style="animation-delay:{anim + 0.45:.2f}s">{fg}</g>'
    o = back + fg + front
    o += f'<path d="M{L_} {T_} H{R_} V{B_} H{f(R_ - leg)} V{f(T_ + roof)} H{f(L_ + leg)} V{B_} H{L_} Z" fill="{frame}"/>'
    if spill:
        defs.append(f'<linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{light}"/><stop offset="1" stop-color="{light}" stop-opacity="0"/></linearGradient>')
        cls = f' class="spill" style="animation-delay:{anim + 0.5:.2f}s"' if anim is not None else ''
        o = f'<path{cls} d="M{f(L_ + leg)} {B_} L{f(R_ - leg)} {B_} L{f(R_ - leg + 11)} {B_ + 8} L{f(L_ + leg - 11)} {B_ + 8} Z" fill="url(#{uid}s)"/>' + o
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs>{"".join(defs)}</defs>{o}</svg>'

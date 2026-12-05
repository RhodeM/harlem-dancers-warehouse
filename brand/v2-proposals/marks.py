"""Logo v2 marks. Every mark is drawn in a 100x100 box and returns an SVG fragment."""
import math, random, sys
sys.path.insert(0, '/home/claude/brand/work')
from textpath import text_path

A = dict(paper='#F5F3EE', ink='#141414', red='#DA2A2F', grey='#55524C')
B = dict(paper='#FBF9F6', ink='#1B1530', violet='#5A3FB8', yellow='#FFD24A', pink='#F7B3CF', green='#A8DE9A', mute='#5E5872')

def f(x): return f'{x:.2f}'.rstrip('0').rstrip('.')

# ---------------------------------------------------------------- 1 · GATES UP
def gate(frame, slat, light, rail=None, slats=6, raised=0.55, simple=False):
    """A Harlem roll-down gate, half raised. Light spills from the opening.
    raised = fraction of the opening that is uncovered."""
    rail = rail or slat
    o = []
    x0, x1, top, floor = 10, 90, 12, 90
    # the opening (light)
    o.append(f'<rect x="{x0}" y="{top}" width="{x1-x0}" height="{floor-top}" fill="{light}"/>')
    # housing barrel
    o.append(f'<rect x="{x0-4}" y="{top-6}" width="{x1-x0+8}" height="13" rx="3" fill="{frame}"/>')
    # side tracks
    o.append(f'<rect x="{x0-4}" y="{top}" width="5" height="{floor-top}" fill="{frame}"/>')
    o.append(f'<rect x="{x1-1}" y="{top}" width="5" height="{floor-top}" fill="{frame}"/>')
    # slats
    y = top + 7
    bottom = top + 7 + (floor - top - 7) * (1 - raised)
    n = 3 if simple else slats
    h = (bottom - y - 6) / n
    for i in range(n):
        o.append(f'<rect x="{x0+1}" y="{f(y+i*h)}" width="{x1-x0-2}" height="{f(h-1.6 if not simple else h-3)}" fill="{slat}"/>')
    # bottom rail (the bar you lift)
    o.append(f'<rect x="{x0+1}" y="{f(bottom-6)}" width="{x1-x0-2}" height="6" fill="{rail}"/>')
    # floor line
    o.append(f'<rect x="{x0-4}" y="{floor}" width="{x1-x0+8}" height="4" fill="{frame}"/>')
    return ''.join(o)

def gate_h(frame, light, groove, rail=None, bg=None):
    """Route 1 mark. A Harlem roll-down gate, half raised, seen straight on:
    the two side tracks + the bottom rail make an H; the slats fill the top counter,
    light fills the bottom. Rail overhangs the tracks slightly, like the real bar you lift."""
    o = []
    if bg: o.append(f'<rect width="100" height="100" fill="{bg}"/>')
    o.append(f'<rect x="26" y="52" width="48" height="38" fill="{light}"/>')            # light under the gate
    # tracks + gate as one shape (no seams)
    o.append(f'<path d="M10 10 H90 V90 H72 V50 H28 V90 H10 Z" fill="{frame}"/>')
    for i in range(4):                                                                  # corrugation grooves
        o.append(f'<rect x="28" y="{18.5 + i*7.6:.1f}" width="44" height="2" fill="{groove}"/>')
    o.append(f'<rect x="24" y="47" width="52" height="8" fill="{rail or frame}"/>')     # the bar you lift
    return ''.join(o)

def gate_h_small(frame, light, rail=None, bg=None):
    """16-32 px version: two grooves only."""
    o = []
    if bg: o.append(f'<rect width="100" height="100" fill="{bg}"/>')
    o.append(f'<rect x="26" y="52" width="48" height="38" fill="{light}"/>')
    o.append(f'<path d="M8 8 H92 V92 H71 V48 H29 V92 H8 Z" fill="{frame}"/>')
    o.append(f'<rect x="29" y="22" width="42" height="4" fill="{light}"/><rect x="29" y="33" width="42" height="4" fill="{light}"/>')
    o.append(f'<rect x="24" y="45" width="52" height="9" fill="{rail or frame}"/>')
    return ''.join(o)

# ---------------------------------------------------------------- 2 · THE AND
# One continuous stroke: the path of the count "and" -- drawn, not typed.
AMP = ('M 84 90 C 70 76, 52 58, 45 46 '   # the diagonal, up-left into the top loop
       'C 36 32, 40 11, 56 11 C 71 11, 71 31, 56 40 '  # round the loop
       'C 46 46, 38 51, 33 56 '                          # cross back
       'C 22 67, 26 90, 46 89 C 63 88, 73 72, 77 54')    # the bowl, then up and out on the count
def _sx(d, sx):
    import re
    toks = re.findall(r'[MLC]|-?[\d.]+', d); out = []; i = 0; xnext = True
    for t in toks:
        if t in 'MLC': out.append(t); xnext = True; continue
        v = float(t)
        out.append(f(50 + (v - 50) * sx) if xnext else f(v)); xnext = not xnext
    return ' '.join(out)

def amp(color, w=17, cap='round', sx=1.0):
    """Look B: round caps, full width. Look A: square caps, condensed (sx<1) to sit with Big Shoulders."""
    d = AMP if sx == 1 else _sx(AMP, sx)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'


def amp_stencil(color, gapc, w=12):
    """Look A dialect: crate-stencil ampersand (warehouse crates are stencilled)."""
    o = [amp(color, w)]
    for (x, y, a) in [(46, 13, 80), (30, 72, 10), (63, 62, -55)]:
        o.append(f'<rect x="{x-1.6}" y="{y-9}" width="3.2" height="18" fill="{gapc}" transform="rotate({a} {x} {y})"/>')
    return ''.join(o)

# ---------------------------------------------------------------- 3 · YOUR MARK
def _torn(x0, x1, y, rnd, teeth=7, amp=1.5, down=True):
    """points along a hand-torn end of tape, from x0 to x1 at height y: uneven teeth plus a slight slant"""
    n = teeth * 2
    ts = sorted([0, 1] + [rnd.uniform(0.04, 0.96) for _ in range(n - 1)])
    slant = rnd.uniform(-1.2, 1.2)
    pts = []
    for i, t in enumerate(ts):
        j = (rnd.uniform(0.5, 1.0) if i % 2 else -rnd.uniform(0.0, 0.45)) * amp
        yy = y + slant * (t - 0.5) * 2 + (j if down else -j)
        pts.append((x0 + (x1 - x0) * t, yy))
    return pts

def tape(cx, cy, length, width, angle, color, seed, torn=True):
    rnd = random.Random(seed)
    hl, hw = length / 2, width / 2
    if torn:
        top = _torn(-hw, hw, -hl, rnd, down=False)
        bot = _torn(hw, -hw, hl, rnd, down=True)
        pts = top + bot
    else:
        c = min(1.1, hw * 0.12)
        pts = [(-hw + c, -hl), (hw - c, -hl), (hw, -hl + c), (hw, hl - c), (hw - c, hl), (-hw + c, hl), (-hw, hl - c), (-hw, -hl + c)]
    a = math.radians(angle)
    P = [(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    d = 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in P) + 'Z'
    return f'<path d="{d}" fill="{color}"/>'

def mark_h(left, right, bar, floor=None, torn=False, overlap=None):
    """Route 3 mark. Clean scissor-cut spike tape (NOT torn): the cold read found torn edges
    pull toward duct tape / restraint imagery, which is unacceptable for a children's school."""
    o = []
    if floor:
        o.append(f'<rect width="100" height="100" fill="{floor}"/>')
    o.append(tape(31, 50, 72, 14, -2.0, left, 3, torn))
    o.append(tape(69, 50, 72, 14, 1.5, right, 7, torn))
    o.append(tape(50, 49, 58, 12.5, -86.5, bar, 11, torn))  # crossbar laid last, slightly off-true
    return ''.join(o)

def wrap(body, bg=None, size=None, pad=0, r=0):
    w = 100 + 2 * pad
    s = f' width="{size}" height="{size}"' if size else ''
    bgr = f'<rect width="{w}" height="{w}" rx="{r}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {w}"{s}>{bgr}<g transform="translate({pad} {pad})">{body}</g></svg>'

"""Wave 7: the Barre H stays; Ms. Faye moves into another letter of HARLEM.
Her pose is already an A: standing leg and extended leg make the two strokes, her skirt hem is the crossbar."""
import sys
sys.path[:0] = ['/home/claude/brand/v7', '/home/claude/brand/v4', '/home/claude/brand/v2', '/home/claude/brand/v3', '/home/claude/brand/work']
from marks7 import *          # post, clamp, rail, barre_full, faye, HIFI, SIL, BS, BR, WOOD, L, R
from marks7 import f
from sil import sil_path

CAP_TOP, BASE = 14, 84        # cap height 70 in a 100-tall box, same as wave 6 HARLEM
CAP = BASE - CAP_TOP

FIG = {'src': '/home/claude/brand/v8/sil_faye_fifth.png'}   # rounded arm: her straight arm read as a salute (Rhoden, Dec 5)
def _fd(h, cx, bottom, src=None, flip=False):
    d, w, _ = sil_path(src or FIG['src'], h, cx, bottom, eps=0.7, flip=flip)
    return d, w

def _txt(t, fn, x, tr):
    size = CAP / (cap_height(fn, 1000) / 1000)
    return text_path(t, fn, size, x, BASE, tr)

def LOOK(look):
    return (BS, 8) if look == 'A' else (BR, -12)

def h_barre(p, r, x=0):
    """The wave 4 / wave 6 barre H, empty: no figure in it any more."""
    return f'<g transform="translate({x} 0)">{barre_full(p, r)}</g>'

def svg(body, W, H=100):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} {H}">{body}</svg>'

# 1 · SHE IS THE A. Feet on the baseline, fingertips at cap height. Same ink as the letters,
#     so the word reads first and the dancer arrives a beat later.
def a_is_her(p, r, ink, fig=None, look='A', rail_through=False, gapA=4):
    fn, tr = LOOK(look)
    fig = fig or ink
    o = h_barre(p, r)
    x = 98 + gapA
    d, w = _fd(CAP + 2, 0, BASE + 1)           # measure first
    cx = x + w / 2
    d, w = _fd(CAP + 2, cx, BASE + 1)
    if rail_through:   # the H's rail runs on and becomes the A's crossbar, passing behind her
        o = (f'<rect x="4" y="43" width="{f(cx + w*0.30 - 4)}" height="12" rx="6" fill="{r}"/>' + o)
    o += f'<path d="{d}" fill="{fig}"/>'
    td, tw = _txt('RLEM', fn, x + w + gapA + 2, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x + w + gapA + 2 + tw + 6)

# 2 · THE L IS THE STUDIO CORNER. The L's upright is the wall/barre post, its foot is the floor.
#     She stands on the foot, her raised hand meeting the top of the upright.
def l_corner(p, r, ink, fig, look='A'):
    fn, tr = LOOK(look)
    o = h_barre(p, r)
    td, tw = _txt('AR', fn, 102, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    lx = 102 + tw + (8 if look == 'A' else 4)
    stem = 13 if look == 'A' else 17
    floor = 74                                    # long foot: a stage
    o += (f'<rect x="{f(lx)}" y="{CAP_TOP}" width="{stem}" height="{CAP}" fill="{ink}"/>'
          f'<rect x="{f(lx)}" y="{BASE-stem}" width="{floor}" height="{stem}" fill="{ink}"/>')
    d, w = _fd(52, 0, 0)
    cx = lx + stem + 2 + w / 2
    d, w = _fd(52, cx, BASE - stem)
    o += f'<path d="{d}" fill="{fig}"/>'
    td, tw = _txt('EM', fn, lx + floor + 6, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, lx + floor + 6 + tw + 6)

# 3 · THE A IS A DOORWAY. A wide peaked A built from the barre's parts: the crossbar is the rail.
#     She dances under it, inside the letter. A callback to Gates Up, in the second letter.
def a_doorway(p, r, ink, fig, look='A'):
    fn, tr = LOOK(look)
    o = h_barre(p, r)
    x0, x1, apex = 102, 172, 137
    sw = 12
    o += (f'<path d="M{x0} {BASE} L{apex-sw/2} {CAP_TOP} L{apex+sw/2} {CAP_TOP} L{x1} {BASE} L{x1-sw*1.15} {BASE} '
          f'L{apex} {CAP_TOP+sw*2.1} L{x0+sw*1.15} {BASE} Z" fill="{p}"/>')
    o += f'<rect x="{x0+2}" y="43" width="{x1-x0-4}" height="10" rx="5" fill="{r}"/>'
    d, w = _fd(40, apex, BASE)
    o += f'<path d="{d}" fill="{fig}"/>'
    td, tw = _txt('RLEM', fn, x1 + 6, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x1 + 6 + tw + 6)

# 4 · CUT FROM THE A. A solid A (counter filled); her silhouette is cut out of it.
def a_cutout(p, r, ink, look='A', bg='#fff'):
    fn, tr = LOOK(look)
    o = h_barre(p, r)
    x0, x1, apex = 102, 168, 135
    o += f'<path d="M{x0} {BASE} L{apex-7} {CAP_TOP} L{apex+7} {CAP_TOP} L{x1} {BASE} Z" fill="{ink}"/>'
    d, w = _fd(46, apex + 2, BASE - 3)
    o += f'<path d="{d}" fill="{bg}"/>'
    td, tw = _txt('RLEM', fn, x1 + 6, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x1 + 6 + tw + 6)

def _her(d, fill, bulk=0):
    s = f' stroke="{fill}" stroke-width="{bulk}" stroke-linejoin="round"' if bulk else ''
    return f'<path d="{d}" fill="{fill}"{s}/>'

# 1 (v2) · SHE IS THE A, weighted: a little stroke in her own colour brings her limbs up toward the
#     weight of the letters, so the word reads HARLEM, not H-dancer-RLEM.
def a_is_her2(p, r, ink, fig=None, look='A', rail_through=False, bulk=2.0, h=None, gap=3):
    fn, tr = LOOK(look)
    fig = fig or ink
    h = h or CAP + 4
    o = h_barre(p, r)
    _, w = _fd(h, 0, 0)
    x = 98 + gap
    cx = x + w / 2
    d, w = _fd(h, cx, BASE + 1)
    if rail_through:
        o = f'<rect x="4" y="43" width="{f(cx + w*0.32 - 4)}" height="12" rx="6" fill="{r}"/>' + o
    o += _her(d, fig, bulk)
    td, tw = _txt('RLEM', fn, x + w + gap + 1, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x + w + gap + 1 + tw + 6)

# 3 · THE A IS A SPOTLIGHT. The letter is a cone of stage light; she dances in it.
def a_spot(p, r, ink, light, fig, look='A', bulk=0.6):
    fn, tr = LOOK(look)
    o = h_barre(p, r)
    x0, x1 = 101, 171
    apex = (x0 + x1) / 2
    o += (f'<path d="M{apex-5} {CAP_TOP} L{apex+5} {CAP_TOP} L{x1} {BASE} L{x0} {BASE} Z" fill="{light}"/>')
    d, w = _fd(54, apex + 3, BASE)
    o += _her(d, fig, bulk)
    td, tw = _txt('RLEM', fn, x1 + 6, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x1 + 6 + tw + 6)

# 5 · CUT FROM THE A (stencil): the A drawn with the font's flat apex, counter closed; she is cut out of it.
def a_cut2(p, r, ink, hole, look='A', fill=None):
    fn, tr = LOOK(look)
    fill = fill or ink
    o = h_barre(p, r)
    x0, x1 = 101, 169
    apex = (x0 + x1) / 2
    o += f'<path d="M{apex-9} {CAP_TOP} L{apex+9} {CAP_TOP} L{x1} {BASE} L{x0} {BASE} Z" fill="{fill}"/>'
    d, w = _fd(50, apex + 3, BASE - 3)
    o += f'<path d="{d}" fill="{hole}"/>'
    td, tw = _txt('RLEM', fn, x1 + 6, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x1 + 6 + tw + 6)

# 2 · THE A IS THE CURTAIN. Two stage drapes, tied back, make the letter; the opening between them is the stage.
def a_curtain(p, r, ink, drape, fig, look='A', fold=None, bulk=0.5):
    fn, tr = LOOK(look)
    o = h_barre(p, r)
    x0, x1 = 101, 173
    apex = (x0 + x1) / 2
    o += (f'<path d="M{x0} {BASE} L{apex-8} {CAP_TOP} L{apex+8} {CAP_TOP} L{x1} {BASE} L{x1-13} {BASE} '
          f'Q{apex+9} {BASE-16} {apex} {CAP_TOP+15} Q{apex-9} {BASE-16} {x0+13} {BASE} Z" fill="{drape}"/>')
    if fold:
        for t in (0.35, 0.62):
            xa = x0 + (apex - 8 - x0) * (1 - t); xb = x1 - (x1 - apex - 8) * (1 - t)
            o += (f'<path d="M{f(apex-4)} {CAP_TOP+3} Q{f(xa+4)} {CAP_TOP+40} {f(x0+4+t*8)} {BASE}" fill="none" stroke="{fold}" stroke-width="1.1"/>'
                  f'<path d="M{f(apex+4)} {CAP_TOP+3} Q{f(xb-4)} {CAP_TOP+40} {f(x1-4-t*8)} {BASE}" fill="none" stroke="{fold}" stroke-width="1.1"/>')
    d, w = _fd(37, apex + 1, BASE)
    o += _her(d, fig, bulk)
    td, tw = _txt('RLEM', fn, x1 + 6, tr)
    o += f'<path d="{td}" fill="{ink}"/>'
    return svg(o, x1 + 6 + tw + 6)

# The A on its own, as the icon (avatar, favicon, app tile): the wordmark's second letter, cropped out whole.
def a_icon(kind, fill, fig, bg, hole=None):
    """100x100 tile; the A sits on a rounded square of bg."""
    x0, x1, top, base = 18, 82, 14, 86
    apex = 50
    o = f'<rect x="0" y="0" width="100" height="100" rx="22" fill="{bg}"/>'
    if kind == 'spot':
        o += f'<path d="M{apex-6} {top} L{apex+6} {top} L{x1} {base} L{x0} {base} Z" fill="{fill}"/>'
        d, w = _fd(56, apex + 3, base); o += _her(d, fig, 0.7)
    elif kind == 'stencil':
        o += f'<path d="M{apex-10} {top} L{apex+10} {top} L{x1} {base} L{x0} {base} Z" fill="{fill}"/>'
        d, w = _fd(54, apex + 3, base - 3); o += f'<path d="{d}" fill="{hole or bg}"/>'
    elif kind == 'curtain':
        o += (f'<path d="M{x0} {base} L{apex-9} {top} L{apex+9} {top} L{x1} {base} L{x1-15} {base} '
              f'Q{apex+10} {base-18} {apex} {top+17} Q{apex-10} {base-18} {x0+15} {base} Z" fill="{fill}"/>')
        d, w = _fd(42, apex + 1, base); o += _her(d, fig, 0.6)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">{o}</svg>'

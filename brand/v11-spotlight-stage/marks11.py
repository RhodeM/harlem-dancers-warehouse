"""Routes aimed at 8.9+: no woman framed in a lit opening, no blinds. Built on the wave-9 letter grid."""
import sys
sys.path[:0] = ['/home/claude/brand/v10']
import marks10
from marks10 import *
from marks10 import P, glyphs, KERN, figure, _span

def light_A(ink, bar, figc, spill_col=None, coil=0, fh=30, uid='la'):
    """THE LIGHT A. The A is solid. The gate's bar (crossbar height, E-bar thick) is lifted, and the light that
    comes through takes her shape: Ms. Faye is cut out of the A in light. No window around her: she *is* the light.
    coil = number of rolled-shutter lines above the bar (0 = none)."""
    o = P([(22, TOP), (48, TOP), (70, FLOOR), (0, FLOOR)])
    g = f'<path d="{o}" fill="{ink}"/>'
    # bar across the A's inner width at crossbar height
    # full-width crossbar: the band crosses the whole A, edge to edge
    l1, r1 = 22 - 22 * (43 - TOP) / 80, 48 + 22 * (43 - TOP) / 80
    l2, r2 = 22 - 22 * (57 - TOP) / 80, 48 + 22 * (57 - TOP) / 80
    g += f'<path d="{P([(l1, 43), (r1, 43), (r2, 57), (l2, 57)])}" fill="{bar}"/>'
    for i in range(coil):
        y = 43 - 6 - i * 6
        lx, rx = _span([(29.5, 27), (40.5, 27), (53, FLOOR), (17, FLOOR)], y + 1)
        g += f'<rect x="{f(lx)}" y="{f(y)}" width="{f(rx - lx)}" height="2.2" fill="{bar}" opacity=".55"/>'
    fg, w = figure('faye', fh, 36, FLOOR - 0.5, figc)
    if spill_col:
        g += (f'<defs><linearGradient id="{uid}s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{spill_col}" stop-opacity=".9"/>'
              f'<stop offset="1" stop-color="{spill_col}" stop-opacity="0"/></linearGradient></defs>'
              f'<path d="M24 {FLOOR} L48 {FLOOR} L60 {FLOOR + 8} L12 {FLOOR + 8} Z" fill="url(#{uid}s)"/>')
    g += fg
    return g, 70

def word_with(custom, text, ink, uid, pad=4):
    """HARLEM in the grid letters with letter index 1 replaced by a custom drawing (g, width)."""
    G = glyphs(); x = 0; o = []
    for i, ch in enumerate(text):
        if i == 1:
            g, w = custom
        else:
            w, solids, opens, cross = G[ch]
            if cross: solids = solids + [cross]
            g = ''.join(f'<path d="{d}" fill="{ink}" fill-rule="evenodd"/>' for d in solids)
        o.append(f'<g transform="translate({f(x)} 0)">{g}</g>')
        x += w + (KERN.get((ch, text[i + 1]), 6) if i + 1 < len(text) else 0)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-{pad} 0 {f(x + 2*pad)} 100">{"".join(o)}</svg>'

def spotlight_gate(ink, bar, light, figc, spill_col, uid='sg', fh=33):
    """THE GATE A, SOLID SHUTTER: the gate is a solid dark panel (no lines, so no blinds), bar at crossbar height,
    and Ms. Faye larger, her front foot on the lit pavement."""
    marks10.RIB_PITCH = 999   # one rib only at the top edge, hidden under the A's apex
    s, _ = word('HARLEM', ink, ink, bar, light, gates={1}, dancers=[(1, 'faye', fh, 35, False, figc, 2)], spill_col=spill_col, uid=uid)
    marks10.RIB_PITCH = 5.0
    return s

def stencil_A(ink, figc, fh=48, cx=36):
    """THE STENCIL, rebuilt on the grid: the A is one solid shape (same outline as the Gate A), and Ms. Faye is
    cut out of it as light. One idea, one letter family."""
    o = P([(22, TOP), (48, TOP), (70, FLOOR), (0, FLOOR)])
    fg, w = figure('faye', fh, cx, FLOOR - 4, figc)
    return f'<path d="{o}" fill="{ink}"/>' + fg, 70

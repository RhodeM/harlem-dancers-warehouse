"""Wave 3 marks: three Harlem places on the path from the block to the stage.
4 · The Corner   (a NYC corner street sign: where Harlem meets Dance)
5 · The Stoop    (a brownstone stoop: Harlem's first stage; steps = dance steps = steps up)
6 · The Marquee  (a theatre/church letterboard that says something new every week)
Every mark is drawn in a 100x100 box."""
import sys
sys.path.insert(0, '/home/claude/brand/work'); sys.path.insert(0, '/home/claude/brand/v2')
from textpath import text_path, cap_height
from marks import A, B, f, wrap, gate_h, gate_h_small

BS = 'BigShouldersDisplay-900'

def _txt(text, font, cap, cx, cy, color, tracking=0, maxw=None):
    """centred text with a given cap height"""
    size = cap / (cap_height(font, 1000) / 1000)
    d, w = text_path(text, font, size, 0, 0, tracking)
    if maxw and w > maxw:
        size *= maxw / w; d, w = text_path(text, font, size, 0, 0, tracking); cap = cap_height(font, size)
    d, _ = text_path(text, font, size, cx - w / 2, cy + cap / 2, tracking)
    return f'<path d="{d}" fill="{color}"/>'

# ------------------------------------------------------------------ 4 · THE CORNER
def blade(cx, cy, w, h, skew, fill, ink, word, small=False):
    g = [f'<rect x="{f(-w/2)}" y="{f(-h/2)}" width="{f(w)}" height="{f(h)}" rx="2.4" fill="{fill}"/>',
         f'<rect x="{f(-w/2+1.6)}" y="{f(-h/2+1.6)}" width="{f(w-3.2)}" height="{f(h-3.2)}" rx="1.4" fill="none" stroke="{ink}" stroke-width="1.1"/>']
    if not small:
        g.append(_txt(word, BS, h * 0.5, 0, 0, ink, 30, maxw=w - 12))
    return f'<g transform="translate({f(cx)} {f(cy)}) skewY({skew})">{"".join(g)}</g>'

def corner(fill, ink, pole, cap=None, small=False, top='HARLEM', bottom='DANCE'):
    """Two blades on one pole, turning opposite ways: the corner of Harlem and Dance."""
    o = [f'<rect x="47" y="30" width="6" height="64" rx="1" fill="{pole}"/>',                       # pole (starts under the top blade: no cross)
         f'<rect x="40" y="91" width="20" height="4" rx="1" fill="{pole}"/>']                         # base plate
    o.append(blade(50, 47, 70, 17, 9, fill, ink, bottom, small))     # recedes left
    o.append(blade(50, 25, 70, 17, -9, fill, ink, top, small))       # recedes right
    if cap:  # the finial on top of NYC poles, sitting on the bracket between the blades
        o.append(f'<rect x="45.5" y="34.2" width="9" height="3.4" rx="1" fill="{cap}"/>')
    return ''.join(o)

# ------------------------------------------------------------------ 5 · THE STOOP
def stoop(steps, rail, door, small=False):
    """A brownstone stoop in profile, rising to an open door. The iron railing ends in a scroll
    (the newel volute every Harlem stoop has)."""
    o = []
    n, x0, x1, base, top = 4, 10, 74, 92, 52      # 4 steps from x0 to x1, base to top
    sw, sh = (x1 - x0) / n, (base - top) / n
    pts = [(x0, base)]
    for i in range(n):
        pts += [(x0 + i * sw, base - (i + 1) * sh), (x0 + (i + 1) * sw, base - (i + 1) * sh)]
    pts += [(92, top), (92, base)]
    o.append(f'<path d="M{" L".join(f"{f(x)} {f(y)}" for x, y in pts)}Z" fill="{steps}"/>')
    # the door at the top of the stoop (open, lit)
    o.append(f'<rect x="76" y="14" width="16" height="{top-14}" fill="{door}"/>')
    o.append(f'<rect x="73" y="10" width="22" height="5" fill="{steps}"/>')                 # lintel
    # railing: a slope parallel to the step nosings, ending in a scroll at the bottom
    ry0, ry1 = base - sh - 22, top - 22
    lx0, lx1 = x0 + 10, 70
    w = 4.2 if not small else 6
    o.append(f'<path d="M{f(lx1)} {f(ry1)} L{f(lx0)} {f(ry0 + (lx0 - x0) * 0)}" stroke="{rail}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')
    if not small:  # volute: a tight spiral curling under the rail end
        cx, cy = lx0 - 1, ry0 + 7.5
        o.append(f'<path d="M{f(lx0)} {f(ry0)} C {f(lx0-9)} {f(ry0+1)}, {f(cx-9)} {f(cy+9)}, {f(cx)} {f(cy+7)} '
                 f'C {f(cx+6)} {f(cy+5)}, {f(cx+4)} {f(cy-3)}, {f(cx-1)} {f(cy-1)}" stroke="{rail}" stroke-width="{w*0.85:.2f}" '
                 f'stroke-linecap="round" fill="none"/>')
        # three balusters down to the steps
        for i, t in enumerate((0.22, 0.52, 0.82)):
            x = lx0 + (lx1 - lx0) * t
            yr = ry0 + (ry1 - ry0) * t
            k = min(n - 1, int((x - x0) / sw)); ys = base - (k + 1) * sh
            o.append(f'<rect x="{f(x-0.9)}" y="{f(yr)}" width="1.8" height="{f(ys-yr)}" fill="{rail}"/>')
    return ''.join(o)

# ------------------------------------------------------------------ 6 · THE MARQUEE
def marquee(frame, panel, letters, bulb, msg='HDW', small=False, tilt=0):
    """A theatre / church letterboard: black panel letters hung by hand on a lit board.
    (The crooked last letter was dropped after the cold read: it looked like a typo.)"""
    o = [f'<rect x="4" y="20" width="92" height="62" rx="4" fill="{frame}"/>',
         f'<rect x="11" y="27" width="78" height="48" rx="1.5" fill="{panel}"/>']
    if not small:
        for y in (39, 63):  # letter tracks
            o.append(f'<rect x="11" y="{y}" width="78" height="0.9" fill="{letters}" opacity=".18"/>')
        for i in range(9):   # bulbs along top and bottom of the frame
            x = 10 + i * 10
            o.append(f'<circle cx="{x}" cy="23.5" r="2" fill="{bulb}"/><circle cx="{x}" cy="78.5" r="2" fill="{bulb}"/>')
    # letters: drawn separately so one can hang crooked
    cap = 26 if not small else 30
    size = cap / (cap_height(BS, 1000) / 1000)
    ws = [text_path(ch, BS, size, 0, 0)[1] for ch in msg]
    gap = 4.5; total = sum(ws) + gap * (len(msg) - 1); x = 50 - total / 2
    for i, ch in enumerate(msg):
        d, _ = text_path(ch, BS, size, x, 51 + cap / 2)
        rot = f' transform="rotate({tilt} {f(x+ws[i]/2)} {f(51)})"' if tilt and i == len(msg) - 1 and not small else ''
        o.append(f'<path d="{d}" fill="{letters}"{rot}/>')
        x += ws[i] + gap
    return ''.join(o)

def marquee_board(msg_lines, frame, panel, letters, bulb, W=400, H=220):
    """A wide letterboard for campaign/website use: any message, hand-hung."""
    o = [f'<rect width="{W}" height="{H}" rx="10" fill="{frame}"/>',
         f'<rect x="22" y="26" width="{W-44}" height="{H-52}" rx="3" fill="{panel}"/>']
    n = int((W - 30) / 22)
    for i in range(n):
        x = 15 + i * (W - 30) / (n - 1)
        o.append(f'<circle cx="{f(x)}" cy="13" r="4.2" fill="{bulb}"/><circle cx="{f(x)}" cy="{H-13}" r="4.2" fill="{bulb}"/>')
    rows = len(msg_lines); rh = (H - 52) / rows
    for r, line in enumerate(msg_lines):
        cy = 26 + rh * (r + 0.5)
        o.append(f'<rect x="22" y="{f(cy + rh*0.36)}" width="{W-44}" height="1.2" fill="{letters}" opacity=".15"/>')
        o.append(_txt(line, BS, rh * 0.52, W / 2, cy, letters, 40, maxw=W - 80))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(o)}</svg>'

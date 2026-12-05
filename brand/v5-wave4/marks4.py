"""Wave 4: bold, graphic marks with a letter hidden in a real object (the Gates Up recipe).
7 · The Barre      a portable ballet barre: two uprights + the rail = H
8 · The Truss      a warehouse roof truss (a Warren truss): the zigzag web = W
9 · Lights On      a Harlem rowhouse at night: the lit windows spell H; the crossbar is the 4th floor
Every mark is drawn in a 100x100 box."""
import sys
sys.path.insert(0, '/home/claude/brand/v2'); sys.path.insert(0, '/home/claude/brand/v3'); sys.path.insert(0, '/home/claude/brand/work')
from marks import A, B, f, wrap, gate_h

# ------------------------------------------------------------------ 7 · THE BARRE
def barre(post, rail, feet=None, small=False):
    feet = feet or post
    w = 13 if not small else 16           # upright width
    o = []
    for cx in (27, 73):
        o.append(f'<rect x="{f(cx-w/2)}" y="12" width="{f(w)}" height="72" rx="{2 if not small else 1}" fill="{post}"/>')  # upright
        o.append(f'<rect x="{f(cx-w/2-1.5)}" y="9" width="{f(w+3)}" height="6" rx="2" fill="{post}"/>')                   # cap
        o.append(f'<rect x="{f(cx-15)}" y="83" width="30" height="8" rx="4" fill="{feet}"/>')                              # foot
    # the rail: round bar running through both uprights, caps showing past them
    o.append(f'<rect x="12" y="{43 if not small else 42}" width="76" height="{12 if not small else 15}" rx="6" fill="{rail}"/>')
    if not small:  # bracket clamps where the rail meets each upright
        for cx in (27, 73):
            o.append(f'<rect x="{f(cx-w/2-1)}" y="41" width="{f(w+2)}" height="16" rx="2" fill="{post}"/>')
    return ''.join(o)

# ------------------------------------------------------------------ 8 · THE TRUSS
def truss(steel, light=None, bg=None, small=False, accent=None):
    """Warren truss, the bones of every warehouse roof: two chords with a zigzag web. The web is a W.
    accent (optional): a lit band under the truss = the floor where the class happens."""
    tc, tw = (7, 11) if not small else (10, 14)
    top, bot = 26, 66
    o = []
    if bg: o.append(f'<rect width="100" height="100" fill="{bg}"/>')
    cid = f'tc{abs(hash((steel, small))) % 10000}'
    o.append(f'<clipPath id="{cid}"><rect x="6" y="{top}" width="88" height="{bot-top}"/></clipPath>')
    xs = [10, 30, 50, 70, 90]; ys = [top + tc/2, bot - tc/2]
    pts = [(xs[0], ys[0]), (xs[1], ys[1]), (xs[2], ys[0]), (xs[3], ys[1]), (xs[4], ys[0])]
    d = 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts)
    o.append(f'<g clip-path="url(#{cid})"><path d="{d}" fill="none" stroke="{steel}" stroke-width="{tw}" stroke-linejoin="miter" stroke-miterlimit="10"/></g>')
    o.append(f'<rect x="6" y="{top}" width="88" height="{tc}" fill="{steel}"/>')
    o.append(f'<rect x="6" y="{f(bot-tc)}" width="88" height="{tc}" fill="{steel}"/>')
    if accent and not small:
        o.append(f'<rect x="6" y="{bot+8}" width="88" height="6" fill="{accent}"/>')
    return ''.join(o)

# ------------------------------------------------------------------ 9 · LIGHTS ON
def lights_on(facade, lit, dark, cornice=None, bg=None, small=False):
    """A five-storey Harlem walk-up at night. The lit windows spell H; the crossbar is the 4th floor."""
    o = []
    if bg: o.append(f'<rect width="100" height="100" fill="{bg}"/>')
    cornice = cornice or facade
    o.append(f'<rect x="18" y="8" width="64" height="86" fill="{facade}"/>')
    o.append(f'<rect x="14" y="6" width="72" height="{5 if not small else 6}" fill="{cornice}"/>')           # cornice
    if not small:
        o.append(f'<rect x="16" y="11" width="68" height="2" fill="{cornice}"/>')
    cols = [27, 45, 63]; rows = [16, 32, 48, 64, 80]   # 5 floors, top row = 5th floor
    ww, wh = 10, 11
    if small: ww, wh = 13, 12
    for r, y in enumerate(rows):
        floor = 5 - r
        for c, x in enumerate(cols):
            on = c != 1 or floor == 4   # outer columns all lit; middle column lit only on the 4th floor
            if small and floor == 1: on = c != 1
            o.append(f'<rect x="{f(x - (ww-10)/2)}" y="{f(y - (wh-11)/2)}" width="{ww}" height="{wh}" fill="{lit if on else dark}"/>')
    return ''.join(o)

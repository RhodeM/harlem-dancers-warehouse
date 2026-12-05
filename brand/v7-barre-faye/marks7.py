"""Wave 6: the Barre H (wave 4 drawing: rounded posts, caps, clamps, feet, round rail) + Ms. Faye's silhouette.
Six different relationships between her and the H, not six colourways."""
import sys, math
sys.path.insert(0, '/home/claude/brand/v4'); sys.path.insert(0, '/home/claude/brand/v2'); sys.path.insert(0, '/home/claude/brand/v3'); sys.path.insert(0, '/home/claude/brand/work')
from sil import sil_path
from marks import A, B, f, wrap
from textpath import text_path, cap_height
SIL = '/home/claude/brand/v6/sil_faye3.png'
WOOD = '#B9874E'
BS, BR = 'BigShouldersDisplay-900', 'BricolageGrotesque-800'

HIFI = '/home/claude/brand/v7/sil_faye_hifi.png'
def faye(h, cx, bottom, color, flip=False, src=None):
    d, w, _ = sil_path(src or SIL, h, cx, bottom, eps=0.7 if src else 1.2, flip=flip)
    return f'<path d="{d}" fill="{color}"/>'

# --- the wave-4 barre, drawn as parts so the figure can be woven between them
def post(cx, c, w=13, top=12, bot=84):
    return (f'<rect x="{f(cx-w/2)}" y="{top}" width="{w}" height="{bot-top}" rx="2" fill="{c}"/>'
            f'<rect x="{f(cx-w/2-1.5)}" y="{top-3}" width="{w+3}" height="6" rx="2" fill="{c}"/>'
            f'<rect x="{f(cx-15)}" y="{bot-1}" width="30" height="8" rx="4" fill="{c}"/>')
def clamp(cx, c, w=13, y=41):
    return f'<rect x="{f(cx-w/2-1)}" y="{y}" width="{w+2}" height="16" rx="2" fill="{c}"/>'
def rail(c, y=43, x0=12, x1=88, h=12):
    return f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="{h}" rx="{h/2}" fill="{c}"/>'

# 1 · AT THE BARRE: the classic. Rail behind her at hip height; she stands in front of everything.
L, R = 19, 81   # posts spread wider than wave 4 so she has room to dance between them

def barre_full(p, r):
    return post(L, p) + post(R, p) + rail(r, x0=4, x1=96) + clamp(L, p) + clamp(R, p)

def v1(p, r, fig):
    return barre_full(p, r) + faye(78, 52, 91, fig)

# 2 · THE WEAVE: she passes in front of the rail and the left post, behind the right post,
# so her back leg disappears behind it. Depth, like a real body in a real room.
def v2(p, r, fig):
    """She stands behind the rail, the way dancers face the mirror: the rail crosses in front of her hips,
    her raised arm passes in front of the left post, her back leg goes behind the right post."""
    cid = f'w{abs(hash((p, r, fig))) % 99999}'
    figure = faye(84, 54, 91, fig)
    fd = figure.split('d="')[1].split('"')[0]
    return (post(R, p) + clamp(R, p) + f'<path d="{fd}" fill="{fig}"/>'                       # right post behind her
            + post(L, p) + clamp(L, p)
            + f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="{L+10}" height="38"/></clipPath></defs>'
            + f'<g clip-path="url(#{cid})"><path d="{fd}" fill="{fig}"/></g>'                   # her arm in front of the left post
            + rail(r, x0=4, x1=96) + clamp(L, p) + clamp(R, p))                               # rail in front of her hips

# 3 · RAISE THE BARRE: the rail sits high; she reaches up for it. Small figure, big H: aspiration as a shape.
def v3(p, r, fig):
    return (post(L, p) + post(R, p) + rail(r, y=20, x0=4, x1=96) + clamp(L, p, y=18) + clamp(R, p, y=18)
            + faye(64, 46, 91, fig))

# 4 · DROP CAP: the barre H (with her) is the first letter of HARLEM.
def v4(p, r, fig, ink, look='A', true=True):
    mark = v1t(p, r, fig) if true else v1(p, r, fig)
    fn, tr = (BS, 8) if look == 'A' else (BR, -12)
    capH = 70
    size = capH / (cap_height(fn, 1000) / 1000)
    d, w = text_path('ARLEM', fn, size, 98, 84, tr)
    W = 98 + w + 6
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} 100">{mark}<path d="{d}" fill="{ink}"/></svg>'

# 5 · THE MEDALLION: the barre H sits inside a disc; she stands in front and rises out of the top.
def v5(disc, p, r, fig):
    """tone-on-tone H inside the disc so she reads first"""
    inner = (f'<g transform="translate(50 58) scale(.66) translate(-50 -50)">' + barre_full(p, r) + '</g>')
    return f'<circle cx="50" cy="56" r="38" fill="{disc}"/>{inner}' + faye(86, 50, 95, fig)

# 6 · THE STENCIL PLATE: a studio-door plate; the barre H and her silhouette are both cut out of it.
def v6(plate, hole, fig_hole=None):
    cid = f's{abs(hash((plate, hole))) % 99999}'
    fh = fig_hole or hole
    shapes = barre_full('#000', '#000')
    figure = faye(78, 52, 91, '#000')
    fd = figure.split('d="')[1].split('"')[0]
    return (f'<rect x="4" y="2" width="92" height="96" rx="10" fill="{plate}"/>'
            f'<g fill="{hole}">{shapes.replace(chr(34)+"#000"+chr(34), chr(34)+hole+chr(34))}</g>'
            f'<path d="{fd}" fill="{plate}" stroke="{plate}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="{fd}" fill="{fh}"/>')

# 7 · THE MIRROR: every barre hangs in front of a mirror. She dances at the barre; the mirror behind holds
# her reflection, a quieter tone. "See yourself here."
def v7(mirror, refl, p, r, fig):
    cid = f'mr{abs(hash((mirror, refl, p))) % 99999}'
    figure = faye(76, 40, 91, fig)
    reflection = faye(76, 66, 91, refl, flip=True)
    return (f'<defs><clipPath id="{cid}"><rect x="8" y="6" width="84" height="78" rx="3"/></clipPath></defs>'
            f'<rect x="8" y="6" width="84" height="78" rx="3" fill="{mirror}"/>'
            f'<g clip-path="url(#{cid})">{reflection}</g>'
            + barre_full(p, r) + figure)

# 8 · THE NAMEPLATE: the rail of the barre carries the school's name; she stands at it.
def v8(p, r, fig, ink, look='A'):
    fn, tr = (BS, 10) if look == 'A' else (BR, -10)
    text = 'THE HARLEM DANCER’S WAREHOUSE' if look == 'A' else 'The Harlem Dancer’s Warehouse'
    capH = 11
    size = capH / (cap_height(fn, 1000) / 1000)
    d, w = text_path(text, fn, size, 0, 0, tr)
    W = w + 150; cx = 98 + w / 2           # text sits right of her, clear of the figure and the right post
    pl, pr = 22, W - 22
    o = (f'<rect x="{pl-7}" y="10" width="14" height="80" rx="2" fill="{p}"/><rect x="{pl-9}" y="7" width="18" height="6" rx="2" fill="{p}"/><rect x="{pl-16}" y="88" width="32" height="8" rx="4" fill="{p}"/>'
         f'<rect x="{pr-7}" y="10" width="14" height="80" rx="2" fill="{p}"/><rect x="{pr-9}" y="7" width="18" height="6" rx="2" fill="{p}"/><rect x="{pr-16}" y="88" width="32" height="8" rx="4" fill="{p}"/>'
         f'<rect x="8" y="44" width="{W-16}" height="22" rx="11" fill="{r}"/>')
    o += f'<path d="{text_path(text, fn, size, cx - w/2, 55 + capH/2, tr)[0]}" fill="{ink}"/>'
    o += faye(84, 54, 96, fig)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} 100">{o}</svg>'

# 6b · door plate with an arched top (a square plate + H read as hospital signage; knob caps read as bones)
def v6b(plate, hole, fig_hole=None):
    fh = fig_hole or hole
    shapes = barre_full('#000', '#000').replace('"#000"', f'"{hole}"')
    figure = faye(76, 52, 92, '#000'); fd = figure.split('d="')[1].split('"')[0]
    return (f'<path d="M6 98 L6 40 A44 34 0 0 1 94 40 L94 98 Z" fill="{plate}"/>'
            f'<g transform="translate(50 56) scale(.86) translate(-50 -50)">{shapes}'
            f'<path d="{fd}" fill="{plate}" stroke="{plate}" stroke-width="5" stroke-linejoin="round"/><path d="{fd}" fill="{fh}"/></g>')

# 9 · THE LINE: the barre drawn in a single weight of line, she stays solid. Lighter, more elegant; the H is an outline.
def v9(line, fig, sw=3.2):
    def opost(cx):
        return (f'<rect x="{cx-6.5}" y="12" width="13" height="72" rx="2" fill="none" stroke="{line}" stroke-width="{sw}"/>'
                f'<rect x="{cx-15}" y="83" width="30" height="8" rx="4" fill="none" stroke="{line}" stroke-width="{sw}"/>')
    return (opost(L) + opost(R) + f'<rect x="4" y="43" width="92" height="12" rx="6" fill="none" stroke="{line}" stroke-width="{sw}"/>'
            + faye(78, 52, 91, fig))

# 6c · THE PLATE, fixed: flat caps and feet (round knobs read as bones), no white-H-on-colour (hospital).
def flat_barre(c):
    o = ''
    for cx in (L, R):
        o += f'<rect x="{cx-6.5}" y="12" width="13" height="74" rx="1" fill="{c}"/><rect x="{cx-14}" y="84" width="28" height="7" rx="1" fill="{c}"/><rect x="{cx-8}" y="9" width="16" height="5" rx="1" fill="{c}"/>'
    return o + f'<rect x="4" y="43" width="92" height="11" rx="1.5" fill="{c}"/>'
def v6c(plate, hole, fig, gap=None, true=True):
    figure = faye(76, 50, 90, '#000', src=HIFI if true else None); fd = figure.split('d="')[1].split('"')[0]
    gap = gap or plate
    return (f'<rect x="3" y="3" width="94" height="94" rx="16" fill="{plate}"/>'
            f'<g transform="translate(50 50) scale(.84) translate(-50 -50)">{flat_barre(hole)}'
            f'<path d="{fd}" fill="{gap}" stroke="{gap}" stroke-width="5" stroke-linejoin="round"/><path d="{fd}" fill="{fig}"/></g>')

# 8b · THE NAMEPLATE, fixed: she stands clear of the posts (her hand on a post read as a pole-dance pose).
def v8b(p, r, fig, ink, look='A'):
    fn, tr = (BS, 10) if look == 'A' else (BR, -10)
    text = 'THE HARLEM DANCER’S WAREHOUSE' if look == 'A' else 'The Harlem Dancer’s Warehouse'
    size = 11 / (cap_height(fn, 1000) / 1000)
    d, w = text_path(text, fn, size, 0, 0, tr)
    W = w + 170; tx = 132
    o = (f'<rect x="8" y="44" width="{f(W-16)}" height="22" rx="11" fill="{r}"/>'
         f'<path d="{text_path(text, fn, size, tx, 60.5, tr)[0]}" fill="{ink}"/>'
         + faye(86, 68, 97, fig))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(W)} 100">{o}</svg>'

# 1-true · At the Barre with her true-to-photo silhouette (her real arm angle, hand and head)
def v1t(p, r, fig):
    return barre_full(p, r) + faye(78, 50, 91, fig, src=HIFI)

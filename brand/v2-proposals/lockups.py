"""Lockups for the three routes in both dialects. All text is outlined (no font dependency)."""
import sys
sys.path.insert(0, '/home/claude/brand/work'); sys.path.insert(0, '/home/claude/brand/v2')
from textpath import text_path, cap_height
from marks import *

BS, BR, FG, JB = 'BigShouldersDisplay-900', 'BricolageGrotesque-800', 'Figtree-700', 'JetBrainsMono-700'
NAME_A = ['THE HARLEM', 'DANCER’S', 'WAREHOUSE']
NAME_B = ['The Harlem', 'Dancer’s Warehouse']

def svg(w, h, body, bg=None):
    b = f'<rect width="{f(w)}" height="{f(h)}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}">{b}{body}</svg>'

def words(lines, font, H, color, x, top, lead=0.28, tracking=0):
    """Set lines so the block's cap-height stack fills height H. Returns (paths, width)."""
    n = len(lines)
    ch_per = 1 / (n + (n - 1) * lead)              # cap height as fraction of H
    capH = H * ch_per
    size = capH / (cap_height(font, 1000) / 1000)
    out, wmax = [], 0
    for i, ln in enumerate(lines):
        base = top + capH + i * capH * (1 + lead)
        d, w = text_path(ln, font, size, x, base, tracking)
        out.append(f'<path d="{d}" fill="{color}"/>'); wmax = max(wmax, w)
    return ''.join(out), wmax

def horizontal(mark_frag, look, ink, gap=16, mark_bg=None, pad=10, bg=None):
    """mark (100x100) left, name right, name block as tall as the mark's drawn area."""
    if look == 'A':
        t, w = words(NAME_A, BS, 80, ink, 100 + gap, 10, lead=0.22, tracking=10)
    else:
        t, w = words(NAME_B, BR, 62, ink, 100 + gap, 19, lead=0.42, tracking=-10)
    m = (f'<rect width="100" height="100" fill="{mark_bg}"/>' if mark_bg else '') + mark_frag
    W = 100 + gap + w + pad
    return svg(W, 100, f'<g>{m}</g>{t}', bg)

def stacked(mark_frag, look, ink, mark_bg=None, bg=None):
    if look == 'A':
        d, w = text_path('THE HARLEM DANCER’S WAREHOUSE', BS, 30, 0, 0, 12)
        W = max(100, w) + 20
        t = f'<path d="{text_path("THE HARLEM DANCER’S WAREHOUSE", BS, 30, (W-w)/2, 140, 12)[0]}" fill="{ink}"/>'
        H = 156
    else:
        d1, w1 = text_path('The Harlem', BR, 30, 0, 0, -10); d2, w2 = text_path('Dancer’s Warehouse', BR, 30, 0, 0, -10)
        W = max(100, w1, w2) + 20
        t = (f'<path d="{text_path("The Harlem", BR, 30, (W-w1)/2, 140, -10)[0]}" fill="{ink}"/>'
             f'<path d="{text_path("Dancer’s Warehouse", BR, 30, (W-w2)/2, 172, -10)[0]}" fill="{ink}"/>')
        H = 186
    m = (f'<rect width="100" height="100" fill="{mark_bg}"/>' if mark_bg else '') + mark_frag
    return svg(W, H, f'<g transform="translate({(W-100)/2:.1f} 0)">{m}</g>{t}', bg)

def tape_label(text, font, size, tape_color, ink, seed=21, tracking=0, angle=-1.2):
    """Route 3 signature: the name written on a strip of spike tape."""
    d, w = text_path(text, font, size, 0, 0, tracking)
    ch = cap_height(font, size)
    L, Wd = w + size * 1.3, ch * 2.3
    cx, cy = L / 2 + 6, Wd / 2 + 8
    strip = tape(cx, cy, L, Wd, angle - 90, tape_color, seed, torn=False)
    td = text_path(text, font, size, cx - w / 2, cy + ch / 2, tracking)[0]
    body = f'{strip}<g transform="rotate({angle} {f(cx)} {f(cy)})"><path d="{td}" fill="{ink}"/></g>'
    return svg(L + 12, Wd + 16, body)

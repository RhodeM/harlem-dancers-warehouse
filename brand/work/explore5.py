"""Round 5 (after killing the pictogram people: they read as restroom signage).
A: 'This Way Up' — the warehouse packing symbol (two up-arrows) becomes an H.  B: 'The Saturday Leap' — a jump traced in seven dots."""
import math
from playwright.sync_api import sync_playwright
INK, PAPER, RED, GOLD, STONE = '#141414', '#F5F3EE', '#DA2A2F', '#F6C445', '#E6E2DA'
PUR, PB = '#5A3FB8', '#FBF9F6'
SEVEN = ['#FFB59A', '#FFD24A', '#A8DE9A', '#8DB8FF', '#C9B8F2', '#F7B3CF', '#5A3FB8']

def up(v, ink=INK, acc=RED):
    # stems with arrowheads; crossbar; variants differ in head shape/size and accent
    sw = 20
    def stem(cx, top):
        return (f'<rect x="{cx-sw/2}" y="{top+22}" width="{sw}" height="{108-top-22}" fill="{ink}"/>'
                f'<path d="M{cx-21} {top+30} L{cx} {top} L{cx+21} {top+30} Z" fill="{ink}"/>')
    if v == 'a':
        return stem(32, 10) + stem(88, 10) + f'<rect x="42" y="62" width="36" height="16" fill="{acc}"/>'
    if v == 'b':   # crossbar black, red base line (the packing-symbol underline)
        return stem(32, 8) + stem(88, 8) + f'<rect x="42" y="60" width="36" height="16" fill="{ink}"/><rect x="10" y="110" width="100" height="7" fill="{acc}"/>'
    if v == 'c':   # one arrow taller (grown-up + kid, both rising)
        return stem(30, 8) + stem(90, 30) + f'<rect x="40" y="70" width="40" height="16" fill="{ink}"/><circle cx="60" cy="40" r="10" fill="{acc}"/>'
    if v == 'd':   # inside a crate square
        return (f'<rect x="6" y="6" width="108" height="108" fill="none" stroke="{ink}" stroke-width="6"/>'
                + f'<g transform="translate(12 10) scale(.8)">{stem(32,10)+stem(88,10)}<rect x="42" y="62" width="36" height="16" fill="{acc}"/></g>')

def leap(v, bg=PB):
    out = ''
    n = 7
    for i in range(n):
        t = i / (n - 1)
        if v == 'a':      # parabolic jump, dots same size
            x = 14 + t * 92; y = 96 - 300 * t * (1 - t) * 0.8; r = 9
        elif v == 'b':    # dots grow toward the peak
            x = 14 + t * 92; y = 98 - 300 * t * (1 - t) * 0.82; r = 6 + 6 * math.sin(math.pi * t)
        else:             # c: a rising spiral turn (pirouette): dots around a circle, growing
            a = -math.pi / 2 + t * 2 * math.pi * 0.86; x = 60 + 38 * math.cos(a); y = 62 + 38 * math.sin(a); r = 5 + 7 * t
        out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{SEVEN[i]}"/>'
    if v in 'ab':
        out += f'<rect x="10" y="108" width="100" height="6" rx="3" fill="{PUR}"/>'
    return out

def svg(body, bg, size, r=0):
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{bg};border-radius:{r}px;display:block">{body}</svg>'

rows = ''
for v in 'abcd':
    A = up(v)
    rows += (f'<div class="row"><b>A{v}</b>{svg(A, PAPER, 170)}{svg(up(v, PAPER, RED), INK, 170)}{svg(up(v, INK, INK), PAPER, 170)}'
             f'<div class="s">{svg(A,PAPER,48)}{svg(A,PAPER,32)}{svg(A,PAPER,16)}</div></div>')
for v in 'abc':
    B = leap(v)
    rows += (f'<div class="row"><b>B{v}</b>{svg(B, PB, 170, 34)}{svg(leap(v), "#1B1530", 170, 34)}'
             f'<div class="s">{svg(B,PB,48,10)}{svg(B,PB,32,7)}{svg(B,PB,16,4)}</div></div>')
open('/tmp/explore5.html', 'w').write(f'''<!doctype html><html><head><style>body{{margin:0;padding:24px;font:14px system-ui;background:#ddd}}
.row{{display:flex;gap:16px;align-items:flex-end;background:#fff;padding:14px;border-radius:10px;margin-bottom:12px}} .s{{display:flex;gap:6px;align-items:flex-end}}</style></head><body>{rows}</body></html>''')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p = b.new_page(viewport={'width': 900, 'height': 800}); p.goto('file:///tmp/explore5.html'); p.wait_for_timeout(400)
    p.screenshot(path='/tmp/explore5.png', full_page=True); b.close()

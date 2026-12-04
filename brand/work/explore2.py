"""Round 2: push the two strongest territories (hand-in-hand, the leap) and a W-figure monogram."""
from playwright.sync_api import sync_playwright
INK, PAPER, RED = '#141414', '#F5F3EE', '#DA2A2F'
PUR, PB = '#5A3FB8', '#FBF9F6'

def g(body, bg=PAPER, size=150, r=0):
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{bg};border-radius:{r}px">{body}</svg>'

def hh(ink, acc, cap, variant):
    sw = 20
    if variant == 'a':   # tilted child head, swinging (curved) joined hands
        return (f'<g fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="{cap}">'
                f'<path d="M32 40V104 M88 64V104"/><path d="M32 72 Q60 90 88 76" stroke-width="15"/></g>'
                f'<circle cx="32" cy="18" r="12" fill="{ink}"/><circle cx="94" cy="44" r="11" fill="{acc}"/>')
    if variant == 'b':   # child's free arm thrown up: a "ta-da"
        return (f'<g fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round">'
                f'<path d="M30 40V104 M84 66V104"/><path d="M30 74 H84" stroke-width="15"/>'
                f'<path d="M84 74 L108 46" stroke-width="12"/></g>'
                f'<circle cx="30" cy="18" r="12" fill="{ink}"/><circle cx="84" cy="46" r="11" fill="{acc}"/>')
    if variant == 'c':   # both lift joined hands: the curtain-call bow, crossbar as a raised V
        return (f'<g fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round">'
                f'<path d="M30 42V104 M88 64V104"/><path d="M30 70 L58 54 L88 78" stroke-width="14"/></g>'
                f'<circle cx="30" cy="20" r="12" fill="{ink}"/><circle cx="88" cy="46" r="11" fill="{acc}"/>')
    if variant == 'd':   # plain, perfected proportions
        return (f'<g fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="{cap}">'
                f'<path d="M32 42V104 M88 66V104"/><path d="M32 78 H88" stroke-width="16"/></g>'
                f'<circle cx="32" cy="19" r="13" fill="{ink}"/><circle cx="88" cy="47" r="11" fill="{acc}"/>')

def leap(ink, acc, cap, variant):
    if variant == 'a':  # dancer leaps over the bar: arc above, head at apex
        return (f'<g fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="{cap}">'
                f'<path d="M26 20V104 M94 20V104"/><path d="M26 74 H94" stroke-width="16"/></g>'
                f'<path d="M36 60 C48 26, 72 26, 84 60" fill="none" stroke="{acc}" stroke-width="7" stroke-linecap="round" stroke-dasharray="0.1 11"/>'
                f'<circle cx="60" cy="30" r="10" fill="{acc}"/>')
    if variant == 'b':  # crossbar is the dancer's body in a split: thick middle, tapering ends, head above
        return (f'<g fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="{cap}">'
                f'<path d="M26 20V104 M94 20V104"/></g>'
                f'<path d="M26 70 C 46 60, 74 60, 94 70 L94 80 C 74 72, 46 72, 26 80 Z" fill="{ink}"/>'
                f'<path d="M60 64 L66 42" stroke="{acc}" stroke-width="10" stroke-linecap="round"/><circle cx="70" cy="30" r="10" fill="{acc}"/>')

def wfig(ink, acc, cap, variant):
    # HDW where the W is a jubilant figure (arms up), dot head
    j = 'round' if cap == 'round' else 'miter'
    return (f'<g fill="none" stroke="{ink}" stroke-width="13" stroke-linecap="{cap}" stroke-linejoin="{j}">'
            f'<path d="M14 40V100 M44 40V100 M14 70H44"/>'
            f'<path d="M56 40V100 H66 C82 100, 86 88, 86 70 C86 52, 82 40, 66 40 Z"/></g>'
            f'<path d="M78 50 L90 100 L98 74 L106 100 L118 50" fill="none" stroke="{acc}" stroke-width="10" stroke-linecap="{cap}" stroke-linejoin="{j}" transform="translate(-6 0)"/>'
            f'<circle cx="92" cy="58" r="7" fill="{acc}"/>')

rows = []
for name, fn, vs in [('Hand in hand', hh, 'abcd'), ('The leap', leap, 'ab')]:
    cells = ''
    for v in vs:
        cells += f'<div class="c"><div class="t">{v}</div>{g(fn(INK, RED, "butt", v))}{g(fn(PUR, "#F2994A", "round", v), PB, 150, 28)}<div class="s">{g(fn(INK,RED,"butt",v),PAPER,32)}{g(fn(INK,RED,"butt",v),PAPER,16)}{g(fn(PUR,"#F2994A","round",v),PB,32,8)}{g(fn(PUR,"#F2994A","round",v),PB,16,4)}</div></div>'
    rows.append(f'<div class="row"><b>{name}</b>{cells}</div>')
html = f'''<!doctype html><html><head><style>body{{margin:0;padding:24px;font:14px system-ui;background:#ddd}}
.row{{display:flex;gap:18px;align-items:flex-start;background:#fff;padding:14px;border-radius:10px;margin-bottom:16px;flex-wrap:wrap}} .row>b{{width:110px}}
.c{{display:flex;flex-direction:column;gap:8px}} .c svg{{display:block}} .s{{display:flex;gap:6px;align-items:flex-end}} .t{{font-weight:700}}</style></head><body>{''.join(rows)}</body></html>'''
open('/tmp/explore2.html', 'w').write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p = b.new_page(viewport={'width': 1300, 'height': 800}); p.goto('file:///tmp/explore2.html'); p.wait_for_timeout(500)
    p.screenshot(path='/tmp/explore2.png', full_page=True); b.close()

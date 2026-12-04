"""Round 3: 'The Hop' (child jumps while holding the teacher's hand) + lockup tests with real type."""
from playwright.sync_api import sync_playwright
from textpath import text_path
INK, PAPER, RED, GOLD = '#141414', '#F5F3EE', '#DA2A2F', '#F6C445'
PUR, PB, PINK, YEL = '#5A3FB8', '#FBF9F6', '#F7B3CF', '#FFD24A'

def hop(ink, acc, cap, v='a', ink2=None):
    ink2 = ink2 or ink
    sw = 20
    if v == 'a':   # child lifted off the ground, arm rising to hold hands
        return (f'<g fill="none" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round">'
                f'<path d="M32 44V106" stroke="{ink}"/><path d="M88 60V92" stroke="{ink2}"/>'
                f'<path d="M32 76 L88 66" stroke="{ink}" stroke-width="16"/></g>'
                f'<circle cx="32" cy="21" r="13" fill="{ink}"/><circle cx="88" cy="38" r="11" fill="{acc}"/>')
    if v == 'b':   # same, child's stem tapers to a pointed foot (releve)
        return (f'<g fill="none" stroke-linecap="{cap}" stroke-linejoin="round">'
                f'<path d="M32 44V106" stroke="{ink}" stroke-width="{sw}"/>'
                f'<path d="M32 76 L88 66" stroke="{ink}" stroke-width="16"/></g>'
                f'<path d="M78 58 H98 V80 L88 98 L78 80 Z" fill="{ink2}" {"" if cap=="butt" else "stroke-linejoin=\"round\" stroke=\""+ink2+"\" stroke-width=\"4\""}/>'
                f'<circle cx="32" cy="21" r="13" fill="{ink}"/><circle cx="88" cy="38" r="11" fill="{acc}"/>')
    if v == 'c':   # bigger hop, joined hands higher (the swing up)
        return (f'<g fill="none" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="round">'
                f'<path d="M30 44V106" stroke="{ink}"/><path d="M90 54V86" stroke="{ink2}"/>'
                f'<path d="M30 72 L90 58" stroke="{ink}" stroke-width="16"/></g>'
                f'<circle cx="30" cy="21" r="13" fill="{ink}"/><circle cx="92" cy="31" r="11" fill="{acc}"/>')

def svg(body, bg, size, r=0):
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{bg};border-radius:{r}px;display:block">{body}</svg>'

def lockA(icon_body):
    l1, w1 = text_path('HARLEM', 'BigShouldersDisplay-900', 56, 0, 50)
    l2, w2 = text_path("DANCER'S", 'BigShouldersDisplay-900', 56, 0, 100)
    l3, w3 = text_path('WAREHOUSE', 'BigShouldersDisplay-900', 56, 0, 150)
    t, wt = text_path('WHERE HARLEM MEETS DANCE', 'JetBrainsMono-500', 11, 0, 176, tracking=120)
    W = max(w1, w2, w3)
    return (f'<svg viewBox="-10 -10 {W+190} 200" width="{(W+190)*1.4:.0f}" style="background:{PAPER};display:block">'
            f'<g transform="translate(0 4) scale(1.3)">{icon_body}</g>'
            f'<g transform="translate(170 0)" fill="{INK}"><path d="{l1}"/><path d="{l2}"/><path d="{l3}" fill="{RED}"/><path d="{t}" fill="#55524C"/></g></svg>')

def lockB(icon_body):
    l1, w1 = text_path("harlem dancer’s", 'BricolageGrotesque-800', 50, 0, 52, tracking=-25)
    l2, w2 = text_path('warehouse', 'BricolageGrotesque-800', 50, 0, 100, tracking=-25)
    W = max(w1, w2)
    return (f'<svg viewBox="-10 -6 {W+170} 124" width="{(W+170)*1.4:.0f}" style="background:{PB};display:block">'
            f'<g transform="scale(0.95)">{icon_body}</g>'
            f'<g transform="translate(140 0)" fill="#1B1530"><path d="{l1}"/><path d="{l2}"/></g></svg>')

rows = ''
for v in 'abc':
    A = hop(INK, RED, 'butt', v); B = hop(PUR, '#F2994A', 'round', v, PUR)
    rows += (f'<div class="row"><b>{v}</b>{svg(A, PAPER, 150)}{svg(B, PB, 150, 28)}{svg(hop(PAPER, RED, "butt", v), INK, 150)}'
             f'<div class="s">{svg(A,PAPER,32)}{svg(A,PAPER,16)}{svg(B,PB,32,7)}{svg(B,PB,16,4)}</div></div>')
rows += f'<div class="row">{lockA(hop(INK, RED, "butt", "a"))}</div><div class="row">{lockB(hop(PUR, "#F2994A", "round", "a"))}</div>'
open('/tmp/explore3.html', 'w').write(f'''<!doctype html><html><head><style>body{{margin:0;padding:24px;font:14px system-ui;background:#ddd}}
.row{{display:flex;gap:16px;align-items:flex-end;background:#fff;padding:14px;border-radius:10px;margin-bottom:14px}} .s{{display:flex;gap:6px;align-items:flex-end}}</style></head><body>{rows}</body></html>''')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p = b.new_page(viewport={'width': 1100, 'height': 800}); p.goto('file:///tmp/explore3.html'); p.wait_for_timeout(500)
    p.screenshot(path='/tmp/explore3.png', full_page=True); b.close()

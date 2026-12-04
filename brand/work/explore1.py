"""Round 1: icon territories, each drawn in Look A (hard-edged) and Look B (rounded) dialects."""
import subprocess, time
from playwright.sync_api import sync_playwright

INK_A, PAPER_A, RED, GOLD = '#141414', '#F5F3EE', '#DA2A2F', '#F6C445'
INK_B, PAPER_B, PURPLE = '#1B1530', '#FBF9F6', '#5A3FB8'
PAST = ['#FFD24A', '#8DB8FF', '#A8DE9A', '#F7B3CF', '#FFB59A', '#C9B8F2', '#5A3FB8']

def leap(round_=False, ink='#000', accent='#f00'):
    # H with arched crossbar = the leap; dot at apex = the dancer
    cap = 'round' if round_ else 'butt'
    return f'''<g fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="{cap}" stroke-linejoin="round">
<path d="M28 {28 if round_ else 18}V{92 if round_ else 102} M92 {28 if round_ else 18}V{92 if round_ else 102}"/>
<path d="M28 76 C 40 40, 80 40, 92 76" stroke-width="16"/></g>
<circle cx="60" cy="24" r="11" fill="{accent}"/>'''

def hands(round_=False, ink='#000', accent='#f00'):
    # Teacher and child holding hands: two stems with heads, crossbar = joined hands
    cap = 'round' if round_ else 'butt'
    return f'''<g fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="{cap}">
<path d="M30 {44 if round_ else 34}V{94 if round_ else 104} M90 {66 if round_ else 58}V{94 if round_ else 104}"/>
<path d="M30 74 H90" stroke-width="15"/></g>
<circle cx="30" cy="20" r="12" fill="{ink}"/><circle cx="90" cy="46" r="11" fill="{accent}"/>'''

def curtain(round_=False, ink='#000', accent='#f00'):
    # Curtain call: two dancers, joined hands raised in a bow arc
    cap = 'round' if round_ else 'butt'
    return f'''<g fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="{cap}" stroke-linejoin="round">
<path d="M30 {48 if round_ else 40}V{94 if round_ else 104} M90 {48 if round_ else 40}V{94 if round_ else 104}"/>
<path d="M30 66 C 40 30, 80 30, 90 66" stroke-width="15"/></g>
<circle cx="30" cy="22" r="11" fill="{ink}"/><circle cx="90" cy="22" r="11" fill="{accent}"/>'''

def rising(round_=False, ink='#000', accent='#f00'):
    # H whose crossbar launches upward: a jete trajectory
    cap = 'round' if round_ else 'butt'
    return f'''<g fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="{cap}">
<path d="M28 {28 if round_ else 18}V{92 if round_ else 102} M92 {28 if round_ else 18}V{92 if round_ else 102}"/>
<path d="M28 82 L92 44" stroke-width="16"/></g>
<circle cx="80" cy="22" r="11" fill="{accent}"/>'''

def stencil(round_=False, ink='#000', accent='#f00'):
    # Warehouse crate stamp: stencil HDW in a box
    return f'''<rect x="8" y="22" width="104" height="76" fill="none" stroke="{ink}" stroke-width="7"/>
<text x="60" y="80" text-anchor="middle" font-family="Big Shoulders Display" font-weight="900" font-size="58" fill="{ink}" letter-spacing="1">HDW</text>
<path d="M8 60H112" stroke="{PAPER_A}" stroke-width="4"/>
<rect x="44" y="104" width="32" height="6" fill="{accent}"/>'''

def sevendots(round_=False, ink='#000', accent='#f00'):
    # A star-jump dancer drawn by seven dots (seven styles)
    pts = [(60, 20), (24, 38), (96, 38), (60, 58), (40, 96), (80, 96), (60, 78)]
    pts = [(60, 18), (22, 30), (98, 30), (60, 56), (34, 100), (86, 100), (60, 78)]
    lines = f'<path d="M22 30 L60 44 L98 30 M60 44 V78 M34 100 L60 78 L86 100" fill="none" stroke="{ink}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="{12 if i==0 else 9}" fill="{PAST[i % 7] if round_ else (accent if i==0 else ink)}"/>' for i, (x, y) in enumerate(pts) if i not in (3, 6))
    return lines + dots

CONCEPTS = [('1 · The Leap', 'H whose crossbar is a leap; the dot is the dancer.', leap),
            ('2 · Hand in hand', 'Teacher and child (tall + short stems) holding hands = H.', hands),
            ('3 · Curtain call', 'Two dancers, joined hands raised in a bow.', curtain),
            ('4 · Rising H', 'Crossbar launches upward like a jeté.', rising),
            ('5 · Crate stamp', 'Warehouse stencil. Literal.', stencil),
            ('6 · Star jump', 'A dancer drawn in dots (seven styles).', sevendots)]

def tile(fn, look, size=150):
    if look == 'A':
        return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{PAPER_A}">{fn(False, INK_A, RED)}</svg>'
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{PAPER_B};border-radius:28px">{fn(True, PURPLE, "#FFB59A")}</svg>'

def small(fn, look):
    return ''.join(tile(fn, look, s) for s in (48, 24, 16))

rows = ''
for name, note, fn in CONCEPTS:
    rows += f'''<div class="row"><div class="lab"><b>{name}</b><span>{note}</span></div>
<div class="cell">{tile(fn,'A')}<div class="sm">{small(fn,'A')}</div></div>
<div class="cell">{tile(fn,'B')}<div class="sm">{small(fn,'B')}</div></div>
<div class="cell inv">{f'<svg viewBox="0 0 120 120" width="150" height="150" style="background:{INK_A}">{fn(False, PAPER_A, RED)}</svg>'}</div></div>'''

html = f'''<!doctype html><html><head><style>
@import url('https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@900&display=swap');
@font-face{{font-family:'Big Shoulders Display';src:url(file:///tmp/fonts/BigShouldersDisplay-900.ttf);font-weight:900}}
body{{margin:0;padding:30px;font:14px system-ui;background:#ddd}} .row{{display:flex;gap:22px;align-items:center;margin-bottom:18px;background:#fff;padding:14px;border-radius:10px}}
.lab{{width:230px;display:flex;flex-direction:column;gap:6px}} .lab span{{color:#555}} .cell{{display:flex;gap:10px;align-items:flex-end}} .sm{{display:flex;gap:8px;align-items:flex-end}}
</style></head><body>{rows}</body></html>'''
open('/tmp/explore1.html', 'w').write(html)
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p = b.new_page(viewport={'width': 1100, 'height': 800}); p.goto('file:///tmp/explore1.html'); p.wait_for_timeout(800)
    p.screenshot(path='/tmp/explore1.png', full_page=True); b.close()
print('ok')

"""Round 4: 'High five' — evolve the founder's two-dancer equity into an ownable, geometric teacher + child mark."""
from playwright.sync_api import sync_playwright
INK, PAPER, RED = '#141414', '#F5F3EE', '#DA2A2F'
PUR, PB, ORA, YEL = '#5A3FB8', '#FBF9F6', '#F2994A', '#FFD24A'

def fig(p, col, sw, hr):
    # p: dict of joints
    d = (f"M{p['f1'][0]} {p['f1'][1]} L{p['hip'][0]} {p['hip'][1]} L{p['f2'][0]} {p['f2'][1]} "
         f"M{p['hip'][0]} {p['hip'][1]} L{p['sh'][0]} {p['sh'][1]} L{p['h1'][0]} {p['h1'][1]} "
         f"M{p['sh'][0]} {p['sh'][1]} L{p['h2'][0]} {p['h2'][1]}")
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{p["head"][0]}" cy="{p["head"][1]}" r="{hr}" fill="{col}"/>')

def highfive(c1, c2, spark=None, v='a'):
    if v == 'a':
        T = dict(f1=(16, 108), hip=(38, 76), f2=(54, 106), sh=(46, 46), h1=(60, 18), h2=(22, 52), head=(36, 30))
        C = dict(f1=(98, 108), hip=(84, 86), f2=(74, 108), sh=(78, 64), h1=(62, 22), h2=(100, 62), head=(90, 52))
        out = fig(T, c1, 11, 10) + fig(C, c2, 10, 8.5)
    elif v == 'b':  # child leaps (feet off ground), teacher in lunge
        T = dict(f1=(12, 108), hip=(36, 78), f2=(52, 108), sh=(44, 48), h1=(59, 20), h2=(20, 58), head=(33, 32))
        C = dict(f1=(104, 92), hip=(84, 82), f2=(70, 100), sh=(76, 60), h1=(61, 22), h2=(98, 50), head=(88, 47))
        out = fig(T, c1, 11, 10) + fig(C, c2, 10, 8.5)
    else:  # c: both arms of both figures raised, mirrored: a celebration
        T = dict(f1=(14, 108), hip=(36, 78), f2=(50, 108), sh=(44, 48), h1=(59, 18), h2=(26, 22), head=(36, 33))
        C = dict(f1=(102, 108), hip=(84, 88), f2=(72, 108), sh=(76, 64), h1=(61, 22), h2=(98, 38), head=(88, 52))
        out = fig(T, c1, 11, 10) + fig(C, c2, 10, 8.5)
    if spark:
        out += f'<circle cx="60" cy="18" r="6" fill="{spark}"/>'
    return out

def svg(body, bg, size, r=0):
    return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{bg};border-radius:{r}px;display:block">{body}</svg>'

rows = ''
for v in 'abc':
    A = highfive(INK, RED, None, v); B = highfive(PUR, ORA, YEL, v)
    rows += (f'<div class="row"><b>{v}</b>{svg(A, PAPER, 170)}{svg(B, PB, 170, 32)}{svg(highfive(PAPER, RED, None, v), INK, 170)}'
             f'<div class="s">{svg(A,PAPER,48)}{svg(A,PAPER,32)}{svg(A,PAPER,16)}{svg(B,PB,32,7)}{svg(B,PB,16,4)}</div></div>')
open('/tmp/explore4.html', 'w').write(f'''<!doctype html><html><head><style>body{{margin:0;padding:24px;font:14px system-ui;background:#ddd}}
.row{{display:flex;gap:16px;align-items:flex-end;background:#fff;padding:14px;border-radius:10px;margin-bottom:14px}} .s{{display:flex;gap:6px;align-items:flex-end}}</style></head><body>{rows}</body></html>''')
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p = b.new_page(viewport={'width': 1000, 'height': 800}); p.goto('file:///tmp/explore4.html'); p.wait_for_timeout(400)
    p.screenshot(path='/tmp/explore4.png', full_page=True); b.close()

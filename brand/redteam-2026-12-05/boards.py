import sys, json, os; sys.path.insert(0,'/home/claude/brand/v2')
from playwright.sync_api import sync_playwright
CH='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'
MAP={'1':'gatesq','2':'barre','3':'harlem','4':'gatea','5':'gufaye','6':'stencil','7':'street','8':'gatesup'}
json.dump(MAP,open('map_private.json','w'))
os.makedirs('boards',exist_ok=True)
def svg(n): return open(f'svg/{n}.svg').read()
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=CH); p=b.new_page(viewport={'width':1400,'height':900})
    for num,key in MAP.items():
        wide = key in ('gatesq','harlem','gatea','street','stencil')
        A_,B_=svg(f'{key}-A'),svg(f'{key}-B')
        bgA,bgB='#F5F3EE','#ffffff'
        big = (f'<div style="display:grid;grid-template-columns:1fr;gap:16px">' if wide else '<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px">')
        cell=lambda s,bg,h: f'<div style="background:{bg};padding:24px;display:flex;justify-content:center;align-items:center;height:{h}px">{s.replace("<svg ","<svg style=\'height:100%;max-width:100%\' ",1)}</div>'
        h = 230 if wide else 420
        big += cell(A_,bgA,h)+cell(B_,bgB,h)+'</div>'
        sm_h = 40 if wide else 32
        small = f'<div style="display:flex;gap:24px;align-items:center;background:#fff;padding:14px;margin-top:16px;font:13px system-ui;color:#666">Actual size: {cell(A_,bgA,sm_h).replace("padding:24px","padding:0")}{cell(B_,bgB,sm_h).replace("padding:24px","padding:0")}'
        if key=='stencil':
            ic=svg('stencil-icon'); big+=f'<div style="display:flex;gap:16px;margin-top:16px">{cell(ic,"#fff",220)}<div style="font:15px system-ui;color:#555;align-self:center">The same design\'s icon</div></div>'
            small+=cell(ic,'#fff',32).replace("padding:24px","padding:0")
        small+='</div>'
        html=f'<html><body style="margin:0;background:#ddd;padding:24px;font:600 22px system-ui"><div style="margin-bottom:12px">Design {num}</div>{big}{small}</body></html>'
        p.set_content(html); p.screenshot(path=f'boards/design-{num}.png',full_page=True)
    b.close()
print('ok')

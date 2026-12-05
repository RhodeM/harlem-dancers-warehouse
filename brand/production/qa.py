import json, sys
from playwright.sync_api import sync_playwright
from build import PAL
MAN=json.load(open('manifest.json'))
def cell(path,bg,h=130,w=None):
    s=open(path).read().replace('<svg ',f'<svg style="height:{h}px;width:{w or "auto"};max-width:100%" ',1)
    return f'<div style="background:{bg};padding:14px;border-radius:6px;display:flex;align-items:center;justify-content:center;min-height:{h+28}px">{s}</div>'
rows=''
for key,v in MAN.items():
    d,L=key.split('-'); P=PAL[L]; pre=f'dist/{d}/{L}/hdw-{d}-{L.lower()}-'
    bgl='#FFFFFF' if L=='B' else P['paper']; bgd=P['dark'] if L=='B' else '#141414'
    rows+=f'''<h3 style="font:700 18px sans-serif;margin:22px 0 8px">{v["name"]} · Look {L}</h3>
<div style="display:grid;grid-template-columns:1.2fr 1.2fr .6fr .6fr;gap:8px">
{cell(pre+'primary.svg',bgl,170)}{cell(pre+'primary-reversed.svg',bgd,170)}{cell(pre+'icon.svg','#ddd',130)}{cell(pre+'one-colour.svg','#fff',130)}
{cell(pre+'horizontal.svg',bgl,70)}{cell(pre+'horizontal-reversed.svg',bgd,70)}
<div style="background:{bgl};display:flex;gap:14px;align-items:center;justify-content:center;border-radius:6px">{open(pre+'icon.svg').read().replace('<svg ','<svg style="width:32px;height:32px" ',1)}{open(pre+'icon.svg').read().replace('<svg ','<svg style="width:16px;height:16px" ',1)}</div>
<div style="background:{bgd};display:flex;align-items:center;justify-content:center;border-radius:6px">{open(pre+'horizontal-reversed.svg').read().replace('<svg ','<svg style="height:40px;width:auto" ',1)}</div>
</div>'''
html=f'<html><body style="margin:0;padding:20px;background:#f4f4f4;width:1360px">{rows}</body></html>'
open('qa.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1400,'height':900}); pg.set_content(html); pg.wait_for_timeout(300)
    H=pg.evaluate('document.body.scrollHeight'); n=int(sys.argv[1]) if len(sys.argv)>1 else 3
    for i in range(n):
        pg.screenshot(path=f'qa{i}.png',full_page=True,clip={'x':0,'y':i*H/n,'width':1400,'height':H/n})
    b.close()

import json, glob, os
from playwright.sync_api import sync_playwright
MAN=json.load(open('manifest.json'))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    for key in MAN:
        d,L=key.split('-'); pre=f'dist/{d}/{L}/hdw-{d}-{L.lower()}-'
        s=open(pre+'icon.svg').read()
        for n in (32,180,512):
            pg.set_viewport_size({'width':n,'height':n})
            pg.set_content(f'<html><body style="margin:0">{s.replace("<svg ",f"<svg width=\"{n}\" height=\"{n}\" ",1)}</body></html>')
            pg.screenshot(path=pre+f'icon-{n}.png',omit_background=True)
        for v in ('primary','horizontal'):
            s2=open(pre+v+'.svg').read()
            pg.set_viewport_size({'width':1600,'height':800})
            pg.set_content(f'<html><body style="margin:0;display:inline-block">{s2.replace("<svg ","<svg style=\"height:300px;width:auto;display:block\" ",1)}</body></html>')
            el=pg.query_selector('svg'); el.screenshot(path=pre+v+'.png',omit_background=True)
    b.close()
print('ok')

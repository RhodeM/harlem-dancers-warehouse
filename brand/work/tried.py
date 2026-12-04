from playwright.sync_api import sync_playwright
import explore1 as e1, explore4 as e4, explore5 as e5
P='#F5F3EE'
from textpath import text_path
def stencil():
    d,w=text_path('HDW','BigShouldersDisplay-900',62,0,0)
    x=(120-w)/2
    return (f'<rect x="10" y="24" width="100" height="72" fill="none" stroke="#141414" stroke-width="7"/>'
            f'<path d="{text_path("HDW","BigShouldersDisplay-900",62,x,85)[0]}" fill="#141414"/>'
            f'<path d="M10 60H110" stroke="#F5F3EE" stroke-width="4"/><rect x="44" y="102" width="32" height="6" fill="#DA2A2F"/>')
items=[
 (e1.leap(False,'#141414','#DA2A2F'),'The arched H','Reads as a figure standing in a doorway, not a leap.'),
 (e1.hands(False,'#141414','#DA2A2F'),'Hand in hand','A grown-up and child make an H. Killed: reads as restroom or family-services signage.'),
 (e4.highfive('#141414','#DA2A2F',None,'a'),'High five','An update of the current two dancers. Killed: still stick-figure clip art.'),
 (stencil(),'Crate stamp','Literal warehouse stencil. Killed: hard to read, feels like a nightclub.'),
 (e5.leap('b'),'Dotted leap','A jump traced in seven colors. Killed: reads as a rainbow or a loading spinner.'),
]
cells=''.join(f'<div class="c"><svg viewBox="0 0 120 120" width="190" height="190" style="background:{P}">{b}</svg><b>{t}</b><span>{d}</span></div>' for b,t,d in items)
html=f'<html><head><style>body{{margin:0;padding:28px;background:#fff;font:15px/1.4 system-ui;display:inline-flex;gap:22px}} .c{{width:190px;display:flex;flex-direction:column;gap:6px}} .c span{{color:#555;font-size:13px}} .c svg{{filter:grayscale(.2);opacity:.92}}</style></head><body>{cells}</body></html>'
open('/tmp/tried.html','w').write(html)
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'); p=b.new_page(viewport={'width':1150,'height':400},device_scale_factor=2); p.goto('file:///tmp/tried.html'); p.wait_for_timeout(300)
    p.locator('body').screenshot(path='/home/claude/brand/explored-and-rejected.png'); b.close()

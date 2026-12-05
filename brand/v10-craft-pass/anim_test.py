import sys; sys.path.insert(0,'/home/claude/brand/v10')
from finals10 import *
CSS = """<style>.lift{animation:lift 1.6s cubic-bezier(.22,.8,.25,1) both}
@keyframes lift{from{transform:translateY(var(--d))}to{transform:translateY(0)}}
.spill{animation:fade .9s ease both}@keyframes fade{from{opacity:0}}
@media (prefers-reduced-motion:reduce){.lift,.spill{animation:none}}</style>"""
html = f"<html><body style='margin:0;background:#F5F3EE'>{CSS}<div style='width:1200px'>{street_class('A', anim=0.3)}</div></body></html>"
open('/tmp/anim.html','w').write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p=b.new_page(viewport={'width':1200,'height':300})
    p.goto('file:///tmp/anim.html')
    for t in (0, 900, 3500):
        p.wait_for_timeout(t if t==0 else 900 if t==900 else 2600)
        p.screenshot(path=f'/tmp/an{t}.png')
    b.close()
from PIL import Image
ims=[Image.open(f'/tmp/an{t}.png') for t in (0,900,3500)]
c=Image.new('RGB',(1200,900)); [c.paste(i,(0,300*n)) for n,i in enumerate(ims)]; c.save('/tmp/anim.png')

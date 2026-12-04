from playwright.sync_api import sync_playwright
from mark import mark_a, mark_b
def svg(body,bg,size,r=0): return f'<svg viewBox="0 0 120 120" width="{size}" height="{size}" style="background:{bg};border-radius:{r}px;display:block">{body}</svg>'
row=lambda *x:'<div class="row">'+''.join(x)+'</div>'
A=mark_a()
html=row(svg(A,'#F5F3EE',220),svg(mark_a('#F5F3EE','#DA2A2F'),'#141414',220),svg(mark_a('#F5F3EE','#F6C445'),'#DA2A2F',220),svg(mark_a('#141414','#141414'),'#F5F3EE',220),'<div class="s">'+''.join(svg(A,'#F5F3EE',s) for s in (64,32,24,16))+'</div>')
for v in 'ab':
    B=mark_b(v=v)
    html+=row(svg(B,'#FBF9F6',220,44),svg(mark_b('#FFFFFF','#FFB59A','#FFD24A','#FFFFFF',v),'#5A3FB8',220,44),svg(mark_b('#1B1530','#1B1530','#1B1530','#1B1530',v),'#FBF9F6',220,44),'<div class="s">'+''.join(svg(B,'#FBF9F6',s,s/5) for s in (64,32,24,16))+'</div>')
open('/tmp/vm.html','w').write(f'<html><head><style>body{{margin:0;padding:20px;background:#ccc}} .row{{display:flex;gap:16px;align-items:flex-end;margin-bottom:16px}} .s{{display:flex;gap:8px;align-items:flex-end}}</style></head><body>{html}</body></html>')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'); p=b.new_page(viewport={'width':1300,'height':600}); p.goto('file:///tmp/vm.html'); p.wait_for_timeout(300); p.screenshot(path='/tmp/vm.png',full_page=True); b.close()

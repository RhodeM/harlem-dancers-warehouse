import json
from playwright.sync_api import sync_playwright
fs=json.load(open('/home/claude/brand/files.json'))
cells=''.join(f'<div class="c"><img src="file:///home/claude/brand/{f}" style="max-width:520px;max-height:260px;background:{"#F5F3EE" if "look-a" in f else "#FBF9F6"}"><span>{f}</span></div>' for f in fs)
open('/tmp/vb.html','w').write(f'<html><head><style>body{{margin:0;padding:20px;background:#bbb;font:12px system-ui;display:flex;flex-wrap:wrap;gap:16px;align-items:flex-start}} .c{{display:flex;flex-direction:column;gap:4px;background:#fff;padding:10px}}</style></head><body>{cells}</body></html>')
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'); p=b.new_page(viewport={'width':1400,'height':800}); p.goto('file:///tmp/vb.html'); p.wait_for_timeout(500); p.screenshot(path='/tmp/vb.png',full_page=True); b.close()

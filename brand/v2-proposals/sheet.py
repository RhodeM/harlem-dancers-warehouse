"""Render an HTML contact sheet of SVG items to PNG for review. usage: build a list of (label, svg) then shoot()."""
from playwright.sync_api import sync_playwright
CHROME = '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'

def shoot(items, out, cols=4, cell=260, bg='#e9e7e2', label_color='#333'):
    cells = ''.join(f'<div class="c"><div class="s">{svg}</div><div class="l">{lab}</div></div>' for lab, svg in items)
    html = f'''<html><body style="margin:0;background:{bg};font:13px system-ui;color:{label_color}">
    <style>.g{{display:grid;grid-template-columns:repeat({cols},{cell}px);gap:18px;padding:22px}}
    .c{{display:flex;flex-direction:column;gap:6px}} .s{{width:{cell}px;height:{cell}px;display:flex;align-items:center;justify-content:center;background:#fff}}
    .s svg{{max-width:100%;max-height:100%}}</style><div class="g">{cells}</div></body></html>'''
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME)
        p = b.new_page(viewport={'width': cols * (cell + 18) + 30, 'height': 400})
        p.set_content(html)
        p.screenshot(path=out, full_page=True)
        b.close()

def png(svg, out, w, h=None, bg='transparent'):
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=CHROME)
        p = b.new_page(viewport={'width': w, 'height': h or w})
        p.set_content(f'<html><body style="margin:0;background:{bg}">{svg}</body></html>')
        p.locator('svg').first.screenshot(path=out, omit_background=(bg == 'transparent'))
        b.close()

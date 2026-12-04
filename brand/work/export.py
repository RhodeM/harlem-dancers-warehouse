"""PNG exports (favicons, app icons, social avatars) and the 'what we tried' sheet."""
import os
from playwright.sync_api import sync_playwright
from mark import mark_a, mark_b
import explore1 as e1  # noqa: F401  (module renders its own sheet on import; harmless)

OUT = '/home/claude/brand'
def sq(body, bg, pad, r=0, size=120):
    w = 120 + 2 * pad
    bgr = f'<rect width="{w}" height="{w}" rx="{r}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {w}" width="{size}" height="{size}">{bgr}<g transform="translate({pad} {pad})">{body}</g></svg>'

JOBS = {
    # look A
    'look-a/png/favicon-32.png': (sq(mark_a(), '#F5F3EE', 6, 0, 32), 32),
    'look-a/png/apple-touch-icon-180.png': (sq(mark_a(), '#F5F3EE', 22, 0, 180), 180),
    'look-a/png/icon-512.png': (sq(mark_a(), '#F5F3EE', 40, 0, 512), 512),
    'look-a/png/social-avatar-1080.png': (sq(mark_a('#F5F3EE', '#DA2A2F'), '#141414', 46, 0, 1080), 1080),
    'look-a/png/social-avatar-red-1080.png': (sq(mark_a('#F5F3EE', '#F6C445'), '#DA2A2F', 46, 0, 1080), 1080),
    # look B
    'look-b/png/favicon-32.png': (sq(mark_b(), '#FBF9F6', 6, 20, 32), 32),
    'look-b/png/apple-touch-icon-180.png': (sq(mark_b(), '#FBF9F6', 22, 0, 180), 180),
    'look-b/png/icon-512.png': (sq(mark_b(), '#FBF9F6', 40, 0, 512), 512),
    'look-b/png/social-avatar-1080.png': (sq(mark_b('#FFFFFF', '#FFB59A', '#FFD24A', '#FFFFFF'), '#5A3FB8', 46, 0, 1080), 1080),
}
LOCKUPS = ['look-a/hdw-a-lockup-stacked.svg', 'look-a/hdw-a-lockup-horizontal.svg', 'look-a/hdw-a-lockup-stacked-reverse.svg',
           'look-b/hdw-b-lockup-stacked.svg', 'look-b/hdw-b-lockup-horizontal.svg', 'look-b/hdw-b-lockup-stacked-reverse.svg']

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    p = b.new_page()
    for path, (svg, px) in JOBS.items():
        os.makedirs(os.path.dirname(f'{OUT}/{path}'), exist_ok=True)
        p.set_viewport_size({'width': px, 'height': px})
        p.set_content(f'<html><body style="margin:0;background:transparent">{svg}</body></html>')
        p.locator('svg').screenshot(path=f'{OUT}/{path}', omit_background=True)
    for f in LOCKUPS:  # 2400px-wide PNGs of each lockup
        svg = open(f'{OUT}/{f}').read()
        import re
        vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
        w = 2400; h = round(w * vb[3] / vb[2])
        svg2 = re.sub(r'width="[^"]+" height="[^"]+"', f'width="{w}" height="{h}"', svg, count=1)
        p.set_viewport_size({'width': w, 'height': h}); p.set_content(f'<html><body style="margin:0">{svg2}</body></html>')
        out = f'{OUT}/{f.replace(".svg", ".png").replace("look-a/", "look-a/png/").replace("look-b/", "look-b/png/")}'
        p.locator('svg').screenshot(path=out, omit_background=True)
    b.close()
print('exports ok')

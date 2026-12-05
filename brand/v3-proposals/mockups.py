"""In-context mockups: two real-world applications per route, composited onto generated photo scenes."""
import sys, os
sys.path.insert(0, '/home/claude/brand/v3')
from posters3 import *
from composite import render, put_on, rect_quad, QUADS
import composite

OUT = '/home/claude/brand/v3/review/img'; os.makedirs(OUT, exist_ok=True)

def frag(svg):  # inner of an svg string
    return svg.split('>', 1)[1].rsplit('</svg>', 1)[0]

def name_lines(look, ink, x, y, size):
    if look == 'A':
        out = ''
        for i, ln in enumerate(['THE HARLEM', 'DANCER’S WAREHOUSE']):
            d, w = text_path(ln, BS, size, 0, 0, 14)
            out += f'<path d="{text_path(ln, BS, size, x - w/2, y + i*size*1.02, 14)[0]}" fill="{ink}"/>'
        return out
    out = ''
    for i, ln in enumerate(['The Harlem', 'Dancer’s Warehouse']):
        d, w = text_path(ln, BR, size, 0, 0, -10)
        out += f'<path d="{text_path(ln, BR, size, x - w/2, y + i*size*1.08, -10)[0]}" fill="{ink}"/>'
    return out

def merch(mark, look, ink, W=300, H=380):
    """mark big, name under it: tote / tee chest print"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
            f'<g transform="translate({(W-250)/2} -6) scale(2.5)">{mark}</g>{name_lines(look, ink, W/2, 290, 30)}</svg>')

def cover(mark, look, bg, ink, title='RECITAL'):
    """recital program cover, 450x690"""
    W, H = 450, 690
    t = (T(title, BS, 92, W/2, 560, ink, 10, 'middle')[0] if look == 'A' else T('Recital', BR, 88, W/2, 560, ink, -14, 'middle')[0])
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>'
            f'<g transform="translate(75 90) scale(3)">{mark}</g>{t}{name_lines(look, ink, W/2, 610, 26)}</svg>')

def mural(left_mark, line, look, ink, W=640, H=430):
    """painted wall sign: mark left, line + name right"""
    fn = BS if look == 'A' else BR
    words = line.split(' / ')
    body = f'<g transform="translate(24 45) scale(3.4)">{left_mark}</g>'
    tr = 6 if look == 'A' else -14
    size = min(64 * 236 / text_path(wds, fn, 64, 0, 0, tr)[1] for wds in words)
    for i, wds in enumerate(words):
        body += f'<path d="{text_path(wds, fn, size, 372, 170 + i*size*1.05, tr)[0]}" fill="{ink}"/>'
    body += f'<g>{name_lines(look, ink, 490, 330, 24)}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{body}</svg>'

JOBS = []
def job(name, scene, svg, quad, w, h, shade=0.9, tex=0.7):
    JOBS.append((name, scene, svg, quad, w, h, shade, tex))

TEE = rect_quad(512, 545, 290, 370); TOTE = rect_quad(503, 840, 300, 380)
# benchmark: Gates Up
job('gates-tee', 'tee', merch(gate_h(A['red'], A['paper'], A['paper'], A['ink']), 'A', A['paper']), TEE, 600, 760, 0.6, 0.6)
job('gates-program', 'program', cover(gate_h(B['ink'], B['yellow'], B['pink'], B['violet']), 'B', B['pink'], B['ink']), QUADS['program'], 900, 1380)
# 4 Corner
job('corner-tee', 'tee', merch(corner(A['paper'], A['ink'], A['paper'], A['red']), 'A', A['paper']), TEE, 600, 760, 0.6, 0.6)
job('corner-wall', 'wall', mural(corner(A['ink'], A['paper'], A['ink'], A['red']), 'WHERE HARLEM / MEETS DANCE.', 'A', A['ink']), QUADS['wall'], 1280, 860, 0.8, 0.6)
# 5 Stoop
job('stoop-tote', 'tote', merch(stoop(A['ink'], A['ink'], A['red']), 'A', A['ink']), TOTE, 600, 760, 0.9, 0.8)
job('stoop-program', 'program', cover(stoop(B['paper'], B['pink'], B['yellow']), 'B', B['violet'], B['paper']), QUADS['program'], 900, 1380)
# 6 Marquee
job('marquee-wall', 'wall', marquee_board(['NOW ENROLLING', 'SATURDAYS 9:30'], A['ink'], A['paper'], A['ink'], A['red'], 640, 430), QUADS['wall'], 1280, 860, 0.8, 0.5)
job('marquee-tote', 'tote', merch(marquee(B['violet'], '#fff', B['ink'], B['yellow']), 'B', B['ink']), TOTE, 600, 760, 0.9, 0.8)

def build(only=None):
    for name, scene, svg, quad, w, h, shade, tex in JOBS:
        if only and name not in only: continue
        art = render(svg, w, h)
        im = put_on(scene, art, quad, shade, tex)
        im.convert('RGB').resize((im.size[0] * 3 // 4, im.size[1] * 3 // 4)).save(f'{OUT}/{name}.jpg', quality=86)
    composite._pw.b.close(); composite._pw.stop()

if __name__ == '__main__':
    build(sys.argv[1:] or None)
